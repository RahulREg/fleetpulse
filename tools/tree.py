import os

SKIP = {"node_modules", ".git", "dist", "bin", "obj", ".vs"}
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

with open(os.path.join(HERE, "tree.txt"), "w", encoding="utf-8") as out:
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP]
        rel = os.path.relpath(root, ROOT)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        out.write("  " * depth + os.path.basename(root) + "/\n")
        for f in files:
            out.write("  " * (depth + 1) + f + "\n")
            
import subprocess

with open(os.path.join(HERE, "tree.txt"), encoding="utf-8") as f:
    subprocess.run("clip", input=f.read().encode("utf-16"), check=True)

print("Copied to clipboard")