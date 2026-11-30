import shutil, os, sys
D = sys.argv[1]
src, dst = r"C:/project2602", r"C:/p2602_main"
paths = [f"data/loop/{D}", f"reports/nightly/{D}.md", "process/loop_log.md"]
for p in paths:
    s, t = os.path.join(src, p), os.path.join(dst, p)
    if os.path.isdir(s):
        shutil.copytree(s, t, dirs_exist_ok=True)
    else:
        os.makedirs(os.path.dirname(t), exist_ok=True)
        shutil.copy(s, t)
    print("copied", p)
