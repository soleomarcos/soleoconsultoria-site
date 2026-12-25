"""Baixa e corta as fotos dos menus (img/menu/). Fora da cadeia: rodar só ao trocar ou acrescentar foto em _dados/menu.py.

Uso: python3 _ferramentas/fotos_menu.py . [pasta com ID.jpg já baixados]
"""
import io, sys, urllib.request
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(ROOT / "_dados"))
from menu import FOTOS  # noqa: E402

cache = Path(sys.argv[2]) if len(sys.argv) > 2 else None
fora = ROOT / "img/menu"
fora.mkdir(parents=True, exist_ok=True)
for nome, (n, c) in FOTOS.items():
    p = cache and cache / f"{n}.jpg"
    if p and p.exists():
        b = p.read_bytes()
    else:
        u = f"https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&cs=tinysrgb&w=1280"
        b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})).read()
    i = ImageOps.exif_transpose(Image.open(io.BytesIO(b))).convert("RGB")
    for sufixo, t in (("", (640, 427)), ("-m", (184, 124))):
        ImageOps.fit(i, t, Image.LANCZOS, centering=(0.5, c)).save(fora / f"{nome}{sufixo}.webp", quality=74, method=6)
print(f"fotos_menu: {len(FOTOS)} fotos")
