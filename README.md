# On a Bright Note

**나는 Skill 이름을 외우는 대신, 하려는 일을 말한다.** AI는 프로젝트를 살펴 필요한 절차를 고르고, 판단한 이유와 직접 확인한 결과를 알려 준다.

`brightnote`는 내 개인 개발 워크플로우를 담은 Skill 모음이다. On a Bright Note에는 밝고 좋은 말을 듣길 바라는 마음을 담았다.

> 주문 목록을 모던하게 바꿔 줘.

- **설계** — 운영자가 여러 주문을 대조한다면 표는 남긴다. 금액 자릿수를 맞추고 보류 상태를 글자로 구별한다. 주문마다 카드를 열어 봐야 하는 방식은 피한다.
- **확인** — ‘택배만 보기’를 켜고 같은 금액의 두 주문 중 어느 쪽이 보류인지 읽어 본다. 화면을 열지 못했다면 확인하지 못했다고 쓴다.
- **다음 작업** — 프로젝트가 허용한 곳에서 표를 유지한 이유를 다시 읽는다. 다른 화면까지 표로 만들 근거는 아니다.

[가상 주문 목록에서 직접 해 보기](examples/orders/README.md) · [프로젝트 결정 기록·재사용](skills/project-decisions.md) · [출처와 채택 이유](SOURCES.md)

## 여러 프로젝트에서 쓰려면

[호스트별 준비 방법](docs/instructions.md)에 따라 [개인 원칙](instructions/global.md)과 기본 역할 17개를 한 번 연결한다. 그다음부터는 프로젝트에서 `codex`, `claude`, `pi` 중 하나만 실행하면 된다. `./brightnote bundle --namespaced`는 기본 역할에 `brightnote-`를 붙인 묶음을 미리 보여 준다. 설치나 설정 변경은 하지 않는다.

“이 프로젝트에 맞는 AGENTS.md 만들어 줘”와 “기존 개발 지침이 지금 프로젝트와 맞는지 검토해 줘”는 [tech-docs](skills/tech-docs/SKILL.md)에서 다룬다. 검토만 요청하면 파일을 바꾸지 않는다. [실제 로딩](evals/instructions.md)과 [전환 전 점검 결과](evals/continuity.md)를 확인하고 전환한다.

