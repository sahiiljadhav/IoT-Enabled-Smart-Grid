import nbformat

nb = nbformat.read('notebooks/04_deep_models.ipynb', as_version=4)
for cell in nb.cells:
    cell.pop('outputs', None)
    cell['execution_count'] = None
nbformat.write(nb, 'notebooks/04_deep_models.ipynb')
print('Cleared notebook outputs')
