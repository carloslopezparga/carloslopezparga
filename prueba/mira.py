import importlib.util, subprocess, sys, threading, time
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
spec = importlib.util.spec_from_file_location("safari_test", Path(__file__).resolve().parents[1] / "scripts/safari/test.py")
s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
s.OUT.mkdir(exist_ok=True)
threading.Thread(target=ThreadingHTTPServer(("127.0.0.1", s.PORT), partial(s.Quiet, directory=str(s.ROOT))).serve_forever, daemon=True).start()
def run(*c):
    r = subprocess.run(c, capture_output=True, text=True); return (r.stdout + r.stderr).strip()[:300]
out = []
def state(when):
    out.append(f"- {when}: reduceMotion = `{run('defaults', 'read', 'com.apple.universalaccess', 'reduceMotion')}`, com.apple.Accessibility ReduceMotionEnabled = `{run('defaults', 'read', 'com.apple.Accessibility', 'ReduceMotionEnabled')}`")
state("al llegar")
for d, k in (("com.apple.universalaccess", "reduceMotion"), ("com.apple.Accessibility", "ReduceMotionEnabled")): run("defaults", "write", d, k, "-bool", "false")
run("killall", "cfprefsd"); s.controls(); b = s.Mac()
names = ["gif control", "png control", "plain", "blend", "mask", "blend+mask", "abs", "abs+blend+mask", "late src", "late source", "late source, first", "late src, abs", "late src, abs+blend+mask", "late node", "late node, abs+blend+mask", "will-change", "wrapper", "blend in wrapper, abs"]
got = s.motion(b, names, f"http://localhost:{s.PORT}/prueba/variantes.html", "variantes", 12)
out += [f"- {n}: {v:.2%} {'moves' if v > s.MOVES else 'still'}" for n, v in got.items()]
print("\n".join(out)); (s.OUT / "report.md").write_text("\n".join(out) + "\n")
