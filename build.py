#!/usr/bin/env python3
"""prompter.html + fonts/ -> tek başına çalışan PariPrompter.html (yazı tipleri dosyanın içinde).

Kullanım: python3 build.py
"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "prompter.html"
OUT = ROOT / "PariPrompter.html"


def inline_font(match):
    path = ROOT / match.group(1)
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return 'url("data:font/woff2;base64,' + data + '")'


html = SRC.read_text(encoding="utf-8")
html, count = re.subn(r'url\("(fonts/[^"]+\.woff2)"\)', inline_font, html)
if count == 0:
    raise SystemExit("prompter.html içinde fonts/ bağlantısı bulunamadı")
OUT.write_text(html, encoding="utf-8")
print(f"{OUT.name}: {count} yazı tipi gömüldü, {OUT.stat().st_size // 1024} KB")

# İnternetsiz sesle takip için klasör: PariPrompter.html + vosk.js + models/<dil>.js -> dist/PariPrompter-web.zip
models = sorted((ROOT / "models").glob("*.tar.gz"))
vosk = ROOT / "node_modules" / "vosk-browser" / "dist" / "vosk.js"
if not models or not vosk.exists():
    print("web paketi atlandı: önce npm install ve npm run models")
else:
    import zipfile

    def zinfo(name, compress=zipfile.ZIP_DEFLATED):
        info = zipfile.ZipInfo(name, date_time=(2026, 12, 1, 0, 0, 0))
        info.compress_type = compress
        info.external_attr = 0o644 << 16
        return info

    def patch_vosk(src):
        """vosk-browser'ın gömülü worker'ı file:// sayfada (origin "null") model adresini çözemez.
        Model blob: adresiyle verilir; '#tr-v1' gibi bir ek önbellek anahtarı olur, böylece model
        bir kez açılır ve sonraki açılışlarda tarayıcının deposundan gelir."""
        m = re.search(r'["\x27]([A-Za-z0-9+/=]{100000,})["\x27]', src)
        worker = base64.b64decode(m.group(1)).decode("utf-8")
        fixes = [
            ('const modelPath = storagePath + "/" + modelUrl.replace(/[\\W]/g, "_");',
             'const modelPath = storagePath + "/" + (modelUrl.split("#")[1] || modelUrl).replace(/[\\W]/g, "_");'),
            ('const fullModelUrl = new URL(modelUrl, location.href.replace(/^blob:/, ""));',
             'const fullModelUrl = new URL(modelUrl.split("#")[0]);'),
        ]
        for old, new in fixes:
            if worker.count(old) != 1:
                raise SystemExit("vosk.js beklenen biçimde değil: " + old)
            worker = worker.replace(old, new)
        return src[:m.start(1)] + base64.b64encode(worker.encode("utf-8")).decode("ascii") + src[m.end(1):]
    zpath = ROOT / "dist" / "PariPrompter-web.zip"
    zpath.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(OUT, "PariPrompter/PariPrompter.html")
        z.writestr(zinfo("PariPrompter/vosk.js"), patch_vosk(vosk.read_text(encoding="utf-8")))
        for m in models:
            lang = m.name.split(".")[0]
            js = "window.PARI_MODEL_" + lang + " = \"" + base64.b64encode(m.read_bytes()).decode("ascii") + "\";\n"
            z.writestr(zinfo("PariPrompter/models/" + lang + ".js", zipfile.ZIP_STORED), js)
    print(f"{zpath.relative_to(ROOT)}: {zpath.stat().st_size // (1024 * 1024)} MB")
