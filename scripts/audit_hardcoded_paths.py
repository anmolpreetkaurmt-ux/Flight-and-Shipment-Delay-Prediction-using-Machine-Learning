import os

base_dir = r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2"

hardcoded_findings = []
for root, dirs, files in os.walk(base_dir):
    if '.git' in root or '__pycache__' in root or 'venv' in root or '.venv' in root:
        continue
    for file in files:
        if file.endswith('.py'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
                for idx, line in enumerate(lines, 1):
                    if 'C:\\Users' in line or 'c:\\Users' in line or 'anmol' in line:
                        hardcoded_findings.append((os.path.relpath(filepath, base_dir), idx, line.strip()))

print("=== HARDCODED WINDOWS PATHS FOUND ===")
for file, line_num, code in hardcoded_findings:
    print(f"{file}:{line_num} -> {code}")
