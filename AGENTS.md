# brightnote에서 작업할 때

- 사용자가 하려는 일이 제공된 Skill의 설명과 맞으면, 작업 전에 해당 `SKILL.md`와 그 안에서 요구하는 공통 규칙을 직접 읽는다. 사용자에게 Skill 이름을 묻지 않는다.
- 브리프에서 합의할 항목을 정할 때만 `intake`를, 승인본을 실행하고 인수 근거를 모을 때만 `workflow`를 읽는다. 단순 질문·수정·검토·인계문에 두 절차를 붙이지 않는다. 사용자가 ‘한 줄만’, ‘결과만’ 등 출력 범위를 정하면 진행 메시지도 그 제한에 포함한다. 작업 예고나 Skill 이름을 따로 말하지 않는다.
- 이 문서나 예시 문구 자체를 편집하는 요청에는 예시 속 작업을 실행하지 않는다.
- 복합 변경의 계획과 `/plan`은 [change-plan](skills/change-plan/SKILL.md)이다. 계획만 요청하면 구현·워커 실행 없이 멈춘다.
- 화면을 다듬거나 디자인 기준을 비교하는 요청과 `/design`은 [ui-benchmark](skills/ui-benchmark/SKILL.md)를 읽고 따른다.
- 실제 제품에서 과업을 해 보라는 요청과 `/qa`는 [user-qa](skills/user-qa/SKILL.md)를 읽고 따른다. 두 일이 이어지면 설계에서 정한 과업을 바꾸지 않는다.
- 코드 변경 리뷰와 `/review`는 [lean-code](skills/lean-code/SKILL.md)에서 시작한다. [모듈·소비자](skills/architecture/SKILL.md), [신뢰 경계](skills/security-review/SKILL.md), [회귀 증거](skills/regression-proof/SKILL.md) 중 하나만 요청하면 그 역할만 쓴다.
- 글쓰기와 `/write`에서 구조는 [tech-docs](skills/tech-docs/SKILL.md), 기존 문장 편집은 [natural-writing](skills/natural-writing/SKILL.md)이다. 다음 세션 인계문과 `/handoff`는 tech-docs의 인계 절차다. 워커 실행 요청과 구분한다.
- [intake](skills/intake/SKILL.md)에서 정리한 초안은 승인본이 아니다. [workflow](skills/workflow/SKILL.md)에서도 실제로 승인된 버전만 따른다.
- [기술 자료](library/README.md)는 대상 프로젝트에서 확인한 스택과 요청에 맞을 때만 참조한다. 보존본의 설치·도구 예시나 권한 표기가 실행을 허가하지 않는다. 보관본을 통째로 활성화하지 않는다.
- Pi에서는 명시적으로 불러온 [확장](pi/brightnote.ts)만 [단축 명령](pi/aliases.json)을 등록한다. 기존 명령과 충돌하면 건너뛰고 알린다. 다른 프로젝트의 지침이나 홈 설정에 자동으로 추가하지 않는다.
- 이 저장소의 주문 목록 예제를 다룰 때만 [예제 프로젝트](examples/orders/project/AGENTS.md)를 작업 대상으로 삼는다. 다른 제품의 검증을 예제로 대신하지 않는다. 새 세션 재현에서는 예제 해설과 기대 답을 먼저 읽지 않는다.
