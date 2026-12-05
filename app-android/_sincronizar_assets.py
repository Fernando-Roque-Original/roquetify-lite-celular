import os, shutil
AA = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AA)
ASSETS = os.path.join(AA, "assets")
LIXO = (".antes-", ".bak-", ".orig", ".rej", "~")
def ehLixo(n): return any(m in n for m in LIXO)
def copiar(o, d, c=None):
    if c is None: c = {"n": 0}
    if not os.path.isdir(o): return c
    os.makedirs(d, exist_ok=True)
    for nome in sorted(os.listdir(o)):
        oo = os.path.join(o, nome); dd = os.path.join(d, nome)
        if os.path.isdir(oo): copiar(oo, dd, c); continue
        if ehLixo(nome): continue
        shutil.copy2(oo, dd); c["n"] += 1
    return c
if os.path.isdir(ASSETS):
    shutil.rmtree(ASSETS)
os.makedirs(ASSETS, exist_ok=True)
c1 = copiar(os.path.join(RAIZ, "src"), os.path.join(ASSETS, "src"))
n = 0
for nome in ["index.html", "styles.css", "mobile.css", "sw.js", "manifest.webmanifest"]:
    o = os.path.join(RAIZ, nome)
    if os.path.isfile(o):
        shutil.copy2(o, os.path.join(ASSETS, nome)); n += 1
for p in ("icons", "presets"):
    o = os.path.join(RAIZ, p)
    if os.path.isdir(o): copiar(o, os.path.join(ASSETS, p))
print("OK lite sync: src=%d soltos=%d (zero native libs)" % (c1["n"], n))
