#!/usr/bin/env python3
"""Post item pertama `status: belum` dalam social/threads-queue.md ke Threads.
Cetak: TIADA | OK <no> <link> <ayat pertama> | GAGAL <mesej>"""
import re, subprocess, datetime, sys
p = "social/threads-queue.md"; s = open(p).read()
m = re.search(r"## (\d+)\n- status: belum\n(?:- tag: (.*)\n)?- teks: \|\n((?:    .*\n|\n)+?)(?=\n## |\Z)", s)
if not m: print("TIADA"); sys.exit(0)
txt = "\n".join(l[4:] for l in m.group(3).rstrip("\n").split("\n"))
import os
env = dict(os.environ, TOPIC_TAG=(m.group(2) or "").strip())
r = subprocess.run(["tools/threads-post.sh", txt], capture_output=True, text=True, env=env)
out = (r.stdout + r.stderr).strip()
if r.returncode != 0 or not r.stdout.startswith("OK"):
    print("GAGAL", out); sys.exit(1)
link = r.stdout.split()[-1]
t = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)).strftime("%d/%m/%Y %H:%M")
head = m.group(0).replace("- status: belum", f"- status: dah post\n- link: {link}\n- masa: {t}", 1)
open(p, "w").write(s.replace(m.group(0), head, 1))
print("OK", m.group(1), link, txt.split("\n")[0])
