import { lstatSync, readFileSync, readdirSync, realpathSync } from "node:fs";
import { homedir } from "node:os";
import { isAbsolute, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import type { ExtensionAPI, ExtensionContext } from "@earendil-works/pi-coding-agent";

const prompts = fileURLToPath(new URL("./prompts/", import.meta.url));
const aliases: Record<string, string[]> = JSON.parse(
  readFileSync(new URL("./aliases.json", import.meta.url), "utf8"),
);

function warn(ctx: ExtensionContext, names: string[]) {
  const message = `Brightnote: 명령이 겹치거나 대상 Skill의 출처를 확인할 수 없어 건너뛰었습니다: ${names.join(", ")}`;
  if (ctx.hasUI) ctx.ui.notify(message, "warning");
  else console.error(message);
}

/** 명시한 경로가 유효하지 않더라도 홈이나 저장소로 대체하지 않는다. */
function trustedDirectory(path: string) {
  if (!isAbsolute(path) || path.split(/[\\/]/).includes("..")) return false;
  try {
    return lstatSync(path).isDirectory() && realpathSync(path) === resolve(path);
  } catch {
    return false;
  }
}

/** 개인 묶음이 있으면 이미 로드된 역할에만 연결하고, 없으면 일회용 원본을 제공한다. */
export default function brightnote(pi: ExtensionAPI) {
  const custom = process.env.BRIGHTNOTE_SKILLS_DIR;
  const personal = custom ?? join(homedir(), ".agents", "skills", "brightnote");
  const installed = custom !== undefined || !!lstatSync(personal, { throwIfNoEntry: false });
  const root = installed ? personal : fileURLToPath(new URL("../skills/", import.meta.url));
  const prefix = installed ? "brightnote-" : "";
  const offered = new Map<string, string>();

  pi.on("resources_discover", (_, ctx) => {
    // Pi는 동명 확장 명령을 review:1, review:2처럼 표시한다.
    const existing = new Map(pi.getCommands().map(cmd => [cmd.name.replace(/:\d+$/, ""), cmd]));
    const available = new Set<string>();
    const skillPaths: string[] = [];
    const skipped: string[] = [];
    offered.clear();

    // 상시 배치에서는 Pi가 제외했거나 다른 출처에서 읽은 역할을 원본으로 대체하지 않는다.
    const ready = (!installed || trustedDirectory(root)) &&
      lstatSync(join(root, "project-decisions.md"), { throwIfNoEntry: false })?.isFile();
    for (const entry of ready ? readdirSync(root, { withFileTypes: true }) : []) {
      if (!entry.isDirectory() || !entry.name.startsWith(prefix)) continue;
      const path = join(root, entry.name, "SKILL.md");
      const command = existing.get(`skill:${entry.name}`);
      if (installed && (!command || !lstatSync(path, { throwIfNoEntry: false })?.isFile())) continue;
      const duplicate = !installed && existing.has(`skill:brightnote-${entry.name}`);
      if (duplicate || (command && command.sourceInfo.path !== path)) {
        skipped.push(`/skill:${entry.name}`);
        continue;
      }
      if (!command) skillPaths.push(path);
      available.add(entry.name.slice(prefix.length));
    }

    // 확장 명령은 동명 프롬프트를 가리므로 Pi의 프롬프트 등록 순서를 따른다.
    for (const [alias, roles] of Object.entries(aliases)) {
      const name = alias.slice(1);
      if (existing.has(name) || roles.some(role => !available.has(role))) {
        skipped.push(alias);
      } else {
        offered.set(alias, join(prompts, `${name}.md`));
      }
    }
    if (skipped.length) warn(ctx, skipped);
    return { skillPaths, promptPaths: [...offered.values()] };
  });

  pi.on("input", (event, ctx) => {
    if (event.source === "extension" || !event.text.startsWith("/")) return;
    const alias = event.text.split(/\s/, 1)[0];
    const path = offered.get(alias);
    if (!path) return;

    // 다른 확장이 같은 발견 단계에서 먼저 제공한 프롬프트도 가로채지 않는다.
    const commands = pi.getCommands();
    const owner = commands.find(cmd => cmd.name === alias.slice(1));
    if (owner?.sourceInfo.path !== path) {
      warn(ctx, [alias]);
      return;
    }
    const roles = aliases[alias];
    for (const role of roles) {
      const id = prefix + role;
      const skill = commands.find(cmd => cmd.name === `skill:${id}`);
      if (skill?.sourceInfo.path !== join(root, id, "SKILL.md")) {
        warn(ctx, [`/skill:${id}`, alias]);
        return { action: "handled" };
      }
    }

    const args = event.text.slice(alias.length).trimStart();
    if (alias === "/write") {
      // 작성과 표현 편집은 요청의 의미로 구분한다. 인용부호와 줄바꿈은 원문대로 둔다.
      let text = readFileSync(path, "utf8").trimEnd();
      for (const role of roles) text = text.replace(role, prefix + role);
      return { action: "transform", text: text.replace("$@", () => args) };
    }
    const task = alias === "/handoff" ? `다음 세션 인계문을 작성해 주세요.\n${args}` : args;
    return { action: "transform", text: `/skill:${prefix}${roles[0]} ${task}` };
  });

  if (installed) return;
  pi.on("before_agent_start", event => {
    event.systemPromptOptions.promptGuidelines.push(
      "요청이 Brightnote Skill 설명과 맞으면 해당 SKILL.md와 본문에서 요구하는 공통 규칙을 먼저 읽고 따르세요. 이름과 설명은 본문이 아닙니다. 이미 전달된 본문은 다시 열 필요가 없습니다.",
    );
  });
}