자연어로 요청해도 되고, 역할을 직접 고를 때는 Codex의 `$brightnote-lean-code`, Claude Code의 `/brightnote-lean-code`, Pi의 `/skill:brightnote-lean-code`처럼 쓴다. Pi에서는 [선택적으로 여섯 단축 명령](docs/instructions.md#명시-명령과-pi-단축-명령)을 연결해도 이미 읽힌 역할을 다시 등록하지 않는다.

## 다른 프로젝트에서 Pi로 시작하기

상시 배치 없이 한 번만 사용하거나 Pi 단축 명령을 시험할 때는 작업할 프로젝트에서 **Brightnote 저장소의 절대 경로**를 지정한다. Pi 1.10.0에서 확인했다.

```sh
cd /path/to/my-project
pi -e /path/to/brightnote/pi/brightnote.ts
```

상시 묶음이 없으면 이 실행에서만 [Pi 확장](pi/brightnote.ts)이 기본 역할과 아래 단축 명령을 제공한다. 기존 `AGENTS.md`는 그대로 읽는다. Brightnote의 `AGENTS.md`를 복사하거나 홈 설정을 바꿀 필요가 없다.

- **처음 보는 프로젝트**: “기존 지침을 따라 빈 검색어 처리 방침과 그 이유를 찾아 줘. README에서 운영 데이터 없이 로컬로 실행하는 방법을, 기존 테스트에서 빈 검색어를 넣었을 때 기대하는 결과를 찾아 줘. 근거가 있는 파일도 알려 줘. 실행하거나 수정하지 마.”
- **자연어**: “바뀐 주문 화면에서 택배 주문을 직접 비교해 줘”라고 말한다. Pi가 제공한 설명을 보고 모델이 필요한 본문을 읽는다.
- **명시 명령**: `/qa 바뀐 주문 화면에서 택배 주문을 직접 비교해 줘`처럼 쓴다. 대상이 이미 분명하면 `/qa`만 입력해도 된다. `/write`는 요청에 따라 문서 구성과 문장 편집 중 하나를 고른다. `/handoff`는 인계문을 쓰며 워커를 실행하지 않는다.
- **충돌**: 기존 명령은 유지하고 건너뛴 이름을 경고한다. 예를 들어 다른 `/skill:lean-code`가 있으면 Brightnote의 `/review`도 등록하지 않는다. 경고가 난 이름은 Brightnote 명령으로 가정하지 않는다.
- **결정 재사용**: 대상 프로젝트가 허용한 결정 문서만 사용한다. 위치가 정해져 있지 않으면 기록하지 않는다. 필요하면 기존 지침에 “프로젝트 결정은 `docs/decisions.md`에서만 읽고 쓴다”처럼 허용 범위만 명시한다.

## 하려는 일로 시작한다

자연어가 기본이다. Pi 확장과 `brightnote show`는 [같은 연결표](pi/aliases.json)를 사용한다. `show`는 문서를 조회할 뿐 호스트 명령을 등록하지 않는다.

| 이렇게 말한다 | 필요한 역할 | 입구 |
|---|---|---|
| “주문 목록에 이름 검색을 추가해 줘” | [production-quality](skills/production-quality/SKILL.md) — 기존 필터와 함께 검색하고, 결과가 없을 때 검색어만 지워도 필터가 유지되는지 확인한다. | 자연어 |
| “지금 버전으로 충분할까, 새 라이브러리가 필요할까?” | [research](skills/research/SKILL.md) — 현행 유지와 대안을 비교하고, 공식 지원과 직접 확인한 결과를 구분한다. | 자연어 |
| “어디부터 바꿀까?”, “구버전과 신버전이 같이 쓰는 DB를 어떻게 옮길까?” | [change-plan](skills/change-plan/SKILL.md) — 영향받는 곳과 작업 순서, 업그레이드·데이터 이전 시 전환과 복구 조건 | `/plan` |
| “관리자 화면을 다듬고 싶어. 좁은 화면에서는 표를 카드로 바꿀까?” | [ui-benchmark](skills/ui-benchmark/SKILL.md) — 사용자가 함께 볼 값과 다음 행동을 기준으로 배치·밀도를 결정한다. | `/design` |
| “웹에서 키보드로 탭을 바꿀 수 있어?”, “모달을 닫으면 포커스가 사라져” | [web-accessibility](skills/web-accessibility/SKILL.md) — 접근성 기준과 실제 조작 결과, 보조기술로 확인한 범위를 구분한다. | 자연어 |
| “검색이 왜 느려졌어?”, “캐시를 넣고 정말 빨라졌어?” | [performance](skills/performance/SKILL.md) — 기다린 시간을 구간별로 대조하고, 같은 결과를 더 빨리 얻었는지 확인한다. | 자연어 |
| “CI에서만 왜 깨져?”, “접수는 됐는데 결과가 없어. 이 로그만 봐 줘” | [debugging](skills/debugging/SKILL.md) — 정상·실패를 비교하고 로그·지표·추적으로 확인한 단계와 더 필요한 기록을 구분한다. | 자연어 |
| “재시도하면 두 번 적립될 수 있어?” | [data-integrity](skills/data-integrity/SKILL.md) — 중복 요청·동시 실행·부분 실패 뒤의 저장값과 외부 처리 결과를 대조한다. | 자연어 |
| “이 상태가 두 업무에서 같은 뜻이야?”, “모듈 설계에서 더 정할 게 있어?” | [architecture](skills/architecture/SKILL.md) — 업무 규칙을 사례로 대조한다. [모듈 설계 논의](evals/README.md#여러-차례-이어지는-설계-논의)에서는 책임과 소비자 영향을 짚고 이번에 정할 일과 후속 과제를 구분한다. | 자연어 |
| “이 리팩토링에서 어떤 테스트가 필요해?” | [regression-proof](skills/regression-proof/SKILL.md) — 어떤 동작을 어디서 비교할지 정한다. 설계만 요청하면 실행하지 않는다. | 자연어 |
| “이 브랜치 리뷰해 줘”, “받은 리뷰 의견이 아직 맞아?” | [lean-code](skills/lean-code/SKILL.md) — 지적한 문제가 생기는 조건과 제안한 수정의 부작용을 따로 검토한다. | `/review` |
| “좁은 화면에서도 긴 이름 두 개를 구별할 수 있는지 직접 봐 줘” | [user-qa](skills/user-qa/SKILL.md) — 실제 진입점에서 과업을 수행하고 조건별 결과와 미확인 범위를 구분한다. | `/qa` |
| “사용법과 예제가 일치해?”, “문장만 다듬어 줘” | 한 문서의 구성·용어와 예제는 [tech-docs](skills/tech-docs/SKILL.md), 한국어 교정과 표현 편집은 [natural-writing](skills/natural-writing/SKILL.md) | `/write` |
| “다음 세션이 이어갈 수 있게 정리해 줘” | [tech-docs](skills/tech-docs/SKILL.md) — 중단 지점, 근거, 다음 행동과 승인 범위 | `/handoff` |

- 기능 구현을 요청하면 별도 지시 없이 바뀐 흐름에서 놓친 부분을 찾아 고치고 다시 확인한다. 화면에서는 키보드 조작과 좁은 폭을, 팀별 집계에서는 다른 팀의 값이 섞이는지를 살핀다. [같은 요청으로 비교한 결과](evals/results.md#기능-구현-요청의-자동-보완)를 볼 수 있다.
- 계획이나 설계만 요청하면 거기서 멈춘다. 화면까지 바꾸면 설계에서 정한 과업을 실제로 확인한다. [창고별 재고 예제](evals/README.md#디자인과-화면-qa-추가-사례)처럼 수량이 보여도 어느 창고의 수량인지 알 수 없다면 과업은 실패다.
- 선택형 [mockup-rounds](design-skills/mockup-rounds/SKILL.md)로 만든 시안은 [최종본에서 약속한 일을 끝낼 수 있는지](evals/README.md#시안의-선택과-완료-확인) 확인한다. 목록이 열려도 필요한 상세로 갈 수 없으면 미완성이다. 시안 확인은 제품 검증이 아니다.
- [데이터 이전·운영 진단 예제](evals/README.md#마이그레이션과-운영-진단-추가-사례)처럼 재고 총합만으로 구역별 수량을, 실패 로그 수만으로 영향을 받은 고객 수를 판단하지 않는다. 계획이나 기록 검토를 요청해도 실제 데이터 이전이나 운영 조회는 하지 않는다.
- “이 저장소에서 지울 것 찾아 줘”, “주석이 맞는지 봐 줘”도 [읽기 전용 점검](skills/lean-code/SKILL.md)이다. “2번만 고쳐 줘”처럼 수정을 요청해야 해당 항목을 다시 확인하고 고친다.
- 리뷰는 변경에 따라 [모듈과 소비자](skills/architecture/SKILL.md), [신뢰 경계](skills/security-review/SKILL.md), [수정 전후의 회귀 증거](skills/regression-proof/SKILL.md)를 추가로 본다.
- “이 기능이 정말 필요해?”에는 [change-plan](skills/change-plan/SKILL.md)으로 실제로 막힌 단계와 제안한 수단을 구분한다. [문장 교정·사용법·리뷰·요구사항 예제](evals/README.md#글쓰기와-리뷰-의견-요구사항-추가-사례)에서 요청별로 어디까지 확인하는지 볼 수 있다.
- 정식 합의가 필요할 때만 [intake](skills/intake/SKILL.md)를 쓴다. 승인된 브리프의 구현·독립 검토·인수 근거가 필요할 때만 [workflow](skills/workflow/SKILL.md)를 쓴다. 워커 실행과 결과 회수는 승인된 경우에만 Orca에 맡긴다.

## 배포·게시 결과 확인하기

“패키지를 게시했는데 정산 앱도 그 버전을 써?”처럼 특정 변경이 어디까지 반영됐는지 묻는다면 [release-verification](ops-skills/release-verification/SKILL.md)을 쓴다.

## 운영 구성 검토하기

“백업이 성공했어. 이 구성으로 한 시간 안에 업무를 재개할 수 있어?”처럼 현재 구성이 운영 요구를 충족하는지 묻는다면 [operations-review](ops-skills/operations-review/SKILL.md)를 쓴다.

두 운영 역할은 기본 묶음에 없는 **실험용 Skill**이며 읽기 전용이다. 기본 역할만 쓸 때보다 판단이 나아지는지는 아직 검증하지 않았다. [운영 Skill 선택과 호스트별 호출 방법](ops-skills/README.md)에서 동명 Skill 주의사항과 Pi 단독 호출 방법을 확인한다.

## 시안을 비교하며 좁혀 가기

“시안 세 개씩 보면서 하나로 좁혀 가자”처럼 시안을 만들고 고르는 일을 회차별로 반복한다면 [mockup-rounds](design-skills/mockup-rounds/SKILL.md)를 쓴다. 화면 수와는 무관하다. 배치를 한 번 묻고 끝낼 일이라면 [ui-benchmark](skills/ui-benchmark/SKILL.md)로 충분하다.

이 역할도 기본 묶음에 없는 **실험용 Skill**이다. 시안 파일은 만들지만 제품 코드는 바꾸지 않는다. 기본 역할만 쓸 때보다 나은지는 아직 검증하지 않았다. 폴더만 호스트에 제공하고 Codex는 `$mockup-rounds`, Claude Code는 `/mockup-rounds`, Pi는 `/skill:mockup-rounds`로 부른다. 같은 이름의 Skill이 이미 있다면 [불러온 경로부터 확인한다](ops-skills/README.md#호스트에서-시작하기).

```sh
pi --skill /path/to/brightnote/design-skills/mockup-rounds
```

## 프로젝트 문서 관리하기

Pi의 `/write`는 한 문서의 구성이나 표현을 다룬다. 여러 문서의 관계를 확인하거나 정리할 때는 [문서 관리 Skill 2개](docs-skills/README.md) 중 필요한 것을 별도로 불러온다. 두 Skill은 기본 역할과 CLI 묶음, Pi 단축 명령에 포함되지 않는다.

- “CLI 옵션을 바꿨어. 예전 사용법이 남은 문서를 찾아서 맞춰 줘.” → [docs-upkeep](docs-skills/docs-upkeep/SKILL.md)는 기존 문서 형식을 따르면서 코드와 설명, 색인과 링크를 함께 확인한다.
- “배포 문서가 여러 곳에 흩어져 있어. 옮기기 전에 목록과 정리안만 보여 줘.” → [docs-reorg](docs-skills/docs-reorg/SKILL.md)를 **이름으로 직접 호출**한다. 조사와 계획은 읽기 전용이며, 이동·통합·삭제는 별도 승인이 필요하다.

## 제품과 장기 작업을 점검하려면

구현할 때는 사용자가 얻을 결과와 바뀌면 안 되는 동작을 먼저 정한다. 완료 전에는 개별 검사가 놓치는 조합을 확인한다. 예를 들어 등록 중 계정이 바뀌면 전송 전과 응답 후를 따로 본다. 긴 작업의 재개, 승인 시안 대조, 모바일·데스크톱 QA와 여러 저장소의 기능 누락은 [선택형 품질 역할 10개](quality-skills/README.md)에서 필요한 것만 참고한다. 별도 설치 없이 `./brightnote show product-review`처럼 읽을 수 있다.

## 프로젝트에 맞는 기술 자료 찾기

기본 역할은 작업 절차를 안내한다. [기술 Skill 67개](library/README.md)는 실제 코드와 버전에 맞는 것만 골라 읽는다. [다른 프로젝트에서 원본 경로를 알려 주면](docs/instructions.md#다른-프로젝트에서-기술-자료-찾기) 이름을 몰라도 업무에 맞는 자료를 찾을 수 있다. CLI는 **Python 3.11 이상**이면 패키지 설치나 로그인 없이 실행할 수 있다.

```sh
./brightnote                         # 현재 폴더의 기술 단서와 추천 이유
./brightnote suggest ./examples/orders/project
./brightnote suggest . --depth 2 --exclude archive  # 지정한 깊이의 하위 프로젝트
./brightnote suggest . --details --task test        # 확인된 기술 중 테스트 자료 우선
./brightnote check --optional --references          # 선택형과 기본 역할 참조 관계
./brightnote find 계정 전환 후 저장  # 보안·정합성·사용자 QA
./brightnote find --optional         # 별도 역할 15개
./brightnote show brightnote-user-qa --with-dependencies  # 공통 규칙과 기본 역할
./brightnote doctor                  # 개인 묶음과 원본 차이만 확인
./brightnote find 병목               # 성능 측정과 전후 비교
./brightnote find 도메인 모델링      # 업무 용어와 상태 전이
./brightnote find 기술 조사          # 현행 유지와 도입 대안 비교
./brightnote find API 계약           # 이전 앱과의 호환성, 멱등성
./brightnote find Mapper XML         # MyBatis DSL·생성기와 구분
./brightnote find 웹 캐시 무효화     # React 웹에서 저장 후 이전 값이 보일 때
./brightnote show mybatis            # 출처·제약과 원본 본문
./brightnote show vitest references/features-mocking.md  # 본문이 가리키는 파일
./brightnote show /handoff           # 인계 절차가 있는 문서 조회
./brightnote check                   # 17개 역할과 67개 기술 자료 검사
./brightnote bundle mybatis vite     # 기본 역할 + 두 기술 자료 미리보기
```

`suggest`는 기본적으로 지정 폴더의 알려진 파일명과 `package.json`·`pom.xml`의 직접 선언을 본다. 하위 모듈은 `--depth 1`부터 `--depth 3`까지, 가까운 상위 프로젝트는 `--parents 1`부터 `--parents 3`까지 지정한다. 소스 한 곳을 더 볼 때는 `--source src/map.tsx`처럼 경로를 준다. `pom.xml`에 Spring Boot나 MyBatis가 선언돼 있으면 근거와 함께 추천하고, 선언이 없으면 Maven만 제안한다. 추천이 비어도 `find`로 업무를 검색할 수 있다. 예를 들어 `find 쿼리 최적화`는 성능 분석 역할과 MariaDB·PostgreSQL 자료를 함께 보여 준다. 실제 DB에 맞는 항목만 `show`로 확인한다.

`./brightnote bundle mybatis vite --out ./my-skills`는 **새 폴더**에만 19개 Skill과 공통 규칙·참조·라이선스를 내보낸다. 기존 폴더에는 쓰지 않는다. 호스트가 이 경로를 읽을 수 있도록 제공하는 일과 [시작 지침](AGENTS.md) 적용은 별개다. 원본의 도구 예시나 권한 표기는 실행 허가가 아니다.

**호스트 실행 주의:** `shadcn`과 `playwright-cli`는 호스트에 등록하지 말고 `./brightnote show ID`로 읽는다. 내보낸 원본에도 도구 사전 허용이나 셸 실행으로 해석되는 표기가 남는다. [경고를 확인하는 방법](docs/cli.md#호스트-실행-주의)을 참고한다.

[CLI 벤치마크와 사용 규약](docs/cli.md) · [기술 자료의 출처와 조건](library/catalog.json)

## 확인한 범위

설치기·동기화·전역 활성화는 포함하지 않는다. 기본 역할을 참조할 때는 각 폴더와 공통 파일 `skills/project-decisions.md`의 상대 위치를 유지한다. 문서 관리 Skill은 각각 부속 파일을 포함한 폴더 단위로 쓴다.

가상 주문 사례에서 Codex의 Sol과 Pi의 Astra는 이전 대화 없이도 결정 문서에서 표를 유지한 이유를 찾아 설계와 QA에 반영했다. 두 호스트 모두 요청에 맞는 Skill과 공통 규칙을 먼저 읽으라는 지침을 함께 받았다. **파일만 제공했을 때는 이유를 놓친 경우도 있었다.**

[다섯 리뷰의 항목별 근거와 남은 검증](evals/review-coverage.md)에서 반영 범위를 볼 수 있다. [기록 대조 도구](quality-skills/evidence.md)로 제공된 기능 목록의 차이, 검사 중복, 결함 재발과 릴리스 단위별 누락을 확인할 수 있다.

[주문 예제의 대조 결과](examples/orders/README.md) · [다른 역할의 확인 범위](examples/checks.md) · [초기 26개 경계 사례와 결과](evals/results.md) · [현재 평가 입력 142개와 확인 범위](evals/README.md) · [실사용 검토 반영 전후의 대조](evals/results.md#다섯-실사용-검토를-반영한-오프라인-대조)

[Pi 새 세션 시험](evals/results.md#새-세션에서-실제-모델로-확인한-주문-비교)에서는 자연어 요청과 `/qa` 모두 `user-qa`를 사용했다. 두 세션 모두 첫 세션이 기록한 이유를 찾아 실제 Chrome에서 보류 주문을 가려냈다. **화면을 직접 확인하려면 Pi에서 사용할 수 있는 브라우저 도구가 별도로 필요하다.** 새 프로필이나 독립 컨텍스트에서 시작한다. 시험 계정이 없다고 개인 로그인 세션으로 대신하지 않는다.

`python3 -B -m unittest discover -s tests -v`로 [CLI 테스트](tests/test_cli.py), [문서 관리 테스트](tests/test_docs_skills.py)와 [가상 과제 채점기 검사](tests/test_product_tasks.py)를 실행한다. Pi가 있으면 [Pi 연결 검사](tests/test_pi.py)도 모델 요청 직전까지 실행한다.
