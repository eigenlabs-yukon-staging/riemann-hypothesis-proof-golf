import json
from pathlib import Path
import sys


def qualifies(candidate, incumbent):
    return (type(candidate) is int and type(incumbent) is int
            and candidate > 0 and incumbent > 0
            and 100 * candidate <= 95 * incumbent)


if __name__ == '__main__':
    data = json.load(sys.stdin)
    # llm-verifier executes a copy at /snapshot/entrypoint.py; bundled protected
    # data remains under /snapshot/files/<original repository-relative path>.
    checkpoint = (Path('/snapshot/files/checkers/checkpoint.json')
                  if Path(__file__).name == 'entrypoint.py'
                  else Path(__file__).with_name('checkpoint.json'))
    policy = json.loads(checkpoint.read_text())
    incumbent = policy['source_bytes']
    size_ok = qualifies(data['candidate_bytes'], incumbent)
    ready = policy['real_baseline_verified'] is True
    print(json.dumps({'passed': size_ok and ready, 'size_gate_passed': size_ok,
                      'real_baseline_verified': ready,
                      'incumbent_bytes': incumbent, 'maximum_candidate_bytes': 95 * incumbent // 100}))
