import nbformat
nb = nbformat.read('notebooks/04_deep_models.ipynb', as_version=4)
found = False
for i, c in enumerate(nb.cells, start=1):
    src = c.get('source','')
    if "PROJECT_ROOT = Path.cwd()" in src:
        print(f'Found in cell {i} source:\n{src}\n')
        found = True
    # check outputs text
    for o in c.get('outputs', []):
        text = ''.join(o.get('text','')) if isinstance(o.get('text',''), list) else o.get('text','')
        if text and "PROJECT_ROOT = Path.cwd()" in text:
            print(f'Found in cell {i} output:\n{text}\n')
            found = True
if not found:
    print('No occurrences in sources or outputs')
