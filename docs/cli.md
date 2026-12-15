# CLI 설계: 왜 이 프로젝트에 이 Skill인가

첫 사용자는 Skill 이름을 모른다. 그래서 첫 명령을 `install`이 아니라 **근거가 있는 로컬 추천**으로 정했다. 업무를 분류하고 수행하는 일은 호스트와 Skill에 남긴다. CLI가 문장을 추측해 새 절차를 만들거나 모델을 호출하지 않는다.

## 비교한 CLI

2026-12-15에 공식 저장소의 최신 릴리스와 당시 소스를 확인했다. GitHub API에서 확인한 스타 수는 GitHub CLI 약 4.8만, uv 9.3만, Skills 4.4만, shadcn/ui 13.1만이었다. 저장소 관심도를 참고한 것이지 CLI 사용자 수나 품질 순위가 아니다. 아래 링크는 조사한 소스 리비전이다. 명령의 사용 방식만 참고했고 코드와 화면을 복제하지 않았다.

| 도구 · 조사 당시 릴리스 | 확인한 방식 | 채택 / 제외 |
|---|---|---|
| [GitHub CLI v2.107.0](https://github.com/cli/cli/blob/850c8d1c6f400eb0a37e24e90ab64100b6cb12e7/pkg/cmd/repo/list/list.go) · MIT | 로컬 2.103.3의 `gh repo list --help`, `gh help exit-codes`, `gh repo lisst` 실행. JSON, 오류 코드, 오타 교정을 확인했다. | 사람용 텍스트와 JSON을 분리한다. 필드 질의 언어나 인증은 넣지 않는다. |
| [uv 0.13.15](https://github.com/astral-sh/uv/blob/5ef0202362f26c878617d840e3d30a571b34cab0/docs/concepts/projects/sync.md) · MIT 또는 Apache-2.0 | 로컬 0.12.21의 `uv --help`, `uv sync --help`, `uv instal` 실행. 미리보기·검사·유사 명령 안내를 확인했다. | 변경 없는 검사를 독립 명령으로 둔다. 자동 업데이트와 설치는 하지 않는다. |
| [Vercel Labs Skills v1.11.0](https://github.com/vercel-labs/skills/blob/5a6667828c196eb777dd1dc55189464b6f08a333/src/cli.ts) · MIT | `find`, `list`, `--json`과 사용 예시를 소스에서 확인했다. | 이름 일부로 찾되 원격 검색, 사용량 전송, 전체 선택을 하지 않는다. |
| [shadcn 4.24.1](https://github.com/shadcn-ui/ui/blob/c666d3cf934de461faf5ebfb24717cf06ab3bbd5/packages/shadcn/src/commands/add.ts#L74-L76) · MIT | `--dry-run`, `--view`, `--diff`와 미리보기의 관계를 소스에서 확인했다. | 기본값부터 미리보기로 뒤집었다. 기존 폴더를 갱신하지 않으므로 덮어쓰기·병합·백업이 필요 없다. |

GitHub CLI와 uv는 네트워크 없는 임시 홈에서 실행했다. 나머지 두 CLI는 설치하거나 실행하지 않았다. 로컬 실행 버전과 최신 릴리스는 같지 않다.

## 구현 순서 및 완료 기준

1. **조회** — `skills/`의 기본 역할과 `library/catalog.json`의 보존본을 분리한다. `find`로 이름·분야를 찾고 `show`로 본문과 출처를 읽는다. `show /plan`은 문서 조회다. 같은 [연결표](../pi/aliases.json)로 실제 명령을 등록하는 것은 [Pi 확장](../pi/brightnote.ts)이다.
2. **추천** — `suggest [DIR]`은 루트의 알려진 파일과 `package.json`의 선언된 의존성만 본다. 추천마다 확인한 파일이나 패키지명을 보인다. 예를 들어 React가 보인다고 Vite까지 추천하거나 모든 JVM 프로젝트에 Spring을 붙이지 않는다. 모르면 빈 목록이다. 하위 프로젝트는 해당 경로를 직접 지정한다.
3. **검사** — `check`는 기본 역할의 공통 규칙 연결과 기술 자료의 개수·경로·해시·라이선스 파일을 검사한다. 원본 자료의 실행 권한, 품질, 호스트 호출 여부를 검사하지 않는다.
4. **전달** — `bundle [기술 ID ...]`은 기본 11개와 공통 파일을 함께 묶는다. 추천은 동의가 아니므로 **직접 고른** 기술 ID만 추가한다. `--out`이 없으면 쓰지 않는다. 있으면 검사를 마친 뒤 이미 존재하는 부모 아래 새 폴더 하나에만 쓴다. 호스트 설정이나 상위 프로젝트 지침은 만들지 않는다.
5. **검증** — 격리한 사본에서 명령별 성공과 실패, 비대화형 JSON, 손상·링크·중복 이름, 기존 파일 보존과 실제 내보낸 파일을 대조한다. 일반 사용 경로에서 네트워크·외부 패키지·Veyrix가 필요 없어야 한다.

## 출력 계약

Python 3.11 이상과 표준 라이브러리만 사용한다. 저장소 루트에서 `./brightnote --help`로 시작한다. Windows에서는 `py -3 brightnote --help`로 같은 파일을 지정할 수 있다. Windows 실행 여부는 별도 검증 사항이다.

- `--json`은 명령 앞이나 뒤에 둘 수 있다. 성공은 표준 출력, 오류는 표준 오류로 보낸다. 설명을 위한 `--help`는 항상 일반 텍스트다.
- 종료값 `0`: 성공(추천·검색 결과 없음 포함). `1`: 자료 오류, 경로 오류 또는 쓰기 거부. `2`: 잘못된 명령이나 인자, 알 수 없는 ID.
- `--out`은 새 Skill 루트다. 전송 중 파일 시스템 오류가 나면 일부 파일이 남을 수 있다. 기존 내용을 지우거나 덮지 않으므로 확인 후 다른 새 경로로 재시도한다. 내보낸 자료도 자동 활성화되지 않는다.

## 실제 사용

CLI가 다루는 범위는 기본 역할 11개와 기술 자료 66개다. [문서 관리 Skill 2개](../docs-skills/README.md)는 `find`·`show`·`check`·`bundle` 대상이 아니다. 프로젝트의 문서 링크를 검사할 때는 `./brightnote check` 대신 [문서 검사기](../docs-skills/README.md#문서-검사하기)를 쓴다.

```sh
./brightnote suggest ./examples/orders/project --json
# {"suggestions":[]}
./brightnote find jvm
./brightnote show mybatis
./brightnote show /write         # 문서 구성과 표현 편집 두 역할
./brightnote check --json
# {"roles":11,"technical":66,"files":873}
./brightnote bundle mybatis vite
./brightnote bundle mybatis vite --out ./my-skills
```

- 다른 디렉터리에서도 저장소의 `brightnote`를 경로로 실행할 수 있다. 자료는 실행 파일 옆에서 찾고, 기본 추천 대상과 출력 경로는 호출한 디렉터리 기준이다. `find`는 대소문자를 무시한 부분 일치다. `show`와 `bundle`은 정확한 ID가 필요하다.
- 추천은 루트의 `Cargo.toml`, `pyproject.toml`, `pom.xml`, `pnpm-lock.yaml`, `turbo.json`, `Package.swift`와 `package.json`의 직접 선언만 본다. 스크립트와 하위 폴더를 실행·탐색하지 않는다. 패키지 버전 호환성이나 설치 여부를 보증하지 않는다.
- `check`는 [보관본의 파일 지문](../library/README.md)과 기본 역할의 이름·설명 위치·공통 문서 연결을 확인한다. 모든 YAML 문법이나 원본의 외부 참조를 검증하지 않는다. `bundle`과 `show`는 읽을 자료의 검사를 먼저 수행한다.
- 내보내기는 `..`, 상위 폴더 링크, 원본 `skills/` 및 `library/` 내부를 거부한다. 없는 상위 폴더는 만들지 않는다. `conditional`에 나온 자료는 `show`로 사용 조건을 먼저 확인한다. 묶음은 설정이나 실행 파일을 설치하지 않지만 원본 안의 스크립트·참조·라이선스를 포함한다.
- [호스트 실험](../evals/results.md)에서는 별도로 준비한 임시 홈과 [시작 지침](../AGENTS.md)의 첫 두 항목을 썼다. Pi 1.10.0에는 `--no-skills --skill /skills`로 내보낸 폴더만 명시했다. `/skills`는 실험 환경의 경로다. 이 CLI만으로 호스트가 본문을 읽거나 슬래시 명령을 제공하는 것은 아니다.

## 기존 이름과 구분해 내보내기

`./brightnote bundle --namespaced`는 [개인 배치](instructions.md)용 기본 역할만 미리 보여 준다. `./brightnote bundle --namespaced --out ./personal-skills`는 비어 있는 기존 폴더가 아니라 **새 경로**를 요구한다. 기술 ID와 같이 주면 사용 오류(2)로 중단한다. 홈이나 프로젝트 설정은 읽거나 쓰지 않는다.

예를 들어 `lean-code`는 `brightnote-lean-code/SKILL.md`의 `name: brightnote-lean-code`가 된다. 헤더의 역할 참조와 역할 사이의 상대 링크도 바꾼다. 공통 문서 이름은 `project-decisions.md` 그대로이며 그 안의 회귀 검사 링크도 같은 묶음을 가리킨다. 본문의 일반 명령 예시는 그대로 둔다. JSON의 `skills`는 내보내는 이름이다. 원본 조회는 계속 `show lean-code`로 한다.

이는 호스트의 기존 이름을 가릴 가능성을 줄일 뿐, 충돌 검사나 활성화가 아니다. 같은 접두어를 쓰는 항목까지 있으면 연결하지 않는다. 옵션을 빼면 종전처럼 원본 바이트를 내보낸다.

## 검증

`python3 -B -m unittest discover -s tests -v`로 실행한다. 네트워크 없는 Linux 격리 환경에서 [명령 테스트](../tests/test_cli.py) 17개, [Pi 연결 테스트](../tests/test_pi.py) 8개, [문서 관리 테스트](../tests/test_docs_skills.py) 43개가 통과했다. [이름 충돌 대조](../evals/instructions.md#이름-충돌과-실제-사용-경로)는 별도다.

- `--json -- -test`가 내부 예외를 노출했고, 출력 파이프를 먼저 닫으면 오류가 섞였으며, `limitations: null`도 통과했다. 해당 검사들이 실패하는 것을 확인한 다음 고쳤다. 원본에 문자열과 구조화된 제약이 혼재하는 경우는 유지했다.
- 임시 사본에서 Vitest 추천을 빼거나, 기술 파일을 내보내지 않거나, SHA-256 비교를 생략하거나, `/handoff`를 인수 절차로 연결하면 각각 대응 검사가 실패했다. 특히 본문은 훼손하되 이름과 설명은 그대로 둬야 해시 비교 자체를 검증할 수 있었다.
- 네트워크 없는 임시 환경에서 66개 기술 ID를 명시해 기본 역할과 함께 내보냈다. 전체 873개 파일의 상대 경로·바이트와 `show`의 77개 본문이 원본과 일치했다. 기존 파일 보존, 조건부 자료, 입력이 없는 프로젝트, 이름 충돌, 누락과 경로 이탈, 링크, JSON 채널과 종료값도 검사했다. Windows 및 Python 3.11 실행은 `NOT_RUN`이다.
