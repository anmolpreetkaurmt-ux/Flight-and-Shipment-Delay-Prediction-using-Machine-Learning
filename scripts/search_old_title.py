import os

base_dir = r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2"

matches = []
for root, dirs, files in os.walk(base_dir):
    if '.git' in root or '__pycache__' in root or 'venv' in root or 'node_modules' in root:
        continue
    for file in files:
        if file.endswith(('.py', '.md', '.html', '.css', '.js', '.txt')):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    if 'Flight Delay Prediction' in content or 'Flight_Delay_Prediction' in content:
                        matches.append(filepath)
            except Exception as e:
                pass

print("=== FILES CONTAINING OLD TITLE ===")
for m in matches:
    print(os.path.relpath(m, base_dir))
