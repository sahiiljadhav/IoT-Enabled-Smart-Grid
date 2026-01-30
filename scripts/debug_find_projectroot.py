import nbformat
nb = nbformat.read('notebooks/04_deep_models.ipynb', as_version=4)
for i, c in enumerate(nb.cells, start=1):
    src = c.get('source','')
    if 'PROJECT_ROOT' in src:
        print('--- CELL', i, 'TYPE', c.get('cell_type'))
        print('repr(source):')
        print(repr(src))
        print('\n--- RAW ---\n')
        print(src)
        print('\n')
