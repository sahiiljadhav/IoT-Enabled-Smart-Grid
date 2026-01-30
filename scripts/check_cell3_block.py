import nbformat
nb=nbformat.read('notebooks/04_deep_models.ipynb', as_version=4)
cell=None
for c in nb.cells:
    if c.cell_type=='code' and 'Cell 3: Data Loading & Preprocessing' in c.source:
        cell=c
        break
if cell is None:
    print('Cell not found')
    raise SystemExit(1)
lines=cell.source.splitlines()
start=None
end=None
for i,l in enumerate(lines):
    if l.strip()=="from pathlib import Path":
        start=i
    if l.strip()=="df.to_csv(DATA_DIR / 'clean.csv')":
        end=i
if start is None or end is None:
    print('Block not found')
    print('\n'.join(lines))
    raise SystemExit(1)
block='\n'.join(lines[start:end+1])
expected='''from pathlib import Path

PROJECT_ROOT = Path.cwd()
DATASET_PATH = PROJECT_ROOT / 'iiot_smart_grid_dataset.csv'

assert DATASET_PATH.exists(), f"Dataset not found at {DATASET_PATH}"

df = load_data(str(DATASET_PATH))
df = drop_final_partial_day(df)
df = ensure_hourly_index(df)
df.to_csv(DATA_DIR / 'clean.csv')'''
print('MATCH:', block==expected)
if not (block==expected):
    print('\n--- ACTUAL ---\n')
    print(block)
    print('\n--- EXPECTED ---\n')
    print(expected)
else:
    print('Cell 3 block matches expected exactly')
