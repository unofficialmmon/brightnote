# 제공한 기록으로 누락과 충돌 찾기

[evidence.py](evidence.py)는 Python 3.11 이상에서 아래 네 가지 **독립된** JSON 입력을 읽는다. 시험용 최소 예시이며 각 입력은 별도 파일이다. 프로젝트가 허용한 비식별 자료만 사용한다. 입력 안의 경로를 열거나 저장소·실행 환경을 조회하지 않는다. 기록을 자동으로 남기지 않는다. 스크립트가 없는 단독 배치에서도 역할 본문의 표로 대조할 수 있다.

```sh
python3 -IB quality-skills/evidence.py features features.json
python3 -IB quality-skills/evidence.py runs runs.json
python3 -IB quality-skills/evidence.py history history.json
python3 -IB quality-skills/evidence.py release release.json
```

표준 출력은 JSON이다. 종료값 `0`은 제출된 항목 안에서 대조 조건을 충족했다는 뜻이다. `1`이면 누락·미확인·실패 등 결과를 살피고 `2`이면 입력 형식과 경로부터 고친다. 중복 키나 파일 링크를 허용하지 않는다. [정상·반례 검사](../tests/test_quality_evidence.py)는 합성 입력만 쓴다.

## features

같은 권한·과업·계약 버전을 하나의 키로 맞추고 서로 독립적으로 수집한 두 계층 이상의 목록을 준다. 시안에서만 찾은 기능과 제공자 쪽에만 있는 기능을 모두 본다. 검토한 목록에서 빠진 항목은 `missing`이다. 계층 전체가 `null`이면 `unknown`이다. 확인한 항목에는 근거 식별자, 예외에는 `excluded`와 승인 이유, 일부 지원·불확실에는 `partial`·`unknown`과 이유를 둔다. 차이는 원본 대조를 시작할 위치다.

```json
{
  "design": {"edit": "v4", "preview": "v2"},
  "web": {"edit": "route1", "preview": {"partial": "목록에서만 가능"}},
  "gateway": {"edit": "dto3"},
  "core": {"edit": "api4", "export": "api6"},
  "db": null,
  "tests": {}
}
```

## runs

한 버전의 실행만 모은다. 같은 이름의 다른 모듈·매개변수는 안정된 ID로 구분한다. 재시도는 새 실행 ID로 둔다. `executions`는 통과와 실패를 합치며 건너뜀은 별도다. `unique`는 실행한 고유 ID 수다. 같은 ID가 한 번이라도 실패하면 나중에 통과해도 `conflicting`에 남는다. 중단된 구성은 `incomplete`로 남긴다. 선택 필드 `added`와 `pre_failed`는 해당 구성에 포함된 신규·변경 전 실패 ID 목록이다. 각 목록의 중복을 제거하며, 비어 있으면 보고된 ID가 없다는 뜻이다. 실패 원인은 원기록에서 확인한다. `duration_ms`는 실행별 소요 시간이며 미제공 시 `null`이다. 병렬 실행 시간을 더해 실제 경과 시간으로 쓰지 않는다. 미시작 구성은 입력에 포함하지 않으면 발견할 수 없다.

```json
[
  {"id":"base","revision":"r1","environment":"mock","complete":true,"passed":["ui/save"]},
  {"id":"native","revision":"r1","environment":"device","complete":false,"passed":[],"failed":["ui/save"],"skipped":["ui/back"]}
]
```

## history

같은 결함의 이전·현재 두 구간을 시간순으로 준다. `condition`은 환경·관찰 창·실패 정의가 같은 경우에만 같은 값으로 둔다. 이전에 실환경 종료까지 확인했을 때만 `closed`를 표시한다. 새 버전이 실제로 적용된 대상인지 먼저 확인한다. 조건 불일치나 시도 0건은 판단을 보류한다. `reopened`는 재발 확인 후보, `not_seen`은 해당 구간에서 관찰되지 않았다는 뜻이다. 원인과 개선 효과는 별도 판정한다.

```json
[
  {"version":"v1","condition":"narrow-week","attempts":80,"failures":0,"closed":true},
  {"version":"v2","condition":"narrow-week","attempts":10,"failures":2}
]
```

## release

실제 적용하려는 순서로 단위를 적는다. `requires`에 먼저 완료돼야 하는 단위를 넣는다. `revision`은 소스, `artifact`는 예상 산출물, `running`은 실제 확인한 동일 형식의 식별자다. DB 이관은 스키마 버전처럼 재확인 가능한 값으로 비교한다. `compatibility`는 신구 공존 검사 근거, `rollback`은 복구 계획 위치다. 빠진 근거는 생략하거나 `null`로 둔다. 잘못된 순서·누락·실행본 불일치가 없더라도 실제 배포와 복구 성공은 별도로 확인한다.

```json
[
  {"id":"api","requires":[],"revision":"s1","artifact":"a1","running":"a1","compatibility":"check1","rollback":"plan1"},
  {"id":"web","requires":["api"],"revision":"s2","artifact":"w2","running":"w1","compatibility":null,"rollback":"plan2"}
]
```
