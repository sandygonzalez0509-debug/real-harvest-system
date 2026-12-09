"""
tarjeta.py · Real Harvest Radar V3.9.5 ÉLITE · Guía Maestra de Identidad Visual V1.0 (idea de Sandy)
-----------------------------------------------------------------------------------------------------
Convierte cada señal del radar en una tarjeta PNG para Telegram.
· Paleta oficial HEX de la Guía Maestra (fondo · borde neón · texto principal · texto secundario).
· 14 bloques en orden fijo · altura elástica: la imagen crece hasta mostrar el 100% de las variables.
· Íconos dibujados con Pillow (no depende de fuentes de emoji en Render).
· Fuentes automáticas: al arrancar revisa /var/data/fonts; la primera vez descarga Inter (licencia OFL) desde su
  repositorio oficial y la deja en el disco de Render (respaldo /tmp/fonts). Mientras tanto usa la fuente de Pillow.
Uso: png_bytes = renderizar(datos)  ·  texto = caption(datos)
"""
import io
import math
import os
import shutil
import tempfile
import threading
import urllib.request
import zipfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

VERSION_TXT = "V3.9.5 ÉLITE"

# ---------------------------------------------------------------- paleta oficial (Guía Maestra V1.0)
PALETA = {
    "micro":       {"fondo": "#0B2B1D", "neon": "#00FF6A", "texto": "#E6FFF2", "sec": "#B9FFD6"},
    "base":        {"fondo": "#302714", "neon": "#FFD700", "texto": "#FFF3C4", "sec": "#E9D9A6"},
    "alto":        {"fondo": "#0A293C", "neon": "#00CFFF", "texto": "#E0F7FF", "sec": "#A6E9FF"},
    "elite":       {"fondo": "#351B19", "neon": "#FF6A00", "texto": "#FFE6E0", "sec": "#FFC1A3"},
    "cosecha":     {"fondo": "#30124E", "neon": "#D400FF", "texto": "#FFFFFF", "sec": "#E2B3FF"},
    "laboratorio": {"fondo": "#102A4A", "neon": "#2EA8FF", "texto": "#E6F4FF", "sec": "#BBDFFF"},
    "subio":       {"fondo": "#4A0072", "neon": "#FF2EC4", "texto": "#FFFFFF", "sec": "#FFC2F4", "acento": "#FF8A00"},
    "giro":        {"fondo": "#003B46", "neon": "#00E5FF", "texto": "#E6FFFF", "sec": "#A6F6FF"},
    "correlacion": {"fondo": "#4A3200", "neon": "#FFD166", "texto": "#FFF8E6", "sec": "#FFE6A6"},
}
NIVELES = {
    "micro": ("NIVEL MICRO", "2.5–3.4%"),
    "base": ("NIVEL BASE", "3.5–7.9%"),
    "alto": ("NIVEL ALTO", "8–17.9%"),
    "elite": ("NIVEL ÉLITE", "18%+"),
}
FONDO_TARJETA = ("#060A14", "#0B1428")       # degradado del fondo oscuro futurista
PANEL = "#0C1830"
TEXTO = "#EAF0FF"
TEXTO_SEC = "#AFC0E0"
ORO = "#FFD24A"
ROJO = "#FF5A6E"
VERDE = "#3DFF8B"

S = 2                     # supersampling: se dibuja al doble y se reduce (bordes suaves)
ANCHO = 1080
M = 34                    # margen exterior

# ---------------------------------------------------------------- fuentes automáticas (Inter · licencia OFL)
_DIR = os.path.dirname(os.path.abspath(__file__))
FONTS_DIR = os.getenv("FONTS_DIR", "/var/data/fonts")
FONTS_RESPALDO = "/tmp/fonts"
FUENTES_NECESARIAS = ("Inter-Regular", "Inter-SemiBold", "Inter-ExtraBold", "InterDisplay-BlackItalic")
INTER_ZIPS = (
    "https://github.com/rsms/inter/releases/download/v4.1/Inter-4.1.zip",
    "https://github.com/rsms/inter/releases/download/v4.0/Inter-4.0.zip",
)
_FUENTES = {
    "titulo": ("InterDisplay-BlackItalic", "Inter-ExtraBold"),
    "negra": ("Inter-ExtraBold",),
    "media": ("Inter-SemiBold", "Inter-ExtraBold"),
    "normal": ("Inter-Regular",),
}
_CACHE_F = {}
_LOCK_FUENTES = threading.Lock()
ESTADO_FUENTES = {"listas": False, "carpeta": None, "detalle": "sin revisar"}


def _carpetas_fuentes():
    return [FONTS_DIR, FONTS_RESPALDO, os.path.join(_DIR, "fonts"), "/usr/share/fonts/opentype/inter"]


def _buscar_fuente(nombre: str):
    for carpeta in _carpetas_fuentes():
        for ext in (".ttf", ".otf"):
            ruta = os.path.join(carpeta, nombre + ext)
            if os.path.exists(ruta) and os.path.getsize(ruta) > 10000:
                return ruta
    return None


def _carpeta_escribible():
    for carpeta in (FONTS_DIR, FONTS_RESPALDO):
        try:
            os.makedirs(carpeta, exist_ok=True)
            prueba = os.path.join(carpeta, ".prueba")
            with open(prueba, "w") as fh:
                fh.write("ok")
            os.remove(prueba)
            return carpeta
        except Exception:
            continue
    return None


