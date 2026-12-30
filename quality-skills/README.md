# 필요한 작업에서만 읽는 품질 점검

기본 역할 17개로 시작한다. 표에서 아직 판단이 필요한 한 가지를 골라 `./brightnote show ID`로 읽는다. 원본에서 찾을 때는 `./brightnote find --optional` 또는 `./brightnote find --optional 시안`을 쓴다. 기본 묶음과 Pi 단축 명령은 그대로다. 이 폴더는 호스트에 자동 등록되지 않는다.

| 남은 질문 | 역할 | 산출물 |
|---|---|---|
| 무엇을 이어가고 무엇을 보류했나? | [project-state](project-state/SKILL.md) | 범위·승인·근거와 다음 확인 |
| 제품 전체를 계속 쓰는 데 막히는 곳이 있나? | [product-review](product-review/SKILL.md) | 과업 간 누락과 종료를 막는 위험 |
| 처음 찾기 쉽고 여러 번 써도 편한가? | [usability-review](usability-review/SKILL.md) | 첫 선택과 반복 조작·복구 비용의 차이 |
| 화면별 승인본과 구현이 일치하나? | [visual-review](visual-review/SKILL.md) | 정지·전환 장면의 차이와 예외 |
| 앱으로 돌아온 뒤에도 같은 일을 할 수 있나? | [mobile-qa](mobile-qa/SKILL.md) | 기기·빌드·입력 수단별 결과 |
| 겹친 창에서 다른 버튼까지 눌리나? | [desktop-qa](desktop-qa/SKILL.md) | 배율·포커스·입력 전달 결과 |
| 지난 수정이 실제로 효과가 있었나? | [project-health](project-health/SKILL.md) | 재발과 실사용 확인 대기, 다음 개선 하나 |
| 제공하는 기능을 화면에서 모두 쓸 수 있나? | [multi-repo](multi-repo/SKILL.md) | 기능별 계약·소비자·검사와 부분 전환 조건 |
| 검사 결과를 다른 작업이 지울 수 있나? | [execution-coordination](execution-coordination/SKILL.md) | 소유자·격리 경로·통합 순서 |
| 같은 버전의 자료가 다시 바뀌었나? | [data-freshness](data-freshness/SKILL.md) | 자료별 시점·차이·복구 근거 |

예를 들어 “복귀한 뒤 다른 항목이 저장돼”에는 기본 [원인 추적](../skills/debugging/SKILL.md)에서 실제 대상이 언제 달라졌는지 본다. 기기 복귀가 원인이면 `mobile-qa`를, 자동 갱신으로 목록 순서만 달라졌다면 [사용자 QA](../skills/user-qa/SKILL.md)의 갱신 사례를 쓴다. 관련 역할을 모두 따라 읽을 필요는 없다.

## 기록이 있을 때만 대조하기

허용된 비식별 JSON이 있으면 [입력 형식과 예시](evidence.md)에 따라 `python3 -IB quality-skills/evidence.py` 뒤에 `features`(기능), `runs`(검사), `history`(재발), `release`(적용 순서) 중 하나와 파일 경로를 준다. 각 결과는 입력한 기록의 일관성만 보여 준다. 이 도구를 쓰려고 새 기록을 요구하거나 만들 필요는 없다.

## 사용 범위

- 검토·계획은 변경 허가가 아니다. 적용 지침과 승인한 실행·데이터 범위를 지킨다. 역할을 읽었다고 이전 승인·권한·결정이 새로 생기지 않는다. 이 폴더에는 상태 저장소나 상시 수집기가 없다.
- 기본 역할을 쓸 때는 같은 묶음의 [공통 규칙](../skills/project-decisions.md)을 한 번 적용한다. 독립적으로 참고할 때는 해당 폴더의 `SKILL.md` 하나로 읽을 수 있다. 본문에서 다른 자료를 예로 들면 필요한 경우에만 신뢰하는 원본에서 찾는다.
- Pi에 특정 역할 하나만 명시하려면 예를 들어 `pi --no-skills --skill /path/to/brightnote/quality-skills/visual-review`로 시작해 `/skill:visual-review`를 호출한다. 같은 이름이 이미 있다면 실제 경로를 확인한다.
- `./brightnote check --optional`로 원본을 확인한다. [오프라인 검사](../evals/results.md#다섯-실사용-검토를-반영한-오프라인-대조)는 등록·출력과 평가 도구를 확인한다. 이 역할들이 모델의 판단력을 얼마나 바꾸는지는 별도 비교가 필요하다.
