import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

with open(os.path.join(HERE, "files.txt")) as f:
    paths = [line.strip() for line in f if line.strip()]

with open(os.path.join(HERE, "output.txt"), "w", encoding="utf-8") as out:
    for p in paths:
        out.write("===== " + p + " =====\n")
        try:
            with open(os.path.join(ROOT, p), encoding="utf-8") as src:
                out.write(src.read() + "\n\n")
        except Exception as e:
            out.write("could not read: " + str(e) + "\n\n")
            
import subprocess

with open(os.path.join(HERE, "output.txt"), encoding="utf-8") as f:
    subprocess.run("clip", input=f.read().encode("utf-16"), check=True)

print("Copied to clipboard")