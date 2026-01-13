import os

for root, _, files in os.walk('.'):
    for f in files:
        if 'report' in f.lower():
            print(os.path.join(root, f))
