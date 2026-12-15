# 출처와 선택

기본 역할 11개는 원본에서 판단 방법을 참고하고 문장과 주문 예제를 새로 썼다. 아래 비교 자료를 기본 역할에 그대로 넣지 않았다. 경로와 라이선스는 조사한 커밋을 기준으로 적었다. 인기도나 원본의 평가 결과는 brightnote에서 효과가 있다는 근거로 쓰지 않는다.

**원본 그대로인 자료는 따로 구분한다.** [기술 Skill 66개](library/README.md)는 Veyrix의 고정 커밋에서 선택한 디렉터리다. 원본·라이선스·부속 파일을 유지했다. 각각의 경로·리비전·제약은 [기술 자료 목록](library/catalog.json)에 있다. [CLI 비교 출처와 선택 기준](docs/cli.md)도 별도로 기록했다.

**[문서 관리 Skill 2개](docs-skills/README.md)는 별도로 관리한다.** Veyrix용으로 작성한 두 Skill을 Brightnote에 옮긴 뒤 [PR #1](https://github.com/unofficialmmon/brightnote/pull/1)에서 기록 권한, 재편 승인 절차와 문서 검사기를 수정했다. 두 Skill은 MIT 라이선스다. 참고한 자료의 리비전·라이선스와 채택한 판단 기준은 [docs-upkeep의 NOTICE](docs-skills/docs-upkeep/NOTICE)와 [docs-reorg의 NOTICE](docs-skills/docs-reorg/NOTICE)에 있다. 기존 프로젝트에 일률적인 문서 구조나 frontmatter를 요구하지 않는다.

## OpenAI · 프로젝트 지식과 회귀 검사

- [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/): “give Codex a map, not a 1,000-page instruction manual.” [빠른 시작](README.md#다른-프로젝트에서-pi로-시작하기)에서는 새 문서 구조를 요구하지 않고 기존 지침·README·테스트에서 결정 근거와 안전한 실행법, 결과 확인 방법을 찾는다.
- [Iterating development workflows with Codex](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)의 ‘Retrospective’: “Add a regression test when the failure is reproducible and the expected behavior can be asserted reliably.” [정정 처리](skills/project-decisions.md#정정이-오면)에서는 결정의 이유와 검사할 동작을 구분한다. Brightnote는 기존 검사가 놓치는 동작에만 [회귀 검사](skills/regression-proof/SKILL.md)를 제안한다.

## 전역과 프로젝트 지침

2026-12-15에 원문과 설치된 호스트를 대조했다. [사용 기준](docs/instructions.md)과 [격리 시험](evals/instructions.md)에 반영했다. 아래 자료에서는 판단 방법과 사실만 참고했다. 코드·플러그인·문서 양식은 가져오지 않았다. 사례는 구현 가능성의 근거이지 성능 실험이 아니다.

### 근거가 엇갈린 실험과 관찰

| 자료와 조건 | 관찰과 적용 한계 |
|---|---|
| [Evaluating AGENTS.md, v3](https://arxiv.org/html/2602.11988v3) · SWE-bench Lite와 개발자가 지침을 둔 Python 저장소 12개의 CTXbench 138건 | 지침 유무에 따른 과업 성공률의 일반적 개선을 확인하지 못했다. 평균 추론 비용은 20% 넘게 늘었다. 개발자 지침과 자동 생성 지침의 차이는 무지침 대비 효과가 아니다. 저장소 개요 자동 생성 대신 놓치기 쉬운 제약만 남긴다. |
| [On the Impact of AGENTS.md](https://arxiv.org/abs/2601.20404) · Codex, 10개 저장소의 124개 PR | 지침이 있을 때 실행 시간 중앙값 28.64%, 출력 토큰 16.58% 감소를 보고했다. 완료까지의 비용을 본 연구다. 결과의 정확성이나 다른 호스트의 총 추론비 절감을 뜻하지 않는다. |
| [Do Context Files Help Coding Agents?](https://arxiv.org/abs/2607.27250) · Claude Code와 Codex, 3개 저장소 17과업, 288회 | 정답 테스트 기준으로 주입 방식에 따른 뚜렷한 차이를 찾지 못했다. 설계·구현 난도를 설명 파일로 해결하기 어렵다. 작은 표본에서 작은 효과까지 부정할 수는 없다. |
| [Agent READMEs](https://arxiv.org/abs/2511.12884) · 2,303개 파일 관찰, [Does the Agent’s Map Match the Territory?](https://arxiv.org/abs/2611.29916) · 경로와 의존 규칙 대조 | 작은 추가가 누적된다. 두 번째 연구에서 의존 규칙 184개 중 33개는 작성 당시부터 위반을 확인했다. 경로 오류, 의도한 계약, 구현 위반을 따로 조사한다. 현 코드가 무조건 정답은 아니다. |
| [Vercel의 Next.js 16 평가](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) | 버전별 API 과제에서 기본·Skill만 각각 53%, 명시 지시를 더한 Skill 79%, 압축 문서 색인 100%였다. 해당 과제에는 항상 보이는 단서가 유용했다. 모든 기술 문서를 상시 넣거나 전역 지침의 기대 성공률로 환산하지 않는다. |

### 구현 사례에서 가져온 것과 제외한 것

- [OpenAI Harness engineering](https://openai.com/index/harness-engineering/)의 짧은 진입점과 [HumanLayer 회고](https://www.humanlayer.dev/blog/writing-a-good-claude-md)의 단계별 탐색을 개인 원칙의 역할 안내와 프로젝트 근거 찾기에 썼다. [HumanLayer 실제 모노레포](https://github.com/humanlayer/humanlayer/blob/08f6748f390ce95281da36eb2e568ae04f55b09f/CLAUDE.md, Apache-2.0)는 검사 명령과 예외가 더 많다. 회고 당시 줄 수를 합격선으로 삼지 않는다.
- [Anthropic 공식 플러그인의 지침 점검 절차](https://github.com/anthropics/claude-plugins-official/blob/13c93bde72a6e3b1d001eab1bec73f9177f4fe1c/plugins/claude-md-management/skills/claude-md-improver/SKILL.md, 저장소 Apache-2.0)에서 진단과 승인 후 수정을 나누는 방식을 참고했다. 전수 검색·점수표 대신 [tech-docs](skills/tech-docs/SKILL.md)에서 해당 작업의 지침과 반례만 확인한다. [Claude Code 권장 방식](https://code.claude.com/docs/en/best-practices)처럼 실행할 검사와 강제 수단을 구분한다.
- Sentry의 [공통 지침](https://github.com/getsentry/sentry/blob/23459ebfa9238e7bf332d4c1561b31ad656a1e89/AGENTS.md)과 [Claude 진입점](https://github.com/getsentry/sentry/blob/23459ebfa9238e7bf332d4c1561b31ad656a1e89/CLAUDE.md, [FSL-1.1-Apache-2.0](https://github.com/getsentry/sentry/blob/23459ebfa9238e7bf332d4c1561b31ad656a1e89/LICENSE.md))은 원본 한 곳과 가져오기를 결합한다. [uv](https://github.com/astral-sh/uv/blob/5c61cc9be6c348c56bee442000bfec19e3cc8e8c/AGENTS.md, MIT 또는 Apache-2.0)는 기존 기여 안내로 연결한다. 근거는 한 곳에 두되 모든 프로젝트에 파일 둘을 만들지 않는다. Claude에서 상위 경로 가져오기가 빠진 경우도 있었다.
- [Mitchell Hashimoto 회고](https://mitchellh.com/writing/my-ai-adoption-journey)와 [Ghostty 하위 지침](https://github.com/ghostty-org/ghostty/blob/ca07f8c3f775fe437d46722db80a755c2b6e6399/src/inspector/AGENTS.md, MIT)은 반복된 오류를 모듈별 안내나 검사로 푼 사례다. 실수 한 번마다 규칙을 늘리지 않고 근거·검사 누락부터 확인한다.
- [Addy Osmani](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/skill-anatomy.md, MIT)의 선택적 부속 자료와 [Matt Pocock](https://github.com/mattpocock/skills/blob/665a2d04a818b88e57e5f535f958794134857c25/README.md, MIT)의 질문·결정 문서 연결을 비교했다. 절차 분리는 유지하되 문서 한 줄을 고칠 때까지 인터뷰나 ADR 작성을 강제하지 않는다.
- [revfactory/harness](https://github.com/revfactory/harness/blob/92d9f1b29e7af81acebf51a9fcd1832e739a1414/README.md)와 [codex-harness](https://github.com/revfactory/codex-harness/blob/80f8217b5b6d3f220a31f05f9c0adaf09dac40f4/README.md)는 반복적인 전문 역할 협업을 위해 호스트별 작업 자산을 만든다(각 저장소 Apache-2.0). 이번 문제는 개인 진입점과 지침 충돌이다. 팀 생성·장기 실행·대상 저장소 쓰기는 비용과 권한을 늘려 채택하지 않았다.

### 호스트별 판단과 기존 원본

- [AGENTS.md](https://agents.md/)는 공통 파일 관례다. 실제 탐색은 [Codex 지침](https://developers.openai.com/codex/guides/agents-md)·[설정](https://developers.openai.com/codex/config-advanced)·[Skills](https://developers.openai.com/codex/skills), [Claude Code Memory](https://code.claude.com/docs/en/memory)·[Skills](https://code.claude.com/docs/en/skills)·[신뢰](https://code.claude.com/docs/en/security), Pi 1.10.0의 [설정](https://github.com/earendil-works/pi/blob/23b38e60d3506a7fefc2b31db65e680f4d7a8350/packages/coding-agent/docs/configuration.md)·[Skills](https://github.com/earendil-works/pi/blob/23b38e60d3506a7fefc2b31db65e680f4d7a8350/packages/coding-agent/docs/skills.md)·[신뢰](https://github.com/earendil-works/pi/blob/23b38e60d3506a7fefc2b31db65e680f4d7a8350/packages/coding-agent/docs/security.md)와 격리 실행을 기준으로 했다. 이름·경로가 다르게 해석되는 결과 때문에 기존 묶음을 변경하지 않고 별도 이름으로 내보내는 선택지를 추가했다.
- 지정받은 `veyrix/angelfish` 작업 트리(MIT)는 `.git`이 이전 경로를 가리켜 기본 Git 조회가 실패했다. 이동한 보존본의 동일 작업 트리 메타데이터가 이 경로를 역으로 가리킴을 확인했다. 연결을 고치지 않고 HEAD `ad033bccbff0a2425318f98b5bfd321da9a436af`의 객체와 조사한 12개 파일을 바이트 단위로 대조했다. `AGENTS.md`, `LICENSE`, `instructions/global/AGENTS.md`, `catalog/instructions.json`, `docs/agents/`의 `GLOBAL_AGENTS.md`·`GLOBAL_CLAUDE.md`·`PROJECT_AGENTS_AUTHORING_PROMPT.md`, `docs/GLOBAL_SCOPE.md`·`docs/GLOBAL_SCOPE_P0.md`, `cli/src/`의 `instructions.ts`·`global.ts`·`agents.ts`가 일치했다. 개인·팀 소유권 분리와 프로젝트 근거 조사는 계승하고, 홈 동기화와 이전 호스트 가정은 가져오지 않았다.

## addyosmani/agent-skills · [`57d90c8b2`](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488) · [MIT](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/LICENSE)

[docs/skill-anatomy.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/skill-anatomy.md)

설명에는 호출할 때와 물러날 때를 쓴다. 본문에는 판단 예와 확인 가능한 종료 조건을 둔다. brightnote에서는 실제 요청 → 좋은 판단과 잘못된 판단 → 지켜야 할 경계 → 완료 확인 순서로 보여 준다.

## garrytan/gstack · [`e28f6efdd`](https://github.com/garrytan/gstack/tree/e28f6efdd354cb6be5e195e8266a3845e58fba5c) · [MIT](https://github.com/garrytan/gstack/blob/e28f6efdd354cb6be5e195e8266a3845e58fba5c/LICENSE)

[plan-design-review/SKILL.md](https://github.com/garrytan/gstack/blob/e28f6efdd354cb6be5e195e8266a3845e58fba5c/plan-design-review/SKILL.md) · [qa-only/SKILL.md](https://github.com/garrytan/gstack/blob/e28f6efdd354cb6be5e195e8266a3845e58fba5c/qa-only/SKILL.md) · [docs/evals/design-taste-prereg.md](https://github.com/garrytan/gstack/blob/e28f6efdd354cb6be5e195e8266a3845e58fba5c/docs/evals/design-taste-prereg.md)

계획 단계의 디자인 판단과 실행 결과의 검증을 나눴다. 확인만 요청받으면 고치지 않는다. 같은 입력을 Skill 없이도 시도하는 비교 방식을 검증 계획에 넣었다. 원본의 평가 초안은 효과를 증명한 결과가 아니다.

## VoltAgent/awesome-design-md · [`f263c872e`](https://github.com/VoltAgent/awesome-design-md/tree/f263c872e7ca1d41581cfee762df0017ce9018cc) · [getdesign.md License](https://getdesign.md/license) (분석 파일) · [MIT](https://github.com/VoltAgent/awesome-design-md/blob/f263c872e7ca1d41581cfee762df0017ce9018cc/LICENSE) (저장소)

[design-md/github/DESIGN.md](https://github.com/VoltAgent/awesome-design-md/blob/f263c872e7ca1d41581cfee762df0017ce9018cc/design-md/github/DESIGN.md)

getdesign.md가 분석한 GitHub 요금 비교표에서 행 구분, 글자, 간격을 따로 살폈다. 주문번호와 금액을 가로로 따라가기 위해 옅은 가로선을 택했다. 브랜드 서체와 요금제 강조 방식은 보류 상태를 구별하는 데 필요 없어 제외했다. 실제 GitHub 서비스의 사용 시험이나 공식 지침이 아니다.

## mattpocock/skills · [`dc4eb4d7e`](https://github.com/mattpocock/skills/tree/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf) · [MIT](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/LICENSE)

[skills/productivity/grilling/SKILL.md](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/productivity/grilling/SKILL.md) · [skills/engineering/codebase-design/SKILL.md](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/engineering/codebase-design/SKILL.md) · [skills/productivity/handoff/SKILL.md](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/skills/productivity/handoff/SKILL.md)

답에 따라 선택이 갈리는 질문만 남겼다. 두 역할의 접점은 대상·행동·기대다. 다음 세션은 대화 전체 대신 필요한 판단 근거를 원래 위치에서 찾는다. 인계문은 `tech-docs`에서 다음 행동과 승인 경계를 중심으로 쓴다.

## affaan-m/ECC · [`4adeee673`](https://github.com/affaan-m/ECC/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53) · [MIT](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/LICENSE)

[agents/planner.md](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/agents/planner.md) · [skills/continuous-learning-v2/SKILL.md](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/SKILL.md)

반복되는 정정을 프로젝트 안의 개선 후보로 본다. 자동 수집이나 전역 승격은 하지 않는다. `change-plan`에서는 의존성과 실패 비용으로 작업 순서를 정한다.

## deepseek-ai/deepseek-harness · [`5cbf6b8d6`](https://github.com/deepseek-ai/deepseek-harness/tree/5cbf6b8d614020bb10f4c1343b0f26c61a40767f) · [MIT](https://github.com/deepseek-ai/deepseek-harness/blob/5cbf6b8d614020bb10f4c1343b0f26c61a40767f/LICENSE)

[packages/plan/plan-mode/README.md](https://github.com/deepseek-ai/deepseek-harness/blob/5cbf6b8d614020bb10f4c1343b0f26c61a40767f/packages/plan/plan-mode/README.md) · [docs/architecture.md](https://github.com/deepseek-ai/deepseek-harness/blob/5cbf6b8d614020bb10f4c1343b0f26c61a40767f/docs/architecture.md)

조사·제안과 실행을 분리한다. 설계만 요청하면 거기서 멈추고, 변경 결과가 있으면 과업 확인을 잇는다. 필요한 절차만 연결하고 별도 실행기는 만들지 않는다.

## multica-ai/andrej-karpathy-skills · [`2c6061419`](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) · [MIT 표기(플러그인 메타데이터)](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/.claude-plugin/plugin.json)

[CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/CLAUDE.md)

가정과 사실을 분리하고, 요청에 필요한 변경만 한다. 모호한 개선 목표를 관찰할 수 있는 조건으로 바꾼다. 루트에 별도 LICENSE 파일은 확인되지 않아 원문은 가져오지 않았다.

## DietrichGebert/ponytail · [`5cc613617`](https://github.com/DietrichGebert/ponytail/tree/5cc61361772831d090f2f4c37129580d3be692ff) · [MIT](https://github.com/DietrichGebert/ponytail/blob/5cc61361772831d090f2f4c37129580d3be692ff/LICENSE)

[skills/ponytail/SKILL.md](https://github.com/DietrichGebert/ponytail/blob/5cc61361772831d090f2f4c37129580d3be692ff/skills/ponytail/SKILL.md) · [skills/ponytail-review/SKILL.md](https://github.com/DietrichGebert/ponytail/blob/5cc61361772831d090f2f4c37129580d3be692ff/skills/ponytail-review/SKILL.md)

기존 요소부터 찾아 과업을 완결하는 가장 작은 변경을 고른다. 막연한 품질 평가 대신 어느 조건에서 무엇이 달라졌는지 구체적인 사례로 남긴다.

## Graphify-Labs/graphify · [`27692ddce`](https://github.com/Graphify-Labs/graphify/tree/27692ddcecec0e183315329e8f418a7c1ff62244) · [Apache-2.0](https://github.com/Graphify-Labs/graphify/blob/27692ddcecec0e183315329e8f418a7c1ff62244/LICENSE)

[README.md](https://github.com/Graphify-Labs/graphify/blob/27692ddcecec0e183315329e8f418a7c1ff62244/README.md)

업무 문서의 목적과 화면·코드가 어떻게 연결되는지 따라간다. 자료에 직접 드러난 관계와 추론한 관계를 구분한다. 색인 생성이나 자료 전송은 필요 없다.

## Veyrix · `ad033bccbff0a2425318f98b5bfd321da9a436af` · MIT (저장소 `LICENSE`)

로컬 보존본 `~/development/deprecated/veyrix`의 `docs/SKILL_STANDARD.md`에서 호출 설명과 검증 구분을, `sources/gstack-plan-design-review.json`에서 기존 출처 기록을 대조했다. 위 gstack 링크는 보존본의 각색본이 아니라 이번에 직접 확인한 원본이다. Veyrix의 경로·호스트 설정·실행 절차는 옮기지 않았다.

[전환 전 기능 비교](evals/continuity.md)에서는 설치된 여섯 디렉터리의 40개 파일을 Git 객체와 대조했다. 설치본과 일치하는 리비전은 `58ab1d4d91f1d55a88e4acad181c9f1e2c340569`다. 설치 시점이 이 커밋이었다는 뜻은 아니다. 위 고정본과 차이가 난 세 본문은 따로 구분했다. 역할별 `references/`의 다음 자료도 읽었다. 본문·양식이나 호스트 설정은 복사하지 않았다.

- 여섯 역할의 `output-format.md`: 필요한 판정 근거만 채택하고 정해진 보고서 항목이나 분량은 요구하지 않는다.
- `architecture`의 `shared-library-audit.md`의 소비자별 사용·의미 대조, `lean-code`의 `audit.md`·`comments.md`·`review-checklist.md`·`simplify.md`·`defaults.md`의 감사·주석·동작 보존 기준을 참고했다. 구현체 수나 코드 줄 수는 위반 판정 기준으로 쓰지 않는다.
- `security-review`의 `boundary-checks.md`에서 공통 통제·의존성·도구 권한, `intake`의 `brief-template.md`에서 위임 범위·중단 조건, `workflow`의 `acceptance-template.md`·`review-packet.md`에서 독립 검토에 필요한 변경과 증거, 미해결 항목 구분을 참고했다. 회귀 검사의 전후 정상 사례 기준은 `regression-proof/SKILL.md`와 대조했다.

아래 경로는 모두 위 고정본(`ad033bc`)의 `skills/<역할>/SKILL.md`다. 각 디렉터리의 `NOTICE`와 `sources/<역할>.json`도 대조했다. 표의 라이선스는 보존본의 자료에 해당한다. brightnote는 각 역할의 판단 기준을 선별해 새로 썼다.

| 원본 경로 | 원본 라이선스 | 차용한 판단 / 달라진 경계 |
|---|---|---|
| `skills/intake/SKILL.md` | MIT | 목적·제외 범위·확인 기준을 합의한다. 고정된 홈 경로나 전용 명령은 요구하지 않는다. |
| `skills/workflow/SKILL.md` | MIT | 승인본과 구현·독립 검토·인수를 구분한다. 워커 권한을 추정하지 않는다. |
| `skills/lean-code/SKILL.md` | MIT AND Apache-2.0 | 실제 사례와 호출부를 확인한다. 저장소와 주석 점검은 읽기 전용이며 직접 수정은 별도 요청으로 구분한다. |
| `skills/architecture/SKILL.md` | MIT | 제공자와 소비자, 공존하는 버전을 확인한다. 다른 프로젝트 접근을 전제하지 않는다. |
| `skills/security-review/SKILL.md` | MIT | 정책과 실제 통제를 대조한다. 승인된 자료의 방어적 검토만 한다. |
| `skills/regression-proof/SKILL.md` | MIT | 실패 원인, 같은 조건의 전후 결과, 인접 사례를 본다. 실행 여부와 증거 강도를 분리한다. |
| `skills/tech-docs/SKILL.md` | MIT | 독자가 취할 행동을 기준으로 구성한다. 초안 요청과 실제 게시 권한을 구분한다. |
| `skills/natural-writing/SKILL.md` | MIT | 표현을 고치되 숫자·범위·불확실성과 말투를 보존한다. 문서 재구성과 분리한다. |
