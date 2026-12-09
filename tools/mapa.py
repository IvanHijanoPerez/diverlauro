"""Genera img/mapa.webp: mapa estático de la zona de Diver Lauro a partir de teselas de OpenStreetMap.

Uso:  python tools/mapa.py
Solo hace falta ejecutarlo una vez (o si cambia la ubicación). Descarga unas pocas teselas,
respetando la política de uso de OpenStreetMap. Atribución obligatoria: "© OpenStreetMap".
"""
import io
import math
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
LAT, LON = 36.6574069, -4.5781131
ZOOM = 17
W, H = 1100, 1000          # tamaño final
TILE = 256
UA = "diverlauro-web-build/1.0 (static map, few tiles)"


def tile_xy(lat, lon, z):
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    y = (1.0 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2.0 * n
    return x, y


def main():
    fx, fy = tile_xy(LAT, LON, ZOOM)
    px, py = fx * TILE, fy * TILE                 # píxel global del punto
    left, top = px - W / 2, py - H / 2
    tx0, ty0 = int(left // TILE), int(top // TILE)
    tx1, ty1 = int((left + W) // TILE), int((top + H) // TILE)
    canvas = Image.new("RGB", ((tx1 - tx0 + 1) * TILE, (ty1 - ty0 + 1) * TILE), "#ffffff")
    for tx in range(tx0, tx1 + 1):
        for ty in range(ty0, ty1 + 1):
            url = f"https://tile.openstreetmap.org/{ZOOM}/{tx}/{ty}.png"
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                tile = Image.open(io.BytesIO(r.read())).convert("RGB")
            canvas.paste(tile, ((tx - tx0) * TILE, (ty - ty0) * TILE))
    ox, oy = int(left - tx0 * TILE), int(top - ty0 * TILE)
    img = canvas.crop((ox, oy, ox + W, oy + H))
    out = ROOT / "img" / "mapa.webp"
    img.save(out, "WEBP", quality=82, method=6)
    print("OK", out, img.size, f"teselas: {(tx1 - tx0 + 1) * (ty1 - ty0 + 1)}")


if __name__ == "__main__":
    main()
