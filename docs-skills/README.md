# 문서 관리 Skill (검토 중)

프로젝트 문서를 정해진 자리에 두고, 코드와 맞게 유지하는 Skill 2개다. 2026-12-14–15에 veyrix용으로 만들었고 Brightnote로 옮겼다. **기본 역할 11개, CLI(`./brightnote check`, `bundle`, `show`), Pi 확장에는 아직 넣지 않았다.** 넣을지는 이 폴더를 검토한 뒤 정한다.

| Skill | 하는 일 | 시작 |
|---|---|---|
| [docs-upkeep](docs-upkeep/SKILL.md) | 새 문서의 위치, ADR·용어집, `docs/README.md` 색인·링크·frontmatter를 같은 변경에서 맞춘다. 코드 변경으로 틀린 문서를 찾는다. | 요청에 맞으면 모델이 고른다 |
| [docs-reorg](docs-reorg/SKILL.md) | 문서 전체를 조사 → 파일별 배치 계획 → 승인된 행만 적용 → 새 에이전트 읽기 시험 순서로 재편한다. | 사용자가 이름을 불러야만 시작한다 |

- 한 문서의 내용과 순서는 [tech-docs](../skills/tech-docs/SKILL.md), 문장 표현은 [natural-writing](../skills/natural-writing/SKILL.md)이 맡는다.
- 프로젝트가 정한 배치를 먼저 따른다. [기본 배치](docs-upkeep/references/layout.md)는 프로젝트가 채택했을 때(색인에 "How this folder is organized" 절이 있을 때)만 적용한다. 채택하지 않은 프로젝트에서는 새 문서도 이웃 문서의 형식을 따른다.
- 질문·감사·초안 요청은 파일을 바꾸지 않는다. 결정과 용어는 사용자가 확정하고 기록 위치가 허용됐을 때만 쓴다.
- 두 Skill 모두 대상 프로젝트의 `AGENTS.md`, `CLAUDE.md`, 생성물, 도구 소유 폴더, 보존 원본, 발행된 변경 기록을 고치지 않는다. 그 파일들이 옛 경로를 가리키면 이동을 보류하고, 사용자가 그 줄을 보고 예외로 승인할 때만 옮긴다.
- `docs-reorg`는 서로 기대는 행을 한 묶음으로 계획하고, 묶음 전체가 승인됐을 때만 적용한다.
- `scripts/check_docs.py`는 표준 라이브러리만 쓰고 파일을 쓰지 않으며, 검사 대상 저장소 밖은 읽지 않는다. `python3 -I docs-skills/docs-upkeep/scripts/check_docs.py <프로젝트>`는 링크를 늘 검사하고, 배치 규칙은 채택한 프로젝트나 `--layout`에서만 검사한다.
- `references/layout.md`, `references/templates.md`, `scripts/check_docs.py`, `LICENSE`는 두 Skill에서 같아야 한다. [테스트](../tests/test_docs_skills.py)가 확인한다.

시범 결과와 한계는 [시범 기록](../evals/docs-skills.md)에 있다. Skill을 준 쪽이 7사례 중 5승 1패 1무였고, 규칙 위반은 Skill을 주지 않은 쪽에서만 나왔다. 블라인드가 완전하지 않았고, `docs-reorg`의 이름 호출은 실제 호스트에서 확인하지 못했다.