def asegurar_fuentes() -> bool:
    """Revisa si las 4 fuentes Inter ya están en el disco. Si falta alguna, descarga el paquete oficial
    de Inter una sola vez y guarda solo los 4 archivos .ttf que usa la tarjeta."""
    with _LOCK_FUENTES:
        faltan = [n for n in FUENTES_NECESARIAS if not _buscar_fuente(n)]
        if not faltan:
            ESTADO_FUENTES.update(listas=True, carpeta=os.path.dirname(_buscar_fuente(FUENTES_NECESARIAS[0])),
                                  detalle="fuentes Inter listas")
            return True
        destino = _carpeta_escribible()
        if not destino:
            ESTADO_FUENTES.update(detalle="sin carpeta escribible para las fuentes")
            return False
        for url in INTER_ZIPS:
            tmp = None
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "RealHarvestRadar/3.9.5"})
                with urllib.request.urlopen(req, timeout=120) as r, tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as fh:
                    shutil.copyfileobj(r, fh)
                    tmp = fh.name
                guardadas = 0
                with zipfile.ZipFile(tmp) as z:
                    # primero la carpeta ttf del paquete; si el paquete cambia de orden, cualquier .ttf con ese nombre
                    entradas = sorted(z.namelist(), key=lambda e: 0 if "/ttf/" in "/" + e else 1)
                    for entrada in entradas:
                        base = os.path.basename(entrada)
                        nombre, ext = os.path.splitext(base)
                        if ext.lower() == ".ttf" and nombre in faltan and not os.path.exists(os.path.join(destino, base)):
                            with z.open(entrada) as src, open(os.path.join(destino, base), "wb") as out:
                                shutil.copyfileobj(src, out)
                            guardadas += 1
                faltan = [n for n in FUENTES_NECESARIAS if not _buscar_fuente(n)]
                print(f"[TARJETA] fuentes Inter: {guardadas} guardadas en {destino} desde {url.rsplit('/', 1)[-1]}")
                if not faltan:
                    _CACHE_F.clear()
                    ESTADO_FUENTES.update(listas=True, carpeta=destino, detalle=f"fuentes Inter descargadas en {destino}")
                    return True
            except Exception as e:
                print(f"[TARJETA] descarga de fuentes ({url.rsplit('/', 1)[-1]}): {type(e).__name__}: {e}")
            finally:
                if tmp and os.path.exists(tmp):
                    try:
                        os.remove(tmp)
                    except Exception:
                        pass
        ESTADO_FUENTES.update(detalle=f"faltan {', '.join(faltan)}: se usa la fuente de respaldo")
        return False


def iniciar_fuentes():
    """Se llama al importar: revisa y descarga en segundo plano, sin frenar el arranque del radar."""
    if os.getenv("TARJETA_DESCARGAR_FUENTES", "true").lower() != "true":
        return
    threading.Thread(target=asegurar_fuentes, daemon=True, name="fuentes-inter").start()


def fuente(tipo: str, tam: int):
    clave = (tipo, tam)
    if clave in _CACHE_F:
        return _CACHE_F[clave]
    f = None
    for nombre in _FUENTES.get(tipo, ()):
        ruta = _buscar_fuente(nombre)
        if ruta:
            try:
                f = ImageFont.truetype(ruta, tam * S)
                break
            except Exception:
                pass
    if f is None:
        ruta = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if tipo != "normal"
                else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
        if os.path.exists(ruta):
            f = ImageFont.truetype(ruta, tam * S)
    if f is None:
        try:
            f = ImageFont.load_default(tam * S)
        except TypeError:
            f = ImageFont.load_default()
    if ESTADO_FUENTES["listas"] or f is not None and _buscar_fuente(_FUENTES.get(tipo, ("",))[0]):
        _CACHE_F[clave] = f          # solo se guarda en caché cuando ya es la fuente definitiva
    return f


iniciar_fuentes()


# ---------------------------------------------------------------- utilidades de dibujo
def limpiar(t) -> str:
    """Quita emojis y selectores de variación: los íconos se dibujan aparte con Pillow."""
    out = []
    for ch in str(t if t is not None else ""):
        cp = ord(ch)
        if (0x1F000 <= cp <= 0x1FAFF or 0x2600 <= cp <= 0x27BF or 0x2B00 <= cp <= 0x2BFF or cp in (0xFE0F, 0x200D, 0x20E3)
                or 0x1F1E6 <= cp <= 0x1F1FF or 0x2190 <= cp <= 0x21FF and cp not in (0x2192,)):
            continue
        out.append(ch)
    limpio = "".join(out)
    while "  " in limpio:
        limpio = limpio.replace("  ", " ")
    return limpio


def hx(c, a=255):
    c = c.lstrip("#")
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), a)


def _s(v):
    return int(round(v * S))


def ancho_txt(d, t, f):
    return d.textlength(limpiar(t), font=f) / S


def envolver(d, texto, f, max_w):
    """Corta el texto en líneas que caben en max_w (px finales)."""
    lineas = []
    for parrafo in str(texto).split("\n"):
        parrafo = limpiar(parrafo)
        palabras = parrafo.split(" ")
        actual = ""
        for p in palabras:
            prueba = (actual + " " + p).strip()
            if ancho_txt(d, prueba, f) <= max_w or not actual:
                actual = prueba
            else:
                lineas.append(actual)
                actual = p
        lineas.append(actual)
    return lineas


