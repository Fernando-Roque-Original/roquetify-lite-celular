import os, zipfile, sys
AA = os.path.dirname(os.path.abspath(__file__))
base = os.path.join(AA, "build", "base.apk")
dst = os.path.join(AA, "build", "com-assets.apk")
assets = os.path.join(AA, "assets")
if not os.path.isfile(base):
    sys.exit("base.apk nao existe")
n_assets = 0
with zipfile.ZipFile(base, "r") as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        if item.filename.startswith("assets") or item.filename.startswith("lib/"):
            continue
        zout.writestr(item, zin.read(item.filename))
    if os.path.isdir(assets):
        for root, _, files in os.walk(assets):
            for f in sorted(files):
                full = os.path.join(root, f)
                rel = os.path.relpath(full, assets).replace(os.sep, "/")
                zout.write(full, "assets/" + rel)
                n_assets += 1
os.replace(dst, base)
print("%d assets, 0 .so (pure Java Lite)" % n_assets)
