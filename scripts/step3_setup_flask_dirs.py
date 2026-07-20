import os

base_dir = r"c:\Users\anmol\OneDrive\Desktop\internship\project_internship2"

# Flask web app subdirectories
web_dirs = [
    os.path.join(base_dir, "static"),
    os.path.join(base_dir, "static", "css"),
    os.path.join(base_dir, "static", "js"),
    os.path.join(base_dir, "static", "images"),
    os.path.join(base_dir, "templates")
]

for d in web_dirs:
    os.makedirs(d, exist_ok=True)
    print(f"Created web directory: {d}")

print("\nFlask web application folder hierarchy established successfully!")