def neon_rect(capa, caja, radio, color, grosor=3, brillo=14, relleno=None):
    """Rectángulo redondeado con resplandor neón (el brillo se calcula solo alrededor de la caja)."""
    x0, y0, x1, y1 = caja
    pad = brillo * 2 + grosor + 6
    gx0, gy0 = max(0, _s(x0 - pad)), max(0, _s(y0 - pad))
    gx1, gy1 = min(capa.width, _s(x1 + pad)), min(capa.height, _s(y1 + pad))
    glow = Image.new("RGBA", (gx1 - gx0, gy1 - gy0), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.rounded_rectangle([_s(x0) - gx0, _s(y0) - gy0, _s(x1) - gx0, _s(y1) - gy0], radius=_s(radio),
                        outline=hx(color, 230), width=_s(grosor + 4))
    glow = glow.filter(ImageFilter.GaussianBlur(_s(brillo) / 2))
    capa.alpha_composite(glow, (gx0, gy0))
    capa.alpha_composite(glow, (gx0, gy0))
    d = ImageDraw.Draw(capa)
    if relleno:
        d.rounded_rectangle([_s(x0), _s(y0), _s(x1), _s(y1)], radius=_s(radio), fill=hx(relleno, 235))
    d.rounded_rectangle([_s(x0), _s(y0), _s(x1), _s(y1)], radius=_s(radio), outline=hx(color), width=_s(grosor))


def texto(d, xy, t, f, color, anchor="la"):
    d.text((_s(xy[0]), _s(xy[1])), limpiar(t), font=f, fill=hx(color), anchor=anchor)


# ---------------------------------------------------------------- íconos vectoriales
def _poli(d, pts, x, y, s, color, ancho=0):
    p = [(_s(x + px * s), _s(y + py * s)) for px, py in pts]
    if ancho:
        d.line(p + [p[0]], fill=hx(color), width=_s(ancho), joint="curve")
    else:
        d.polygon(p, fill=hx(color))


def ic_brote(d, x, y, s, c):
    d.line([_s(x + .5 * s), _s(y + .95 * s), _s(x + .5 * s), _s(y + .45 * s)], fill=hx(c), width=_s(s * .09))
    d.ellipse([_s(x + .05 * s), _s(y + .2 * s), _s(x + .5 * s), _s(y + .55 * s)], fill=hx(c))
    d.ellipse([_s(x + .5 * s), _s(y + .05 * s), _s(x + .98 * s), _s(y + .45 * s)], fill=hx(c))


def ic_trigo(d, x, y, s, c):
    d.line([_s(x + .5 * s), _s(y + s), _s(x + .5 * s), _s(y + .1 * s)], fill=hx(c), width=_s(s * .07))
    for i in range(4):
        yy = y + (.15 + i * .19) * s
        d.ellipse([_s(x + .2 * s), _s(yy), _s(x + .5 * s), _s(yy + .17 * s)], fill=hx(c))
        d.ellipse([_s(x + .5 * s), _s(yy), _s(x + .8 * s), _s(yy + .17 * s)], fill=hx(c))
    d.ellipse([_s(x + .4 * s), _s(y), _s(x + .6 * s), _s(y + .2 * s)], fill=hx(c))


def ic_rayo(d, x, y, s, c):
    _poli(d, [(.6, 0), (.15, .58), (.45, .58), (.32, 1), (.85, .38), (.55, .38), (.72, 0)], x, y, s, c)


def ic_llama(d, x, y, s, c):
    _poli(d, [(.5, 0), (.7, .3), (.88, .55), (.85, .8), (.65, 1), (.35, 1), (.15, .8), (.12, .55), (.3, .35), (.38, .5)], x, y, s, c)
    _poli(d, [(.5, .45), (.65, .7), (.6, .9), (.4, .9), (.35, .7)], x, y, s, "#FFE16A")


def ic_estrella(d, x, y, s, c, cola=True):
    if cola:
        for i, col in enumerate(("#FF2EC4", "#B65CFF", "#FFD24A")):
            d.line([_s(x - .9 * s), _s(y + (.75 + i * .1) * s), _s(x + .3 * s), _s(y + (.45 + i * .06) * s)],
                   fill=hx(col, 200), width=_s(s * .07))
    pts = []
    for i in range(10):
        r = .5 if i % 2 == 0 else .21
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((.5 + r * math.cos(a), .52 + r * math.sin(a)))
    _poli(d, pts, x, y, s, c)


def ic_lupa(d, x, y, s, c):
    d.ellipse([_s(x + .05 * s), _s(y + .05 * s), _s(x + .65 * s), _s(y + .65 * s)], outline=hx(c), width=_s(s * .1))
    d.line([_s(x + .58 * s), _s(y + .58 * s), _s(x + .95 * s), _s(y + .95 * s)], fill=hx(c), width=_s(s * .15))


def ic_check(d, x, y, s, c):
    d.ellipse([_s(x), _s(y), _s(x + s), _s(y + s)], outline=hx(c), width=_s(s * .09))
    d.line([_s(x + .27 * s), _s(y + .52 * s), _s(x + .44 * s), _s(y + .7 * s), _s(x + .74 * s), _s(y + .32 * s)],
           fill=hx(c), width=_s(s * .11), joint="curve")


def ic_calendario(d, x, y, s, c):
    d.rounded_rectangle([_s(x), _s(y + .12 * s), _s(x + s), _s(y + s)], radius=_s(s * .1), outline=hx(c), width=_s(s * .08))
    d.rectangle([_s(x), _s(y + .12 * s), _s(x + s), _s(y + .35 * s)], fill=hx(c))
    for i in range(3):
        for j in range(2):
            xx, yy = x + (.2 + i * .25) * s, y + (.5 + j * .22) * s
            d.rectangle([_s(xx), _s(yy), _s(xx + .12 * s), _s(yy + .1 * s)], fill=hx(c))


def ic_reloj(d, x, y, s, c):
    d.ellipse([_s(x), _s(y), _s(x + s), _s(y + s)], outline=hx(c), width=_s(s * .09))
    d.line([_s(x + .5 * s), _s(y + .5 * s), _s(x + .5 * s), _s(y + .22 * s)], fill=hx(c), width=_s(s * .09))
    d.line([_s(x + .5 * s), _s(y + .5 * s), _s(x + .72 * s), _s(y + .62 * s)], fill=hx(c), width=_s(s * .09))


def ic_balon(d, x, y, s, deporte):
    dep = (deporte or "").split("_")[0]
    if dep == "basketball":
        d.ellipse([_s(x), _s(y), _s(x + s), _s(y + s)], fill=hx("#F27A1A"))
        lw = _s(s * .05)
        d.line([_s(x + .5 * s), _s(y), _s(x + .5 * s), _s(y + s)], fill=hx("#2A1400"), width=lw)
        d.line([_s(x), _s(y + .5 * s), _s(x + s), _s(y + .5 * s)], fill=hx("#2A1400"), width=lw)
        d.arc([_s(x - .45 * s), _s(y + .05 * s), _s(x + .45 * s), _s(y + .95 * s)], -60, 60, fill=hx("#2A1400"), width=lw)
        d.arc([_s(x + .55 * s), _s(y + .05 * s), _s(x + 1.45 * s), _s(y + .95 * s)], 120, 240, fill=hx("#2A1400"), width=lw)
    elif dep == "icehockey":
        d.ellipse([_s(x), _s(y + .35 * s), _s(x + s), _s(y + .8 * s)], fill=hx("#1B1B1B"), outline=hx("#9AA6C0"), width=_s(2))
    elif dep == "americanfootball":
        d.ellipse([_s(x), _s(y + .2 * s), _s(x + s), _s(y + .8 * s)], fill=hx("#8B4A1E"))
        d.line([_s(x + .3 * s), _s(y + .5 * s), _s(x + .7 * s), _s(y + .5 * s)], fill=hx("#FFFFFF"), width=_s(s * .05))
    else:
        d.ellipse([_s(x), _s(y), _s(x + s), _s(y + s)], fill=hx("#FFFFFF"), outline=hx("#222222"), width=_s(2))
        _poli(d, [(.5, .3), (.68, .43), (.62, .64), (.38, .64), (.32, .43)], x, y, s, "#222222")


def ic_diana(d, x, y, s, c=ROJO):
    for i, col in enumerate((c, "#FFFFFF", c, "#FFFFFF")):
        k = i * .12
        d.ellipse([_s(x + k * s), _s(y + k * s), _s(x + (1 - k) * s), _s(y + (1 - k) * s)], fill=hx(col))
    d.line([_s(x + .5 * s), _s(y + .5 * s), _s(x + 1.05 * s), _s(y - .05 * s)], fill=hx("#2E3A55"), width=_s(s * .07))


def ic_monedas(d, x, y, s, c=ORO):
    for i in range(4):
        yy = y + (.62 - i * .16) * s
        d.ellipse([_s(x), _s(yy), _s(x + s), _s(yy + .32 * s)], fill=hx(c), outline=hx("#8A6A00"), width=_s(1.5))


def ic_billete(d, x, y, s):
    d.rounded_rectangle([_s(x), _s(y + .2 * s), _s(x + s * 1.2), _s(y + .8 * s)], radius=_s(s * .08), fill=hx("#2DBE60"))
    d.ellipse([_s(x + .45 * s), _s(y + .35 * s), _s(x + .75 * s), _s(y + .65 * s)], outline=hx("#E6FFE9"), width=_s(2))


def ic_llave(d, x, y, s, c=ORO):
    d.ellipse([_s(x), _s(y), _s(x + .5 * s), _s(y + .5 * s)], outline=hx(c), width=_s(s * .12))
    d.line([_s(x + .4 * s), _s(y + .4 * s), _s(x + .95 * s), _s(y + .95 * s)], fill=hx(c), width=_s(s * .12))
    d.line([_s(x + .68 * s), _s(y + .68 * s), _s(x + .82 * s), _s(y + .55 * s)], fill=hx(c), width=_s(s * .1))
    d.line([_s(x + .8 * s), _s(y + .8 * s), _s(x + .94 * s), _s(y + .67 * s)], fill=hx(c), width=_s(s * .1))


def ic_flecha_arriba(d, x, y, s, c):
    _poli(d, [(.5, 0), (1, .5), (.68, .5), (.68, 1), (.32, 1), (.32, .5), (0, .5)], x, y, s, c)


def ic_giro(d, x, y, s, c):
    w = _s(s * .1)
    d.line([_s(x), _s(y + .25 * s), _s(x + .3 * s), _s(y + .25 * s), _s(x + .7 * s), _s(y + .75 * s), _s(x + .9 * s), _s(y + .75 * s)], fill=hx(c), width=w)
    d.line([_s(x), _s(y + .75 * s), _s(x + .3 * s), _s(y + .75 * s), _s(x + .7 * s), _s(y + .25 * s), _s(x + .9 * s), _s(y + .25 * s)], fill=hx(c), width=w)
    _poli(d, [(.85, .1), (1, .25), (.85, .4)], x, y, s, c)
    _poli(d, [(.85, .6), (1, .75), (.85, .9)], x, y, s, c)


def ic_chincheta(d, x, y, s, c):
    d.ellipse([_s(x + .3 * s), _s(y), _s(x + .9 * s), _s(y + .5 * s)], fill=hx(c))
    d.line([_s(x + .5 * s), _s(y + .4 * s), _s(x + .05 * s), _s(y + .95 * s)], fill=hx(c), width=_s(s * .1))


def ic_triangulo(d, x, y, s, c):
    _poli(d, [(0, 0), (1, .5), (0, 1)], x, y, s, c)


def ic_libros(d, x, y, s):
    for i, col in enumerate(("#3DBE6A", "#E84B5F", "#3E8EF0")):
        yy = y + (.68 - i * .28) * s
        d.rounded_rectangle([_s(x + i * .04 * s), _s(yy), _s(x + (.92 + i * .04) * s), _s(yy + .26 * s)], radius=_s(3), fill=hx(col))
        d.line([_s(x + .12 * s), _s(yy + .13 * s), _s(x + .8 * s), _s(yy + .13 * s)], fill=hx("#FFFFFF", 160), width=_s(1.5))


def ic_logo(d, x, y, s):
    d.ellipse([_s(x), _s(y), _s(x + s), _s(y + s)], outline=hx(ORO), width=_s(s * .06))
    ic_trigo(d, x + .25 * s, y + .17 * s, s * .5, ORO)


ICONO_NIVEL = {"micro": ic_brote, "base": ic_trigo, "alto": ic_rayo, "elite": ic_llama}


# ---------------------------------------------------------------- construcción de la tarjeta
class Lienzo:
    def __init__(self, alto_max=3000):
        self.img = Image.new("RGBA", (_s(ANCHO), _s(alto_max)), (0, 0, 0, 0))
        self.y = M + 18

    @property
    def d(self):
        return ImageDraw.Draw(self.img)


def _encabezado(L, datos):
    d = L.d
    y = L.y
    ic_logo(d, M + 22, y, 84)
    f1 = fuente("titulo", 40)
    texto(d, (M + 124, y + 2), "REAL HARVEST", f1, "#FFFFFF")
    texto(d, (M + 124, y + 44), "RADAR ", f1, "#FFFFFF")
    texto(d, (M + 124 + ancho_txt(d, "RADAR ", f1), y + 44), datos.get("version", VERSION_TXT), f1, ORO)
    xr = ANCHO - M - 330
    d.line([_s(xr - 22), _s(y + 8), _s(xr - 34), _s(y + 84)], fill=hx("#2EA8FF"), width=_s(3))
    texto(d, (xr, y + 8), "SEÑAL +EV / ROI", fuente("titulo", 28), "#E6EEFF")
    texto(d, (xr, y + 46), "Hard Rock Bet (FL)", fuente("titulo", 26), TEXTO_SEC)
    L.y = y + 108


def _barra_nivel(L, nivel, rh_id):
    p = PALETA[nivel]
    nombre, rango = NIVELES[nivel]
    x0, x1, y0, alto = M + 22, ANCHO - M - 22, L.y, 92
    neon_rect(L.img, (x0, y0, x1, y0 + alto), 22, p["neon"], relleno=p["fondo"])
    d = L.d
    ICONO_NIVEL[nivel](d, x0 + 26, y0 + 16, 60, p["neon"])
    f = fuente("negra", 44)
    texto(d, (x0 + 104, y0 + alto / 2), nombre, f, p["texto"], "lm")
    der = f"ID {rh_id}   |   {rango}"
    texto(d, (x1 - 28, y0 + alto / 2), der, fuente("negra", 38), p["sec"], "rm")
    L.y = y0 + alto + 22


def _banda_estado(L, datos):
    cos = datos.get("modo") == "COSECHA"
    p = PALETA["cosecha" if cos else "laboratorio"]
    x0, x1, y0, alto = M + 22, ANCHO - M - 22, L.y, 82
    neon_rect(L.img, (x0, y0, x1, y0 + alto), 41, p["neon"], relleno=p["fondo"])
    d = L.d
    if cos:
        ic_estrella(d, x0 + 70, y0 + 12, 58, ORO)
        titulo = "INVERSIÓN VALIDADA (COSECHA)"
        if datos.get("doble_llave"):
            titulo = "COSECHA · DOBLE LLAVE"
        texto(d, (x0 + 150, y0 + alto / 2), titulo, fuente("negra", 36), p["texto"], "lm")
        ic_check(d, x1 - 74, y0 + 16, 50, p["texto"])
    else:
        ic_lupa(d, x0 + 34, y0 + 14, 54, p["texto"])
        texto(d, (x0 + 112, y0 + alto / 2), "EN MONITOREO · LABORATORIO", fuente("negra", 36), p["texto"], "lm")
    L.y = y0 + alto + 22


def _fila_fecha(L, datos):
    d = L.d
    y = L.y
    ic_calendario(d, M + 48, y + 4, 44, "#E6EEFF")
    f = fuente("negra", 40)
    texto(d, (M + 112, y + 26), datos.get("fecha", ""), f, "#FFFFFF", "lm")
    xs = M + 112 + ancho_txt(d, datos.get("fecha", ""), f) + 30
    d.line([_s(xs), _s(y + 4), _s(xs), _s(y + 48)], fill=hx("#5A6A8A"), width=_s(2))
    ic_reloj(d, xs + 30, y + 4, 44, "#E6EEFF")
    texto(d, (xs + 92, y + 26), datos.get("hora", ""), f, ORO, "lm")
    texto(d, (xs + 100 + ancho_txt(d, datos.get("hora", ""), f), y + 28), "(Hora Miami, ET)",
          fuente("media", 30), TEXTO_SEC, "lm")
    L.y = y + 74


def _caja_partido(L, datos):
    d = L.d
    f = fuente("negra", 36)
    lineas = envolver(d, f"{datos.get('liga', '')} · {datos.get('partido', '')}", f, ANCHO - 2 * M - 170)
    alto = 30 + 44 * len(lineas)
    x0, x1, y0 = M + 22, ANCHO - M - 22, L.y
    d.rounded_rectangle([_s(x0), _s(y0), _s(x1), _s(y0 + alto)], radius=_s(20), fill=hx(PANEL), outline=hx("#24406E"), width=_s(2))
    ic_balon(d, x0 + 26, y0 + alto / 2 - 32, 64, datos.get("deporte", ""))
    for i, l in enumerate(lineas):
        texto(d, (x0 + 116, y0 + 16 + 44 * i), l, f, "#FFFFFF")
    L.y = y0 + alto + 18


def _caja_pick(L, datos, p_nivel):
    d = L.d
    x0, x1, y0, alto = M + 22, ANCHO - M - 22, L.y, 96
    d.rounded_rectangle([_s(x0), _s(y0), _s(x1), _s(y0 + alto)], radius=_s(20), fill=hx(PANEL), outline=hx("#24406E"), width=_s(2))
    ic_diana(d, x0 + 24, y0 + 18, 60)
    xi = x0 + 112
    neon_rect(L.img, (xi, y0 + 10, x1 - 12, y0 + alto - 10), 18, p_nivel["neon"], grosor=2, brillo=8, relleno=p_nivel["fondo"])
    d = L.d
    casa = datos.get("casa", "Hard Rock Bet")
    f_pick = fuente("negra", 40)
    pick = f"{datos.get('seleccion', '')} @ {datos.get('cuota_am', '')}"
    f_casa = fuente("negra", 30)
    ancho_casa = ancho_txt(d, casa, f_casa) + 40
    max_pick = (x1 - 12 - ancho_casa - 70) - (xi + 26)
    while ancho_txt(d, pick, f_pick) > max_pick and f_pick.size > 24 * S:
        f_pick = fuente("negra", int(f_pick.size / S) - 2)
    texto(d, (xi + 26, y0 + alto / 2), pick, f_pick, "#FFFFFF", "lm")
    cx1 = x1 - 26
    cx0 = cx1 - ancho_casa
    d.rounded_rectangle([_s(cx0), _s(y0 + 22), _s(cx1), _s(y0 + alto - 22)], radius=_s(14), fill=hx("#0F3D22"),
                        outline=hx(p_nivel["neon"], 180), width=_s(2))
    texto(d, ((cx0 + cx1) / 2, y0 + alto / 2), casa, f_casa, "#EFFFF4", "mm")
    texto(d, (cx0 - 20, y0 + alto / 2), "en", fuente("media", 30), TEXTO_SEC, "rm")
    L.y = y0 + alto + 18


def _caja_monto(L, datos):
    cos = datos.get("modo") == "COSECHA"
    p = PALETA["base"] if cos else PALETA["laboratorio"]
    x0, x1, y0, alto = M + 22, ANCHO - M - 22, L.y, 92
    neon_rect(L.img, (x0, y0, x1, y0 + alto), 22, p["neon"], grosor=3, brillo=10, relleno="#141A10" if cos else "#0D1F36")
    d = L.d
    ic_monedas(d, x0 + 30, y0 + 10, 62, ORO if cos else "#7FA8D8")
    usd = float(datos.get("invertir_usd") or 0)
    pct = float(datos.get("invertir_pct") or 0)
    monto = f"Invertir ${usd:,.2f}" + (f" · {pct:.2%}" if cos and pct else "")
    estado = "COSECHA ACTIVA" if cos else (datos.get("estado_operativo") or "SOLO OBSERVACIÓN")
    disponible = (x1 - 24) - (x0 + 116)
    tam = 38
    while tam > 24:
        fm, fe = fuente("negra", tam), fuente("negra", tam - 4)
        total = ancho_txt(d, monto, fm) + 50 + (76 if cos else 0) + ancho_txt(d, estado, fe)
        if total <= disponible:
            break
        tam -= 2
    fm, fe = fuente("negra", tam), fuente("negra", tam - 4)
    texto(d, (x0 + 116, y0 + alto / 2), monto, fm, "#FFFFFF", "lm")
    xm = x0 + 116 + ancho_txt(d, monto, fm) + 24
    d.line([_s(xm), _s(y0 + 20), _s(xm), _s(y0 + alto - 20)], fill=hx("#6A6A6A"), width=_s(2))
    if cos:
        ic_billete(d, xm + 20, y0 + 18, 50)
        texto(d, (xm + 90, y0 + alto / 2), estado, fe, ORO, "lm")
    else:
        texto(d, (xm + 24, y0 + alto / 2), estado, fe, PALETA["laboratorio"]["sec"], "lm")
    L.y = y0 + alto + 22


def _panel_tecnico(L, datos, p_nivel):
    """Bloques 7 a 13 dentro del panel técnico (altura según contenido)."""
    x0, x1 = M + 22, ANCHO - M - 22
    y_ini = L.y
    capa = Lienzo(2000)                          # se dibuja aparte para medir la altura real
    capa.y = 0
    d = capa.d
    fx = x0 + 30
    max_w = x1 - fx - 34
    f_b, f_n = fuente("media", 27), fuente("normal", 27)
    alto_l = 37
    y = 22

    def bullet(etq, valor, color_valor=TEXTO):
        nonlocal y
        d.ellipse([_s(fx), _s(y + 9), _s(fx + 16), _s(y + 25)], fill=hx(p_nivel["neon"]))
        ancho_e = ancho_txt(d, etq + " ", f_b)
        primera = envolver(d, valor, f_n, max_w - 30 - ancho_e)
        texto(d, (fx + 30, y), etq, f_b, "#FFFFFF")
        texto(d, (fx + 30 + ancho_e, y), primera[0] if primera else "", f_n, color_valor)
        resto = " ".join(primera[1:])
        y += alto_l
        if resto:
            for l in envolver(d, resto, f_n, max_w - 30):
                texto(d, (fx + 30, y), l, f_n, TEXTO_SEC)
                y += alto_l

    def separador():
        nonlocal y
        y += 8
        d.line([_s(fx), _s(y), _s(x1 - 30), _s(y)], fill=hx("#2B4470"), width=_s(2))
        y += 16

    def seccion(icono, titulo, cuerpo, color_t="#FFFFFF", color_c=TEXTO):
        nonlocal y
        icono(d, fx, y + 2, 34)
        ancho_t = ancho_txt(d, titulo + " ", f_b) if titulo else 0
        lineas = envolver(d, cuerpo, f_n, max_w - 54 - ancho_t)
        texto(d, (fx + 54, y), titulo, f_b, color_t)
        texto(d, (fx + 54 + ancho_t, y), lineas[0] if lineas else "", f_n, color_c)
        y += alto_l
        resto = " ".join(lineas[1:])
        if resto:
            for l in envolver(d, resto, f_n, max_w - 54):
                texto(d, (fx + 54, y), l, f_n, color_c)
                y += alto_l

    # (7) Ejecución, probabilidades y ROI
    bullet("Ejecución:", datos.get("ejecucion", ""))
    bullet("Probabilidades:", datos.get("probabilidades", ""))
    bullet("ROI real estimado:", datos.get("roi_txt", ""), p_nivel["neon"])
    # (8) Kelly y stakes
    bullet("Stake guía:", datos.get("stake_guia", ""))
    bullet("Stake calibrado:", datos.get("stake_calibrado", ""))
    # (9) Motivo
    bullet("Motivo:", datos.get("motivo", ""))
    # (10) Alt-Line
    alt = float(datos.get("alt_delta") or 0)
    if alt > 0:
        separador()
        seccion(lambda dd, xx, yy, ss: ic_triangulo(dd, xx + 4, yy + 2, ss - 4, VERDE),
                f"Alt-Line Pricing (Δ{alt:.2f} pts):",
                "Hard Rock rezagado frente a la línea real " + f"(Kelly ajustado a {datos.get('alt_kelly', '0.70x')}).")
    # (11) Biblioteca
    separador()
    bib = datos.get("biblioteca") or {}
    titulo_b = f"Biblioteca ({datos.get('liga', '')} + generales)" + (" dice NO:" if bib.get("dice_no") else ":")
    seccion(lambda dd, xx, yy, ss: ic_libros(dd, xx, yy, ss), titulo_b, bib.get("texto", ""),
            ROJO if bib.get("dice_no") else "#FFFFFF")
    # (12) Capa A
    separador()
    seccion(lambda dd, xx, yy, ss: ic_diana(dd, xx, yy, ss, "#E84B5F"), "Capa A:", datos.get("capa_a") or "sin datos")
    for n in datos.get("notas") or []:
        separador()
        seccion(lambda dd, xx, yy, ss: dd.ellipse([_s(xx + 8), _s(yy + 8), _s(xx + 26), _s(yy + 26)], fill=hx(TEXTO_SEC)),
                "", n, color_c=TEXTO_SEC)
    y += 14
    # (13) Llave 2
    l2 = datos.get("llave2") or {}
    l2_y0 = y
    y += 20
    fk = fuente("negra", 30)
    ic_llave(d, fx + 4, y, 42)
    titulo = "Llave 2:"
    estado = l2.get("estado", "analizando")
    if estado == "analizando":
        cuerpo = ["analizando el contexto del partido…"]
    elif estado == "no_consultada":
        cuerpo = [l2.get("motivo") or "no se consultó en esta señal."]
    else:
        conteo = (f"{l2.get('veredicto', '')} · confianza {l2.get('confianza', '')} · {l2.get('n_fuente', 0)}/19 fuentes · "
                  f"{l2.get('a_favor', 0)} a favor · {l2.get('en_contra', 0)} en contra · {l2.get('neutrales', 0)} neutrales")
        if l2.get("veredicto") == "SIN COBERTURA":
            conteo = "SIN COBERTURA · 0/19 variables con fuente"
        hall = []
        for h in l2.get("hallazgos") or []:
            if isinstance(h, dict):
                hall.append(("🟢 " if h.get("signo") == "+" else "🔴 ") + str(h.get("texto", "")))
            else:
                hall.append(str(h))
        cuerpo = [conteo] + ([l2["resumen"]] if l2.get("resumen") else []) + hall
        if l2.get("submercado"):
            cuerpo.append(f"Submercado a vigilar: {l2['submercado']}")
    texto(d, (fx + 60, y + 4), titulo, fk, ORO)
    yy = y + 4
    primero = True
    for bloque in cuerpo:
        color = "#FFFFFF" if primero else TEXTO
        if bloque.startswith("🔴") or bloque.startswith("🟢"):
            color = ROJO if bloque.startswith("🔴") else VERDE
            bloque = bloque[1:].strip()
        sangria = fx + 60 + (ancho_txt(d, titulo + " ", fk) if primero else 0)
        lineas = envolver(d, bloque, f_n if not primero else fuente("media", 27), x1 - 40 - sangria)
        for i, l in enumerate(lineas):
            texto(d, (sangria if i == 0 else fx + 60, yy + (2 if primero else 0)), l, fuente("media", 27) if primero else f_n, color)
            yy += alto_l
            if i == 0 and primero and len(lineas) > 1:
                rest = envolver(d, " ".join(lineas[1:]), fuente("media", 27), x1 - 40 - (fx + 60))
                for r in rest:
                    texto(d, (fx + 60, yy), r, fuente("media", 27), color)
                    yy += alto_l
                break
        primero = False
    y = max(yy, y + 50) + 18
    l2_y1 = y
    y += 22
    alto_panel = y
    # Panel y caja dorada de la Llave 2, dibujados en la tarjeta con la altura real
    principal = L.img
    neon_rect(principal, (x0, y_ini, x1, y_ini + alto_panel), 22, "#2B4D86", grosor=2, brillo=6, relleno="#0A1428")
    neon_rect(principal, (x0 + 14, y_ini + l2_y0, x1 - 14, y_ini + l2_y1), 20, ORO, grosor=3, brillo=10, relleno="#1A1606")
    recorte = capa.img.crop((0, 0, capa.img.width, _s(alto_panel)))
    principal.alpha_composite(recorte, (0, _s(y_ini)))
    L.y = y_ini + alto_panel + 22


def _insignias(L, datos):
    ins = [i for i in (datos.get("insignias") or []) if i.get("tipo") in ("subio", "giro", "correlacion")]
    if not ins:
        return
    d = L.d
    x, y = M + 22, L.y
    texto(d, (x, y), "INSIGNIAS ACTIVAS", fuente("negra", 24), TEXTO_SEC)
    y += 40
    nombres = {"subio": ("SUBIÓ POR ALT", ic_flecha_arriba), "giro": ("GIRO", ic_giro), "correlacion": ("CORRELACIÓN", ic_chincheta)}
    for i in ins:
        p = PALETA[i["tipo"]]
        nombre, icono = nombres[i["tipo"]]
        f = fuente("negra", 30)
        w = ancho_txt(d, nombre, f) + 110
        neon_rect(L.img, (x, y, x + w, y + 64), 32, p["neon"], grosor=3, brillo=10, relleno=p["fondo"])
        d = L.d
        icono(d, x + 24, y + 14, 36, p.get("acento", p["neon"]) if i["tipo"] == "subio" else p["neon"])
        texto(d, (x + 74, y + 32), nombre, f, p["texto"], "lm")
        detalle = limpiar(i.get("detalle", "")).strip()
        if detalle.upper().startswith(nombre + ":"):
            detalle = detalle[len(nombre) + 1:].strip()
        detalle = detalle[:1].upper() + detalle[1:]
        det = envolver(d, detalle, fuente("normal", 26), ANCHO - 2 * M - 44 - w - 26)
        for k, l in enumerate(det[:3]):
            texto(d, (x + w + 24, y + 6 + k * 32 + (16 if len(det) == 1 else 0)), l, fuente("normal", 26), p["sec"])
        y += max(64, 32 * min(3, len(det)) + 8) + 18
    L.y = y + 4


def renderizar(datos: dict) -> bytes:
    """Devuelve la tarjeta PNG (bytes). La altura se ajusta sola al contenido."""
    nivel = datos.get("nivel") if datos.get("nivel") in NIVELES else "micro"
    p_nivel = PALETA[nivel]
    L = Lienzo()
    _encabezado(L, datos)
    _barra_nivel(L, nivel, datos.get("rh_id", "#—"))          # (1)
    _banda_estado(L, datos)                                    # (2)
    _fila_fecha(L, datos)                                      # (3)
    _caja_partido(L, datos)                                    # (4)
    _caja_pick(L, datos, p_nivel)                              # (5)
    _caja_monto(L, datos)                                      # (6)
    _panel_tecnico(L, datos, p_nivel)                          # (7)–(13)
    _insignias(L, datos)                                       # (14)
    alto = int(L.y + M + 10)
    # Fondo oscuro futurista con degradado y borde exterior neón del nivel
    fondo = Image.new("RGBA", (_s(ANCHO), _s(alto)), hx(FONDO_TARJETA[0]))
    grad = ImageDraw.Draw(fondo)
    c0, c1 = hx(FONDO_TARJETA[0]), hx(FONDO_TARJETA[1])
    for yy in range(0, _s(alto), 4):
        t = yy / max(1, _s(alto))
        col = tuple(int(c0[k] + (c1[k] - c0[k]) * math.sin(t * math.pi)) for k in range(3)) + (255,)
        grad.rectangle([0, yy, _s(ANCHO), yy + 4], fill=col)
    neon_rect(fondo, (M - 14, M - 14, ANCHO - M + 14, alto - M + 14), 34, p_nivel["neon"], grosor=4, brillo=22)
    fondo.alpha_composite(L.img.crop((0, 0, _s(ANCHO), _s(alto))))
    final = fondo.convert("RGB").resize((ANCHO, alto), Image.LANCZOS)
    buf = io.BytesIO()
    final.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def caption(datos: dict) -> str:
    """Caption corto de 2 líneas (texto buscable en Telegram)."""
    cos = datos.get("modo") == "COSECHA"
    l1 = (f"{datos.get('rh_id', '')} · {datos.get('liga', '')} · {datos.get('seleccion', '')} @ "
          f"{datos.get('cuota_am', '')} · ROI {datos.get('roi_corto', '')}")
    if cos:
        l2 = f"💵 COSECHA · Invertir ${float(datos.get('invertir_usd') or 0):,.2f} · {datos.get('partido', '')}"
    else:
        l2 = f"🔍 LABORATORIO · {datos.get('partido', '')}"
    return f"{l1}\n{l2}"[:1000]
