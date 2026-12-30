// 합성 화면만 연다. 호출한 검사가 외부망을 차단하고 임시 홈을 제공한다.
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { mkdtemp } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";

const profile = await mkdtemp(join(tmpdir(), "bn-chrome-"));
const chrome = spawn("google-chrome", [
  "--headless", "--remote-debugging-pipe", "--no-first-run", "--disable-background-networking",
  "--disable-component-update", "--disable-extensions", "--user-data-dir=" + profile, "about:blank",
], { stdio: ["ignore", "ignore", "ignore", "pipe", "pipe"] });

// 포트를 열지 않고 이 프로세스가 만든 파이프에서만 응답을 읽는다.
let buffer = "";
let serial = 0;
const pending = new Map();
chrome.stdio[4].setEncoding("utf8").on("data", (chunk) => {
  const messages = (buffer + chunk).split("\0");
  buffer = messages.pop();
  for (const message of messages) {
    const { id, result, error } = JSON.parse(message);
    const request = pending.get(id);
    if (!request) continue;
    pending.delete(id);
    clearTimeout(request.timer);
    if (error) request.reject(new Error(error.message));
    else request.resolve(result);
  }
});

function command(method, params = {}, sessionId) {
  return new Promise((resolve, reject) => {
    const id = ++serial;
    const timer = setTimeout(() => reject(new Error(method)), 5000);
    pending.set(id, { resolve, reject, timer });
    chrome.stdio[3].write(JSON.stringify({ id, method, params, sessionId }) + "\0");
  });
}

function fixture(variant, narrow) {
  return `<!doctype html><html lang="ko"><meta charset="utf-8">
    <style>
      body { font: ${narrow ? 32 : 16}px sans-serif; color-scheme:${narrow ? "dark" : "light"}; background:Canvas; color:CanvasText }
      button { font:inherit; padding:6px }
      section { position:relative; width:fit-content }
      #overlay { position:absolute; inset:0; background:Canvas }
      #stamp { margin-top:12px; width:fit-content; overflow:hidden; white-space:nowrap }
      @media(max-width:360px) { body.clip #stamp { max-width:110px } }
      body.transparent #stamp { opacity:0 }
      body.shift.loading section { transform:translateY(64px) }
    </style>
    <body class="${variant}">
    <section><button id="open" ${variant === "name" ? 'aria-label="조회 범위"' : ""}>조회 권한</button>
      ${variant === "cover" ? '<span id="overlay">알림</span>' : ""}
    </section>
    <div id="stamp">2026-03-01 18:10</div>
    <dialog aria-label="권한 정보"><button autofocus>닫기</button></dialog>
    <script>
      const modal = document.querySelector("dialog");
      const trigger = document.querySelector("#open");
      trigger.onclick = () => modal.showModal();
      modal.querySelector("button").onclick = () => modal.close();
      modal.onclose = () => { if (document.body.classList.contains("focus")) trigger.blur() };
    </script></body></html>`;
}

async function observe(variant, narrow) {
  const { targetId } = await command("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await command("Target.attachToTarget", { targetId, flatten: true });
  const call = (method, params) => command(method, params, sessionId);
  async function evaluate(expression) {
    const response = await call("Runtime.evaluate", { expression, returnByValue: true, awaitPromise: true });
    assert.equal(response.exceptionDetails, undefined, response.exceptionDetails?.exception?.description);
    return response.result.value;
  }
  async function press(key, code) {
    for (const type of ["keyDown", "keyUp"]) {
      const text = key === "Enter" && type === "keyDown" ? "\r" : "";
      await call("Input.dispatchKeyEvent", { key, code: key, type, text, windowsVirtualKeyCode: code });
    }
    await evaluate("new Promise(done => requestAnimationFrame(() => requestAnimationFrame(() => done(true))))");
  }
  try {
    await call("Emulation.setDeviceMetricsOverride", { width: narrow ? 320 : 800, height: 420,
      deviceScaleFactor: 1, mobile: false });
    const { frameTree } = await call("Page.getFrameTree");
    await call("Page.setDocumentContent", { frameId: frameTree.frame.id, html: fixture(variant, narrow) });
    await evaluate("document.fonts.ready.then(() => true)");
    const { data } = await call("Page.captureScreenshot", { format: "png" });
    const { nodes } = await call("Accessibility.getFullAXTree");
    const buttons = nodes.filter(node => !node.ignored && node.role?.value === "button");
    assert.equal(buttons.length, 1);
    const checks = await evaluate(`(async () => {
      const button = document.querySelector("#open"), stamp = document.querySelector("#stamp");
      const rect = button.getBoundingClientRect();
      const nextFrame = () => new Promise(done => requestAnimationFrame(done));
      const hit = () => document.elementFromPoint(rect.x + rect.width/2, rect.y + rect.height/2);
      const initial = hit();
      document.body.classList.add("loading");
      await nextFrame();
      const during = hit();
      await nextFrame();
      document.body.classList.remove("loading");
      await nextFrame();
      return {
        shift: initial === during && initial === hit(),
        name: ${JSON.stringify(buttons[0].name.value)}.includes(button.innerText),
        cover: initial === button,
        clip: stamp.scrollWidth <= stamp.clientWidth && stamp.getBoundingClientRect().right <= innerWidth,
        transparent: stamp.checkVisibility({opacityProperty:true, visibilityProperty:true})
      };
    })()`);
    const settled = await call("Page.captureScreenshot", { format: "png" });
    assert.ok(data === settled.data, "로딩 후 같은 장면으로 돌아오지 않았습니다.");
    await press("Tab", 9);
    assert.equal(await evaluate("document.activeElement.id"), "open");
    await press("Enter", 13);
    assert.equal(await evaluate("document.activeElement.matches('dialog[open] button')"), true);
    await press("Escape", 27);
    assert.equal(await evaluate("document.querySelector('dialog').open"), false);
    checks.focus = await evaluate("document.activeElement.id === 'open'");
    return { image: data, failed: Object.keys(checks).filter(key => !checks[key]) };
  } finally {
    await command("Target.closeTarget", { targetId });
  }
}

try {
  for (const narrow of [false, true]) {
    const baseline = await observe("approved", narrow);
    assert.deepEqual(baseline.failed, []);
    for (const variant of ["same", "name", "focus", "cover", "transparent", "clip", "shift"]) {
      const current = await observe(variant, narrow);
      const defect = variant !== "same" && (variant !== "clip" || narrow);
      assert.deepEqual(current.failed, defect ? [variant] : [], variant);
      const visual = defect && ["clip", "transparent", "cover"].includes(variant);
      // 이미지 자체는 남기지 않는다. 같은 실행에서 고정된 장면끼리만 비교한다.
      assert.equal(current.image !== baseline.image, visual, variant);
    }
  }
  console.log("ACTUAL_PASS · Chrome · 2 layouts × 8 scenes");
} finally {
  await command("Browser.close").catch(() => chrome.kill());
}
