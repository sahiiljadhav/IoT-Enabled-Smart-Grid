from pathlib import Path

def find_project_root(start=Path.cwd(), markers=('iiot_smart_grid_dataset.csv','TASKS.md','.git')):
    p = start
    while True:
        if any((p / m).exists() for m in markers):
            return p
        if p.parent == p:
            break
        p = p.parent
    return None

# Simulate nbconvert running from notebooks/
start = Path.cwd() / 'notebooks'
print('Simulated start:', start)
root = find_project_root(start=start)
print('Found root:', root)
print('Root exists?', root is not None and root.exists())
print('Dataset at', (root / 'iiot_smart_grid_dataset.csv') if root else None)
