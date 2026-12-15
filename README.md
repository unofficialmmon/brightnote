# On a Bright Note

**나는 Skill 이름을 외우는 대신, 하려는 일을 말한다.** AI는 프로젝트를 살펴 필요한 절차를 고르고, 판단한 이유와 직접 확인한 결과를 알려 준다.

`brightnote`는 내 개인 개발 워크플로우를 담은 Skill 모음이다. On a Bright Note에는 밝고 좋은 말을 듣길 바라는 마음을 담았다.

> 주문 목록을 모던하게 바꿔 줘.

- **설계** — 운영자가 여러 주문을 대조한다면 표는 남긴다. 금액 자릿수를 맞추고 보류 상태를 글자로 구별한다. 주문마다 카드를 열어 봐야 하는 방식은 피한다.
- **확인** — ‘택배만 보기’를 켜고 같은 금액의 두 주문 중 어느 쪽이 보류인지 읽어 본다. 화면을 열지 못했다면 확인하지 못했다고 쓴다.
- **다음 작업** — 프로젝트가 허용한 곳에서 표를 유지한 이유를 다시 읽는다. 다른 화면까지 표로 만들 근거는 아니다.

[가상 주문 목록에서 직접 해 보기](examples/orders/README.md) · [프로젝트 결정 기록·재사용](skills/project-decisions.md) · [출처와 채택 이유](SOURCES.md)

## 여러 프로젝트에서 쓰려면

[호스트별 준비 방법](docs/instructions.md)에 따라 [개인 원칙](instructions/global.md)과 기본 역할 11개를 한 번 연결한다. 그다음부터는 프로젝트에서 `codex`, `claude`, `pi` 중 하나만 실행하면 된다. `./brightnote bundle --namespaced`는 기본 역할에 `brightnote-`를 붙인 묶음을 미리 보여 준다. 설치나 설정 변경은 하지 않는다.

“이 프로젝트에 맞는 AGENTS.md 만들어 줘”와 “기존 개발 지침이 지금 프로젝트와 맞는지 검토해 줘”는 [tech-docs](skills/tech-docs/SKILL.md)에서 다룬다. 검토만 요청하면 파일을 바꾸지 않는다. [실제 로딩](evals/instructions.md)과 [전환 전 점검 결과](evals/continuity.md)를 확인하고 전환한다.

