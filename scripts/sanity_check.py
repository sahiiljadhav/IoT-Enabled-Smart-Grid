from pathlib import Path
import sys
import pandas as pd
import numpy as np
from scripts.data_utils import ensure_hourly_index


def find_project_root(start=Path.cwd(), markers=('iiot_smart_grid_dataset.csv', 'TASKS.md', '.git')):
    p = start
    while True:
        if any((p / m).exists() for m in markers):
            return p
        if p.parent == p:
            break
        p = p.parent
    return None


def test_ensure_hourly_index():
    # irregular hourly points between start and end
    idx = pd.to_datetime(['2024-01-01 00:00', '2024-01-01 02:00', '2024-01-01 05:00'])
    df = pd.DataFrame({'v': [1, 2, 3]}, index=idx)
    out = ensure_hourly_index(df)
    start, end = idx.min(), idx.max()
    expected_len = int((end - start) / pd.Timedelta(hours=1)) + 1
    assert len(out.index) == expected_len, f"Expected {expected_len} rows, got {len(out.index)}"
    assert out.index[0] == start, "Start mismatch"
    assert out.index[-1] == end, "End mismatch"


def test_find_project_root():
    # should find the repo root when starting from cwd
    root = find_project_root(start=Path.cwd())
    assert root is not None, "Project root not found from cwd"
    ds = root / 'iiot_smart_grid_dataset.csv'
    assert ds.exists(), f"Dataset not found at {ds}"

    # should also work when starting from notebooks/
    nb_start = Path.cwd() / 'notebooks'
    root2 = find_project_root(start=nb_start)
    assert root2 == root, f"Expected same root, got {root2} vs {root}"


if __name__ == '__main__':
    try:
        test_ensure_hourly_index()
        print('PASS: ensure_hourly_index')
    except AssertionError as e:
        print('FAIL: ensure_hourly_index -', e)
        sys.exit(1)

    try:
        test_find_project_root()
        print('PASS: find_project_root and dataset resolution')
    except AssertionError as e:
        print('FAIL: find_project_root -', e)
        sys.exit(1)

    print('\nAll sanity checks passed.')
