import os
import sys
import traceback

base_dir = r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2"

files_to_check = [
    os.path.join(base_dir, "templates", "index.html"),
    os.path.join(base_dir, "templates", "result.html"),
    os.path.join(base_dir, "templates", "error.html"),
    os.path.join(base_dir, "models", "random_forest_model.joblib"),
    os.path.join(base_dir, "models", "encoders.joblib"),
    os.path.join(base_dir, "static", "css", "style.css"),
    os.path.join(base_dir, "static", "js", "script.js"),
    os.path.join(base_dir, "app.py")
]

print("=== VERIFYING PROJECT FILES ===")
missing_count = 0
for filepath in files_to_check:
    exists = os.path.exists(filepath)
    size = os.path.getsize(filepath) if exists else 0
    status = f"EXISTS ({size} bytes)" if exists else "MISSING!"
    print(f" - {os.path.relpath(filepath, base_dir)}: {status}")
    if not exists:
        missing_count += 1

if missing_count == 0:
    print("\nALL REQUIRED FILES ARE PRESENT!")
else:
    print(f"\nWARNING: {missing_count} required file(s) missing!")