자연어로 요청해도 되고, 역할을 직접 고를 때는 Codex의 `$brightnote-lean-code`, Claude Code의 `/brightnote-lean-code`, Pi의 `/skill:brightnote-lean-code`처럼 쓴다. Pi에서는 [선택적으로 여섯 단축 명령](docs/instructions.md#명시-명령과-pi-단축-명령)을 연결해도 이미 읽힌 역할을 다시 등록하지 않는다.

## 다른 프로젝트에서 Pi로 시작하기

상시 배치 없이 한 번만 사용하거나 Pi 단축 명령을 시험할 때는 작업할 프로젝트에서 **Brightnote 저장소의 절대 경로**를 지정한다. Pi 1.10.0에서 확인했다.

```sh
cd /path/to/my-project
pi -e /path/to/brightnote/pi/brightnote.ts
```

상시 묶음이 없으면 이 실행에서만 [Pi 확장](pi/brightnote.ts)이 기본 역할 11개와 아래 단축 명령을 제공한다. 기존 `AGENTS.md`는 그대로 읽는다. Brightnote의 `AGENTS.md`를 복사하거나 홈 설정을 바꿀 필요가 없다.

- **처음 보는 프로젝트**: “기존 지침을 따라 빈 검색어 처리 방침과 그 이유를 찾아 줘. README에서 운영 데이터 없이 로컬로 실행하는 방법을, 기존 테스트에서 빈 검색어를 넣었을 때 기대하는 결과를 찾아 줘. 근거가 있는 파일도 알려 줘. 실행하거나 수정하지 마.”
- **자연어**: “바뀐 주문 화면에서 택배 주문을 직접 비교해 줘”라고 말한다. Pi가 제공한 설명을 보고 모델이 필요한 본문을 읽는다.
- **명시 명령**: `/qa 바뀐 주문 화면에서 택배 주문을 직접 비교해 줘`처럼 쓴다. 대상이 이미 분명하면 `/qa`만 입력해도 된다. `/write`는 요청에 따라 문서 구성과 문장 편집 중 하나를 고른다. `/handoff`는 인계문을 쓰며 워커를 실행하지 않는다.
- **충돌**: 기존 명령은 유지하고 건너뛴 이름을 경고한다. 예를 들어 다른 `/skill:lean-code`가 있으면 Brightnote의 `/review`도 등록하지 않는다. 경고가 난 이름은 Brightnote 명령으로 가정하지 않는다.
- **결정 재사용**: 대상 프로젝트가 허용한 결정 문서만 사용한다. 위치가 정해져 있지 않으면 기록하지 않는다. 필요하면 기존 지침에 “프로젝트 결정은 `docs/decisions.md`에서만 읽고 쓴다”처럼 허용 범위만 명시한다.

## 하려는 일로 시작한다

자연어가 기본이다. Pi 확장과 `brightnote show`는 [같은 연결표](pi/aliases.json)를 사용한다. `show`는 문서를 조회할 뿐 호스트 명령을 등록하지 않는다.

| 이렇게 말한다 | 필요한 역할 | 입구 |
|---|---|---|
| “구현하지 말고 어디부터 바꿀지 정리해 줘” | [change-plan](skills/change-plan/SKILL.md) — 영향받는 곳, 작업 순서, 완료 근거 | `/plan` |
| “관리자 화면을 깔끔하고 세련되게” | [ui-benchmark](skills/ui-benchmark/SKILL.md) — 유지·변경·기각할 선택과 이유 | `/design` |
| “이 브랜치 리뷰해 줘” | [lean-code](skills/lean-code/SKILL.md) — 실제로 문제가 생기는 조건과 영향 | `/review` |
| “바뀐 화면에서 그 일을 직접 해 봐” | [user-qa](skills/user-qa/SKILL.md) — 행동, 기대, 실제 결과, 미확인 항목 | `/qa` |
| “이 변경 PR 설명 써 줘”, “문장만 다듬어 줘” | 구성은 [tech-docs](skills/tech-docs/SKILL.md), 표현은 [natural-writing](skills/natural-writing/SKILL.md) | `/write` |
| “다음 세션이 이어갈 수 있게 정리해 줘” | [tech-docs](skills/tech-docs/SKILL.md) — 중단 지점, 근거, 다음 행동과 승인 범위 | `/handoff` |

- 계획이나 설계만 요청하면 거기서 멈춘다. 화면까지 바꾸면 설계에서 정한 과업을 실제로 확인한다.
- “이 저장소에서 지울 것 찾아 줘”, “주석이 맞는지 봐 줘”도 [읽기 전용 점검](skills/lean-code/SKILL.md)이다. “2번만 고쳐 줘”처럼 수정을 요청해야 해당 항목을 다시 확인하고 고친다.
- 리뷰는 변경에 따라 [모듈과 소비자](skills/architecture/SKILL.md), [신뢰 경계](skills/security-review/SKILL.md), [수정 전후의 회귀 증거](skills/regression-proof/SKILL.md)를 추가로 본다.
- 정식 합의가 필요할 때만 [intake](skills/intake/SKILL.md)를 쓴다. 승인된 브리프의 구현·독립 검토·인수 근거가 필요할 때만 [workflow](skills/workflow/SKILL.md)를 쓴다. 워커 실행과 결과 회수는 승인된 경우에만 Orca에 맡긴다.

## 프로젝트 문서 관리하기

Pi의 `/write`는 한 문서의 구성이나 표현을 다룬다. 여러 문서의 관계를 확인하거나 정리할 때는 [문서 관리 Skill 2개](docs-skills/README.md) 중 필요한 것을 별도로 불러온다. 두 Skill은 기본 역할 11개와 CLI 묶음, Pi 단축 명령에 포함되지 않는다.

- “CLI 옵션을 바꿨어. 예전 사용법이 남은 문서를 찾아서 맞춰 줘.” → [docs-upkeep](docs-skills/docs-upkeep/SKILL.md)는 기존 문서 형식을 따르면서 코드와 설명, 색인과 링크를 함께 확인한다.
- “배포 문서가 여러 곳에 흩어져 있어. 옮기기 전에 목록과 정리안만 보여 줘.” → [docs-reorg](docs-skills/docs-reorg/SKILL.md)를 **이름으로 직접 호출**한다. 조사와 계획은 읽기 전용이며, 이동·통합·삭제는 별도 승인이 필요하다.

## 프로젝트에 맞는 기술 자료 찾기

기본 역할 11개와 [기술 Skill 66개](library/README.md)를 나눠 뒀다. 사용자는 평소처럼 하려는 일을 설명하면 된다. 어떤 기술 자료를 함께 제공할지 고를 때만 CLI를 쓴다. **Python 3.11 이상**이면 패키지 설치나 로그인 없이 실행할 수 있다.

```sh
./brightnote                         # 현재 폴더의 기술 단서와 추천 이유
./brightnote suggest ./examples/orders/project
./brightnote find react              # 이름·분야·역할 검색
./brightnote show /handoff           # 인계 절차가 있는 문서 조회
./brightnote check                   # 11개 역할과 66개 기술 자료 검사
./brightnote bundle mybatis vite     # 기본 역할 + 두 기술 자료 미리보기
```

추천은 루트 파일과 `package.json`의 선언을 근거로 한다. 예를 들어 `pom.xml`만 있으면 Maven을 제안하고 Spring까지 추정하지 않는다. 주문 예제처럼 단서가 없으면 빈 목록이다. 자동화에는 `./brightnote suggest --json`을 쓴다.

`./brightnote bundle mybatis vite --out ./my-skills`는 **새 폴더**에만 13개 Skill과 공통 규칙·참조·라이선스를 내보낸다. 기존 폴더에는 쓰지 않는다. 호스트가 이 경로를 읽을 수 있도록 제공하는 일과 [시작 지침](AGENTS.md) 적용은 별개다. 원본의 도구 예시나 권한 표기는 실행 허가가 아니다.

[CLI 벤치마크와 사용 규약](docs/cli.md) · [기술 자료의 출처와 조건](library/catalog.json)

## 확인한 범위

설치기·동기화·전역 활성화는 포함하지 않는다. 기본 역할을 참조할 때는 각 폴더와 공통 파일 `skills/project-decisions.md`의 상대 위치를 유지한다. 문서 관리 Skill은 각각 부속 파일을 포함한 폴더 단위로 쓴다.

가상 주문 사례에서 Codex의 Sol과 Pi의 Astra는 이전 대화 없이도 결정 문서에서 표를 유지한 이유를 찾아 설계와 QA에 반영했다. 두 호스트 모두 요청에 맞는 Skill과 공통 규칙을 먼저 읽으라는 지침을 함께 받았다. **파일만 제공했을 때는 이유를 놓친 경우도 있었다.**

[주문 예제의 대조 결과](examples/orders/README.md) · [다른 역할의 확인 범위](examples/checks.md) · [26개 경계 사례와 결과](evals/results.md)

[Pi 새 세션 시험](evals/results.md#새-세션에서-실제-모델로-확인한-주문-비교)에서는 자연어 요청과 `/qa` 모두 `user-qa`를 사용했다. 두 세션 모두 첫 세션이 기록한 이유를 찾아 실제 Chrome에서 보류 주문을 가려냈다. **화면을 직접 확인하려면 Pi에서 사용할 수 있는 브라우저 도구가 별도로 필요하다.**

`python3 -B -m unittest discover -s tests -v`로 [CLI 테스트](tests/test_cli.py)와 [문서 관리 테스트](tests/test_docs_skills.py)를 실행한다. Pi가 있으면 [Pi 연결 검사](tests/test_pi.py)도 모델 요청 직전까지 실행한다.
