"""사용자가 준비한 익명 JSON에서 누락과 불일치를 찾는다. 파일과 서비스는 변경하지 않는다."""

import argparse
import json
from pathlib import Path
import sys


def require(value, message):
    if not value:
        raise ValueError(message)


def label(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def unique_keys(pairs):
    values = {}
    for key, value in pairs:
        require(label(key) and key not in values, '키가 중복되거나 비어 있습니다.')
        values[key] = value
    return values


def labels(items):
    require(isinstance(items, list) and all(map(label, items)) and len(set(items)) == len(items),
            '중복 없는 문자열 목록이 필요합니다.')
    return set(items)


def cell(inventory, name):
    if inventory is None:
        return 'unknown'
    if name not in inventory:
        return 'missing'
    item = inventory[name]
    if label(item):
        return 'present'
    require(isinstance(item, dict) and len(item) == 1, '기능별 근거나 상태 하나가 필요합니다.')
    status, reason = next(iter(item.items()))
    require(status in ('partial', 'excluded', 'unknown') and label(reason), '상태와 근거를 확인하세요.')
    return status


def features(layers):
    """계층별 합집합을 대조한다. 읽지 않은 목록과 확인한 빈 목록을 구분한다."""
    require(isinstance(layers, dict) and len(layers) >= 2, '두 계층 이상을 지정하세요.')
    names = set()
    for inventory in layers.values():
        require(inventory is None or isinstance(inventory, dict), '계층마다 객체 또는 null이 필요합니다.')
        names.update(inventory or {})
    require(names, '대조할 기능이 없습니다.')
    matrix = {}
    gaps = []
    for name in sorted(names):
        row = {key: cell(inventory, name) for key, inventory in layers.items()}
        require(set(row.values()) != {'excluded'}, '모든 계층에서 제외한 기능입니다.')
        matrix[name] = row
        if set(row.values()) - {'present', 'excluded'}:
            gaps.append(name)
    return {'matrix': matrix, 'gaps': gaps}, not gaps


def records(rows, required, optional=()):
    require(isinstance(rows, list) and rows, '하나 이상의 기록이 필요합니다.')
    names = set()
    for row in rows:
        require(isinstance(row, dict) and required <= row.keys() <= required.union(optional),
                '필수 필드와 알 수 없는 필드를 확인하세요.')
        if 'id' in required:
            require(label(row['id']) and row['id'] not in names, '고유한 id가 필요합니다.')
            names.add(row['id'])
        yield row


def runs(rows):
    """실행 구성별 결과를 보존하고 같은 검사 ID의 반복을 따로 센다."""
    passed, failed, added, pre_failed = set(), set(), set(), set()
    executions = skipped = 0
    incomplete, durations = [], {}
    required = {'id', 'revision', 'environment', 'complete', 'passed'}
    for row in records(rows, required, {'failed', 'skipped', 'added', 'pre_failed', 'duration_ms'}):
        require(label(row['revision']) and row['revision'] == rows[0]['revision'] and label(row['environment']),
                '버전별로 나누고 실행 환경을 지정하세요.')
        require(type(row['complete']) is bool, 'complete에는 true 또는 false를 지정하세요.')
        good, bad, skip = (labels(row.get(key, [])) for key in ('passed', 'failed', 'skipped'))
        require(not (good & bad or good & skip or bad & skip), '한 실행에서 같은 검사가 여러 상태입니다.')
        new, before = labels(row.get('added', [])), labels(row.get('pre_failed', []))
        require(new | before <= good | bad | skip, '신규·사전 실패 ID는 해당 구성의 검사와 연결하세요.')
        duration = row.get('duration_ms')
        require(duration is None or (type(duration) is int and duration >= 0), '소요 시간을 확인하세요.')
        durations[row['id']] = duration
        added.update(new)
        pre_failed.update(before)
        passed.update(good)
        failed.update(bad)
        executions += len(good) + len(bad)
        skipped += len(skip)
        if not row['complete'] or not (good or bad):
            incomplete.append(row['id'])
    unique = len(passed | failed)
    result = dict(revision=rows[0]['revision'], environments={row['id']: row['environment'] for row in rows},
                  executions=executions, unique=unique, repeated=executions - unique, skipped=skipped,
                  incomplete=incomplete, failed=sorted(failed), conflicting=sorted(passed & failed),
                  added=sorted(added), pre_failed=sorted(pre_failed), duration_ms=durations)
    return result, not (failed or skipped or incomplete)


def history(pair):
    """같은 과업의 두 관찰 구간을 비교한다. 관찰 부재를 실패 0건으로 바꾸지 않는다."""
    rates = []
    for row in records(pair, {'version', 'condition', 'attempts', 'failures'}, {'closed'}):
        total, failures = row['attempts'], row['failures']
        require(label(row['version']) and label(row['condition']), '버전과 관찰 조건을 확인하세요.')
        require(type(total) is int and type(failures) is int and 0 <= failures <= total, '관찰 건수를 확인하세요.')
        require(type(row.get('closed', False)) is bool, 'closed에는 true 또는 false를 지정하세요.')
        rates.append(failures / total if total else None)
    require(len(pair) == 2 and 'closed' not in pair[1], '이전과 현재 두 구간만 지정하고 종료 여부는 이전 구간에만 넣으세요.')
    before, after = pair
    if before['condition'] != after['condition']:
        state = 'incomparable'
    elif None in rates:
        state = 'unobserved'
    elif not after['failures']:
        state = 'not_seen'
    else:
        state = 'reopened' if before.get('closed') else 'observed'
    return dict(state=state, versions=[row['version'] for row in pair], rates=rates), state == 'not_seen'


def release(rows):
    """기록에 적힌 적용 순서와 산출물 식별자를 대조한다. 배포·호환성을 추정하지 않는다."""
    issues, previous = {}, set()
    fields = ('revision', 'artifact', 'running', 'compatibility', 'rollback')
    for row in records(rows, {'id', 'requires'}, fields):
        missing = []
        for field in fields:
            if row.get(field) is None:
                missing.append(field)
            else:
                require(label(row[field]), '릴리스 근거에는 식별자나 null을 지정하세요.')
        if row.get('running') and row['running'] != row.get('artifact'):
            missing.append('running')
        if labels(row['requires']) - previous:
            missing.append('order')
        if missing:
            issues[row['id']] = missing
        previous.add(row['id'])
    return {'issues': issues}, not issues


def main():
    tools = {'features': features, 'runs': runs, 'history': history, 'release': release}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=tools)
    parser.add_argument('file', type=Path)
    args = parser.parse_args()
    try:
        path = args.file.absolute()
        require(not any(part.is_symlink() for part in (*reversed(path.parents), path)) and path.is_file(),
                '링크를 거치지 않는 일반 JSON 파일을 지정하세요.')
        data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_keys)
        result, ok = tools[args.kind](data)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if ok else 1
    except (OSError, ValueError, RecursionError) as exc:
        print(f'오류 · {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
