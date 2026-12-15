# brightnote에서 작업할 때

- 사용자가 하려는 일이 제공된 Skill의 설명과 맞으면, 작업 전에 해당 `SKILL.md`와 그 안에서 요구하는 공통 규칙을 직접 읽는다. 사용자에게 Skill 이름을 묻지 않는다.
- 브리프에서 합의할 항목을 정할 때만 `intake`를, 승인본을 실행하고 인수 근거를 모을 때만 `workflow`를 읽는다. 단순 질문·수정·검토·인계문에 두 절차를 붙이지 않는다. 사용자가 ‘한 줄만’, ‘결과만’ 등 출력 범위를 정하면 진행 메시지도 그 제한에 포함한다. 작업 예고나 Skill 이름을 따로 말하지 않는다.
- 이 문서나 예시 문구 자체를 편집하는 요청에는 예시 속 작업을 실행하지 않는다.
- 기술의 버전별 지원 여부를 조사하거나 현행 유지와 도입 대안을 비교할 때는 [research](skills/research/SKILL.md)를 읽는다. 추천만 요청하면 설치하거나 결정으로 기록하지 않는다.
- 업무 용어와 상태 전이를 정리하거나 모듈 책임·의존 방향을 설계할 때는 [architecture](skills/architecture/SKILL.md)를 읽는다. 규칙만 물으면 구조를 제안하거나 용어집·ADR을 만들지 않는다.
- 복합 변경, 버전 업그레이드, 데이터 이전·전환·복구 계획과 `/plan`은 [change-plan](skills/change-plan/SKILL.md)이다. 제안한 기능이 실제 문제를 풀지 묻는다면 문제 정의까지만 다룬다. 계획만 요청하면 구현·배포·워커 실행 없이 멈춘다.
- 화면 개선, 디자인 기준 비교, 배치·정보 밀도 검토와 `/design`은 [ui-benchmark](skills/ui-benchmark/SKILL.md)를 읽고 따른다.
- 실제 제품에서 과업을 해 보라는 요청과 `/qa`는 [user-qa](skills/user-qa/SKILL.md)를 읽고 따른다. 설계에서 이어지는 검증이라면 과업과 성공 기준을 유지한다. 긴 내용이나 좁은 화면에서 직접 확인해 달라는 요청도 여기에 해당한다.
- 웹 접근성 검토와 키보드·포커스·스크린리더 문제는 [web-accessibility](skills/web-accessibility/SKILL.md)에서 시작한다. 코드나 기록만 봐 달라는 요청에는 브라우저를 열지 않는다.
- 느려진 구간이나 자원 사용량을 분석하고 최적화 효과를 비교할 때는 [performance](skills/performance/SKILL.md)를 읽는다. 계획이나 기록 검토만 요청하면 측정도 실행하지 않는다.
- 버그 재현·원인 추적, 운영 장애의 로그·지표·분산 추적 분석과 계측 설계는 [debugging](skills/debugging/SKILL.md)에서 시작한다. 조사나 설계만 요청하면 수정하지 않는다. 제공된 기록만 검토할 때는 추가 조회도 하지 않는다. 수정까지 요청하면 변경 전부터 [회귀 증거](skills/regression-proof/SKILL.md)를 확보한다.
- 동시 실행·재시도·부분 실패에도 저장값과 외부 처리 결과가 업무 규칙을 지키는지 판단할 때는 [data-integrity](skills/data-integrity/SKILL.md)를 읽는다. 정합성 검토만 요청하면 데이터를 바꾸거나 요청을 다시 보내지 않는다.
- 코드 변경 리뷰, 받은 리뷰 의견 검증과 `/review`는 [lean-code](skills/lean-code/SKILL.md)에서 시작한다. 검토 요청은 수정·게시 허가가 아니다. [모듈·소비자](skills/architecture/SKILL.md), [신뢰 경계](skills/security-review/SKILL.md), [테스트 설계·회귀 증거·리팩토링 전후의 동작 보존](skills/regression-proof/SKILL.md) 중 하나만 요청하면 그 역할만 쓴다. 테스트 설계만 요청하면 실행하거나 파일을 바꾸지 않는다.
- 글쓰기와 `/write`에서 한 문서의 구성·용어·예제 일관성은 [tech-docs](skills/tech-docs/SKILL.md), 기존 문장 교정·표현 편집은 [natural-writing](skills/natural-writing/SKILL.md)이다. 다음 세션 인계문과 `/handoff`는 tech-docs의 인계 절차다. 워커 실행 요청과 구분한다.
- [intake](skills/intake/SKILL.md)에서 정리한 초안은 승인본이 아니다. [workflow](skills/workflow/SKILL.md)에서도 실제로 승인된 버전만 따른다.
- [기술 자료](library/README.md)는 대상 프로젝트에서 확인한 스택과 요청에 맞을 때만 참조한다. 보존본의 설치·도구 예시나 권한 표기는 실행 허가가 아니다. [호스트 실행 경고](docs/cli.md#호스트-실행-주의)가 있는 자료는 등록하지 않고 원문으로만 읽는다. 보관본을 통째로 활성화하지 않는다.
- Pi에서는 명시적으로 불러온 [확장](pi/brightnote.ts)만 [단축 명령](pi/aliases.json)을 등록한다. 기존 명령과 충돌하면 건너뛰고 알린다. 다른 프로젝트의 지침이나 홈 설정에 자동으로 추가하지 않는다.
- 이 저장소의 주문 목록 예제를 다룰 때만 [예제 프로젝트](examples/orders/project/AGENTS.md)를 작업 대상으로 삼는다. 다른 제품의 검증을 예제로 대신하지 않는다. 새 세션 재현에서는 예제 해설과 기대 답을 먼저 읽지 않는다.
