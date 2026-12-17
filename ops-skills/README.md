# 운영 Skill 선택하기

**지금의 구성으로 요구를 지킬 수 있는지**와 **이번 변경이 어디까지 반영됐는지**는 다른 질문이다. 두 역할 모두 선택형 실험용이다. 기본 역할만 사용할 때보다 판단이 나아지는지는 아직 검증하지 않았다.

| 질문 | 필요한 역할 | 대조할 내용 |
| --- | --- | --- |
| 프로세스가 둘이어도 같은 호스트에 있으면 호스트 장애에 대비된 걸까? | [operations-review](operations-review/SKILL.md) | 운영 요구, 실효 설정, 함께 멈추는 범위와 대체 경로 |
| 주문 서버 두 대에 이번 빌드가 모두 들어갔어? | [release-verification](release-verification/SKILL.md) | 목표 버전과 각 대상의 실제 실행 버전, 요청한 동작과 복구 결과 |

설정도 마찬가지다. “어제 바꾼 값이 적용됐어?”는 `release-verification`, “재배포해도 그 값이 유지돼?”는 `operations-review`다. 이번 복구의 성공 여부와 다음 장애에 대한 복구 준비도 같은 기준으로 나눈다.

배포 직후라도 실패 **원인**만 묻는다면 [debugging](../skills/debugging/SKILL.md), 병목은 [performance](../skills/performance/SKILL.md), 전환 순서는 [change-plan](../skills/change-plan/SKILL.md)이다. 운영이라는 말만 보고 두 역할을 모두 불러오지 않는다.

## 읽기 전용 범위

기록만 검토해 달라는 요청에는 추가 자료를 조회하지 않는다. 검토 요청 자체는 운영 접속·계정 사용 허가가 아니다. 두 역할 모두 배포, 설정 수정, 재시작, 장애 유도, 복구 시험을 실행하지 않는다.

## 호스트에서 시작하기

기본 역할 16개, CLI 묶음과 Pi 확장에는 두 역할이 포함되지 않는다. 필요한 폴더만 호스트에 제공하고 **실제로 불러온 경로가 맞는지** 확인한다. 동명 Skill이 있거나 출처가 불분명하면 연결과 호출을 보류한다. Pi의 `--skill`로 경로를 지정해도 기존 동명 Skill보다 우선한다는 보장은 없다.

| 폴더 | Codex | Claude Code | Pi |
| --- | --- | --- | --- |
| `operations-review/` | `$operations-review` | `/operations-review` | `/skill:operations-review` |
| `release-verification/` | `$release-verification` | `/release-verification` | `/skill:release-verification` |

Pi에서 첫 줄은 이번 세션에만 한 역할을 추가한다. 둘째 줄은 **기존 자동 탐색 Skill도 제외**하고 한 역할만 확인할 때 쓴다. 둘 중 하나를 고르고 실제 폴더 경로로 바꾼다.

```sh
pi --skill /path/to/brightnote/ops-skills/operations-review
pi --no-skills --skill /path/to/brightnote/ops-skills/operations-review
```

[운영 구성 평가](../evals/README.md#운영-구성-검토) · [배포 결과 평가](../evals/README.md#배포-결과-판정) · [운영 구성 참고 자료](../SOURCES.md#운영-구성-검토) · [배포 결과 참고 자료](../SOURCES.md#배포-결과-판정)
