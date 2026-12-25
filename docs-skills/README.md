# 문서 관리 Skill

코드 변경을 문서에 반영할 때는 `docs-upkeep`을, 문서 여러 개를 옮기거나 합칠 계획을 세울 때는 `docs-reorg`를 쓴다. **두 Skill은 기본 역할과 별도로 제공한다.** `./brightnote bundle`이나 Pi 확장만으로는 불러올 수 없다.

| Skill | 하는 일 | 시작 |
|---|---|---|
| [docs-upkeep](docs-upkeep/SKILL.md) | 새 문서의 위치를 정하고, 코드와 맞지 않는 설명을 찾는다. 기존 규칙에 따라 색인·링크·결정 기록(ADR)·용어집을 갱신한다. | 자연어 요청으로 선택 가능 |
| [docs-reorg](docs-reorg/SKILL.md) | 문서와 참조를 조사하고 파일별 계획을 제안한다. 승인된 범위만 적용한 뒤 링크를 다시 검사한다. | 사용자 명시 호출 전용 |

## 호스트에서 시작하기

호스트에 필요한 Skill 폴더를 **통째로** 제공한다. `SKILL.md`만 복사하면 참조 문서와 검사기가 빠진다. `docs-reorg`만 옮길 때는 [검사기도 일반 파일로 복사한다](#docs-reorg만-복사하기). Pi에서 두 Skill을 이번 실행에만 추가하려면 작업할 프로젝트에서 다음과 같이 시작한다.

```sh
pi --skill /path/to/brightnote/docs-skills
```

호스트가 원래 이름으로 두 Skill을 불러온 뒤에는 다음과 같이 대화창에서 직접 고를 수 있다. `brightnote-` 접두어를 붙이지 않는다.

| 호스트 | 문서 갱신 | 문서 재편 |
|---|---|---|
| Codex | `$docs-upkeep` | `$docs-reorg` |
| Claude Code | `/docs-upkeep` | `/docs-reorg` |
| Pi | `/skill:docs-upkeep` | `/skill:docs-reorg` |

예를 들어 Pi에서 `/skill:docs-reorg 배포 문서를 조사하고 정리안만 보여 줘`라고 요청하면 파일을 옮기지 않는다. **호출은 재편 승인이 아니다.**

## docs-reorg만 복사하기

검사기 원본은 [docs-upkeep/scripts/check_docs.py](docs-upkeep/scripts/check_docs.py) 하나다. `docs-reorg/scripts/check_docs.py`는 같은 저장소 안에서 원본을 가리키는 상대 링크다. 링크만 옮기면 단독으로 실행할 수 없다.

Brightnote 루트에서 `/path/to/skills`를 기존 부모 폴더로 바꾸고 **새 경로**에 복사한다. `cp -RL`은 링크가 가리키는 실제 파일을 복사한다. [Git의 `core.symlinks`](https://git-scm.com/docs/git-config)가 `false`여서 경로 한 줄만 체크아웃된 경우에는 원본을 직접 복사한다. 이 환경에서는 저장소에서 검사할 때도 `docs-upkeep` 쪽을 쓴다.

```sh
(
    set -e
    dest=/path/to/skills/docs-reorg
    test ! -e "$dest"
    test ! -L "$dest"
    cp -RL docs-skills/docs-reorg "$dest"
    if test ! -L docs-skills/docs-reorg/scripts/check_docs.py; then
        cp docs-skills/docs-upkeep/scripts/check_docs.py "$dest/scripts/check_docs.py"
    fi
    test ! -L "$dest/scripts/check_docs.py"
    cmp docs-skills/docs-upkeep/scripts/check_docs.py "$dest/scripts/check_docs.py"
)
```

종료 코드가 0이면 복사한 검사기가 일반 파일이고 원본과 내용이 같다. 기존 경로가 있거나 복사에 실패하면 새 대상 경로를 확인한다.

## 어떤 변경을 허용할까

- 한 문서의 내용과 순서는 [tech-docs](../skills/tech-docs/SKILL.md), 문장 표현은 [natural-writing](../skills/natural-writing/SKILL.md)이 맡는다. Pi의 `/write`도 이 두 역할 중에서 고른다.
- 프로젝트가 정한 배치를 먼저 따른다. [기본 배치](docs-upkeep/references/layout.md)를 채택하지 않았다면 새 문서도 이웃 문서의 형식을 따른다. 없는 색인이나 frontmatter를 임의로 추가하지 않는다.
- 질문·감사·초안 요청은 파일을 바꾸지 않는다. 결정과 용어는 사용자가 확정하고 기록 위치가 허용됐을 때만 쓴다.
- 두 Skill 모두 대상 프로젝트의 `AGENTS.md`, `CLAUDE.md`, 생성물, 도구 소유 폴더, 보존 원본, 발행된 변경 기록을 고치지 않는다. 그 파일들이 옛 경로를 가리키면 이동을 보류하고, 사용자가 그 줄을 보고 예외로 승인할 때만 옮긴다.
- `docs-reorg`는 [파일별 계획](docs-reorg/references/plan-format.md)에서 서로 의존하는 작업을 한 묶음으로 다룬다. 예를 들어 원문에서 절차를 떼어 내는 행과 새 문서를 만드는 행 중 하나만 승인되면 둘 다 보류한다. 새 에이전트를 통한 독자 시험도 별도 허락이 필요하다.

## 문서 검사하기

Brightnote 저장소 루트에서 실행한다. `/path/to/my-project`는 검사할 프로젝트 경로로 바꾼다. 호스트에 Skill을 등록하지 않아도 Python 표준 라이브러리만으로 실행할 수 있다.

```sh
python3 -I docs-skills/docs-upkeep/scripts/check_docs.py /path/to/my-project
```

- 기본으로 `docs/`의 Markdown과 루트 `README.md` 등에서 내부 링크의 대상 파일과 제목이 있는지 확인한다. 파일을 수정하거나 저장소 밖의 문서를 열지 않는다.
- HTML 주석 속 제목·ID는 링크의 목적지나 배치 채택 근거로 세지 않는다. 참조 이름을 여러 번 정의하면 첫 정의만 독자가 따라갈 수 있다. 주석 속 링크와 뒤의 정의도 대상이 있는지는 검사한다.
- 색인에 `How this folder is organized` 또는 `How this folder is organised`라는 제목의 절이 있거나 `--layout`을 지정하면 색인에서 문서까지의 경로, frontmatter, 이름, ADR 대체 관계도 검사한다. `--team`은 배치 검사에서만 `owner`와 `updated`를 필수로 추가한다.
- 색인이 `docs/index.md`라면 `--index index.md`를 쓴다. 도구가 관리하는 `docs/superpowers/`를 제외하려면 `--skip superpowers`를 붙인다.
- 오류가 있으면 종료 코드 `1`, 경고만 있으면 `0`이다. `docs/`가 없어 검사를 건너뛴 경우도 `0`이므로 요약과 경고를 함께 확인한다.

두 폴더에 있는 `references/layout.md`, `references/templates.md`, `LICENSE`는 [자동화 테스트](../tests/test_docs_skills.py)에서 서로 대조한다. 검사기는 단독 복사본에서 정상 링크와 깨진 링크를 확인하고 원본의 출력과 종료 코드를 비교한다.

[Brightnote에서 확인한 범위](../evals/docs-skills.md#brightnote에서-확인한-범위) · [이전 Veyrix 시범과 한계](../evals/docs-skills.md) · [출처와 라이선스](../SOURCES.md)
