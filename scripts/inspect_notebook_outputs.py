import nbformat
nb=nbformat.read('notebooks/04_deep_models.ipynb', as_version=4)
for i,c in enumerate(nb.cells, start=1):
    outs=c.get('outputs', [])
    if outs:
        print(f'Cell {i} has {len(outs)} outputs')
        for o in outs:
            text = o.get('text') or ''.join(o.get('data', {}).get('text/plain', ''))
            if text:
                print('--- output text ---')
                print(text)
                print('-------------------')
print('Done')
