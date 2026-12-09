"""
tarjeta.py · Real Harvest Radar V3.9.5 ÉLITE · Guía Maestra de Identidad Visual V1.0 (idea de Sandy)
-----------------------------------------------------------------------------------------------------
Convierte cada señal del radar en una tarjeta PNG para Telegram.
· Paleta oficial HEX de la Guía Maestra (fondo · borde neón · texto principal · texto secundario).
· 14 bloques en orden fijo, en formato horizontal de dos columnas (izquierda 1–9 · derecha 10–14) para que
  Telegram la muestre a todo lo ancho · altura elástica: crece hasta mostrar el 100% de las variables.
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
ANCHO = 1800              # tarjeta horizontal: llena el globo de Telegram a lo ancho
M = 22                    # margen exterior (borde neón pegado al marco)
COL_IZQ = 860             # ancho de la columna izquierda (bloques 1–9)
GUTTER = 26               # separación entre columnas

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


def ic_actualizar(d, x, y, s, c):
    """Dos flechas en círculo: actualización de una señal ya registrada."""
    w = _s(s * .1)
    d.arc([_s(x + .08 * s), _s(y + .08 * s), _s(x + .92 * s), _s(y + .92 * s)], 200, 340, fill=hx(c), width=w)
    d.arc([_s(x + .08 * s), _s(y + .08 * s), _s(x + .92 * s), _s(y + .92 * s)], 20, 160, fill=hx(c), width=w)
    _poli(d, [(.78, .12), (.98, .3), (.72, .36)], x, y, s, c)
    _poli(d, [(.22, .88), (.02, .7), (.28, .64)], x, y, s, c)


def ic_logo(d, x, y, s):
    d.ellipse([_s(x), _s(y), _s(x + s), _s(y + s)], outline=hx(ORO), width=_s(s * .06))
    ic_trigo(d, x + .25 * s, y + .17 * s, s * .5, ORO)


ICONO_NIVEL = {"micro": ic_brote, "base": ic_trigo, "alto": ic_rayo, "elite": ic_llama}


# ---------------------------------------------------------------- construcción de la tarjeta (horizontal)
class Lienzo:
    def __init__(self, alto_max=1800):
        self.img = Image.new("RGBA", (_s(ANCHO), _s(alto_max)), (0, 0, 0, 0))
        self.y = M + 16
        self.x0, self.x1 = M + 18, ANCHO - M - 18

    @property
    def d(self):
        return ImageDraw.Draw(self.img)


def _encabezado(L, datos):
    d = L.d
    y = L.y
    ic_logo(d, L.x0 + 4, y, 84)
    f1 = fuente("titulo", 44)
    texto(d, (L.x0 + 108, y + 18), "REAL HARVEST RADAR ", f1, "#FFFFFF")
    texto(d, (L.x0 + 108 + ancho_txt(d, "REAL HARVEST RADAR ", f1), y + 18), datos.get("version", VERSION_TXT), f1, ORO)
    f2 = fuente("titulo", 32)
    der = "SEÑAL +EV / ROI  ·  Hard Rock Bet (FL)"
    xr = L.x1 - 10 - ancho_txt(d, der, f2)
    d.line([_s(xr - 24), _s(y + 10), _s(xr - 36), _s(y + 76)], fill=hx("#2EA8FF"), width=_s(3))
    texto(d, (xr, y + 26), der, f2, "#E6EEFF")
    L.y = y + 104


def _barra_nivel(L, nivel, rh_id):
    p = PALETA[nivel]
    nombre, rango = NIVELES[nivel]
    x0, x1, y0, alto = L.x0, L.x1, L.y, 92
    neon_rect(L.img, (x0, y0, x1, y0 + alto), 22, p["neon"], relleno=p["fondo"])
    d = L.d
    ICONO_NIVEL[nivel](d, x0 + 24, y0 + 16, 60, p["neon"])
    f = fuente("negra", 44)
    texto(d, (x0 + 100, y0 + alto / 2), nombre, f, p["texto"], "lm")
    der = f"ID {rh_id}  |  {rango}"
    tam = 38
    while tam > 24 and ancho_txt(d, der, fuente("negra", tam)) > (x1 - x0) - 130 - ancho_txt(d, nombre, f):
        tam -= 2
    texto(d, (x1 - 24, y0 + alto / 2), der, fuente("negra", tam), p["sec"], "rm")
    L.y = y0 + alto + 20


def _banda_estado(L, datos):
    cos = datos.get("modo") == "COSECHA"
    p = PALETA["cosecha" if cos else "laboratorio"]
    x0, x1, y0, alto = L.x0, L.x1, L.y, 82
    neon_rect(L.img, (x0, y0, x1, y0 + alto), 41, p["neon"], relleno=p["fondo"])
    d = L.d
    act = datos.get("actualizacion")
    if act:
        # V3.9.5: la señal ya quedó registrada en su primera tarjeta; esta solo informa el cambio
        ic_actualizar(d, x0 + 30, y0 + 14, 54, p["texto"])
        titulo = f"ACTUALIZACIÓN DE {act.get('id', '')} · YA REGISTRADA"
        tam = 34
        while tam > 22 and ancho_txt(d, titulo, fuente("negra", tam)) > (x1 - x0) - 130:
            tam -= 2
        texto(d, (x0 + 104, y0 + alto / 2), titulo, fuente("negra", tam), p["texto"], "lm")
    elif cos:
        ic_estrella(d, x0 + 66, y0 + 12, 56, ORO)
        titulo = "COSECHA · DOBLE LLAVE" if datos.get("doble_llave") else "INVERSIÓN VALIDADA (COSECHA)"
        tam = 36
        while tam > 24 and ancho_txt(d, titulo, fuente("negra", tam)) > (x1 - x0) - 220:
            tam -= 2
        texto(d, (x0 + 140, y0 + alto / 2), titulo, fuente("negra", tam), p["texto"], "lm")
        ic_check(d, x1 - 70, y0 + 16, 50, p["texto"])
    else:
        ic_lupa(d, x0 + 32, y0 + 14, 54, p["texto"])
        texto(d, (x0 + 108, y0 + alto / 2), "EN MONITOREO · LABORATORIO", fuente("negra", 34), p["texto"], "lm")
    L.y = y0 + alto + 18


def _fila_fecha(L, datos):
    d = L.d
    y = L.y
    ic_calendario(d, L.x0 + 22, y + 4, 44, "#E6EEFF")
    f = fuente("negra", 40)
    texto(d, (L.x0 + 84, y + 26), datos.get("fecha", ""), f, "#FFFFFF", "lm")
    xs = L.x0 + 84 + ancho_txt(d, datos.get("fecha", ""), f) + 28
    d.line([_s(xs), _s(y + 4), _s(xs), _s(y + 48)], fill=hx("#5A6A8A"), width=_s(2))
    ic_reloj(d, xs + 26, y + 4, 44, "#E6EEFF")
    texto(d, (xs + 86, y + 26), datos.get("hora", ""), f, ORO, "lm")
    texto(d, (xs + 96 + ancho_txt(d, datos.get("hora", ""), f), y + 28), "(Hora Miami, ET)",
          fuente("media", 28), TEXTO_SEC, "lm")
    L.y = y + 70


def _caja_partido(L, datos):
    d = L.d
    f = fuente("negra", 34)
    x0, x1, y0 = L.x0, L.x1, L.y
    lineas = envolver(d, f"{datos.get('liga', '')} · {datos.get('partido', '')}", f, (x1 - x0) - 140)
    alto = 28 + 42 * len(lineas)
    d.rounded_rectangle([_s(x0), _s(y0), _s(x1), _s(y0 + alto)], radius=_s(20), fill=hx(PANEL), outline=hx("#24406E"), width=_s(2))
    ic_balon(d, x0 + 24, y0 + alto / 2 - 30, 60, datos.get("deporte", ""))
    for i, l in enumerate(lineas):
        texto(d, (x0 + 106, y0 + 14 + 42 * i), l, f, "#FFFFFF")
    L.y = y0 + alto + 16


def _caja_pick(L, datos, p_nivel):
    d = L.d
    x0, x1, y0, alto = L.x0, L.x1, L.y, 96
    d.rounded_rectangle([_s(x0), _s(y0), _s(x1), _s(y0 + alto)], radius=_s(20), fill=hx(PANEL), outline=hx("#24406E"), width=_s(2))
    ic_diana(d, x0 + 22, y0 + 18, 60)
    xi = x0 + 104
    neon_rect(L.img, (xi, y0 + 10, x1 - 12, y0 + alto - 10), 18, p_nivel["neon"], grosor=2, brillo=8, relleno=p_nivel["fondo"])
    d = L.d
    casa = datos.get("casa", "Hard Rock Bet")
    f_casa = fuente("negra", 28)
    ancho_casa = ancho_txt(d, casa, f_casa) + 36
    pick = f"{datos.get('seleccion', '')} @ {datos.get('cuota_am', '')}"
    max_pick = (x1 - 12 - ancho_casa - 66) - (xi + 22)
    tam = 40
    while tam > 22 and ancho_txt(d, pick, fuente("negra", tam)) > max_pick:
        tam -= 2
    texto(d, (xi + 22, y0 + alto / 2), pick, fuente("negra", tam), "#FFFFFF", "lm")
    cx1 = x1 - 24
    cx0 = cx1 - ancho_casa
    d.rounded_rectangle([_s(cx0), _s(y0 + 22), _s(cx1), _s(y0 + alto - 22)], radius=_s(14), fill=hx("#0F3D22"),
                        outline=hx(p_nivel["neon"], 180), width=_s(2))
    texto(d, ((cx0 + cx1) / 2, y0 + alto / 2), casa, f_casa, "#EFFFF4", "mm")
    texto(d, (cx0 - 16, y0 + alto / 2), "en", fuente("media", 28), TEXTO_SEC, "rm")
    L.y = y0 + alto + 16


def _caja_monto(L, datos):
    cos = datos.get("modo") == "COSECHA" and not datos.get("actualizacion")
    p = PALETA["base"] if cos else PALETA["laboratorio"]
    x0, x1, y0, alto = L.x0, L.x1, L.y, 92
    neon_rect(L.img, (x0, y0, x1, y0 + alto), 22, p["neon"], grosor=3, brillo=10, relleno="#141A10" if cos else "#0D1F36")
    d = L.d
    ic_monedas(d, x0 + 26, y0 + 10, 62, ORO if cos else "#7FA8D8")
    usd = float(datos.get("invertir_usd") or 0) if cos else 0.0
    pct = float(datos.get("invertir_pct") or 0) if cos else 0.0
    monto = f"Invertir ${usd:,.2f}" + (f" · {pct:.2%}" if cos and pct else "")
    if datos.get("actualizacion"):
        monto = "Invertir $0"
        estado = "NO SUMES OTRA ENTRADA"
    else:
        estado = "COSECHA ACTIVA" if cos else (datos.get("estado_operativo") or "SOLO OBSERVACIÓN")
    disponible = (x1 - 22) - (x0 + 108)
    tam = 38
    while tam > 22:
        fm, fe = fuente("negra", tam), fuente("negra", tam - 4)
        if ancho_txt(d, monto, fm) + 48 + (72 if cos else 0) + ancho_txt(d, estado, fe) <= disponible:
            break
        tam -= 2
    fm, fe = fuente("negra", tam), fuente("negra", tam - 4)
    texto(d, (x0 + 108, y0 + alto / 2), monto, fm, "#FFFFFF", "lm")
    xm = x0 + 108 + ancho_txt(d, monto, fm) + 22
    d.line([_s(xm), _s(y0 + 20), _s(xm), _s(y0 + alto - 20)], fill=hx("#6A6A6A"), width=_s(2))
    if cos:
        ic_billete(d, xm + 18, y0 + 18, 48)
        texto(d, (xm + 84, y0 + alto / 2), estado, fe, ORO, "lm")
    else:
        texto(d, (xm + 22, y0 + alto / 2), estado, fe, PALETA["laboratorio"]["sec"], "lm")
    L.y = y0 + alto + 18


class _Panel:
    """Dibuja un panel técnico con altura según su contenido (dentro de una columna)."""

    def __init__(self, x0, x1, p_nivel):
        self.x0, self.x1, self.p = x0, x1, p_nivel
        self.capa = Lienzo(1600)
        self.d = self.capa.d
        self.fx = x0 + 26
        self.max_w = x1 - self.fx - 28
        self.f_b, self.f_n = fuente("media", 27), fuente("normal", 27)
        self.al = 37
        self.y = 20
        self.cajas_oro = []

    def bullet(self, etq, valor, color_valor=TEXTO):
        d, fx = self.d, self.fx
        d.ellipse([_s(fx), _s(self.y + 9), _s(fx + 16), _s(self.y + 25)], fill=hx(self.p["neon"]))
        ancho_e = ancho_txt(d, etq + " ", self.f_b)
        lineas = envolver(d, valor, self.f_n, self.max_w - 28 - ancho_e)
        texto(d, (fx + 28, self.y), etq, self.f_b, "#FFFFFF")
        texto(d, (fx + 28 + ancho_e, self.y), lineas[0] if lineas else "", self.f_n, color_valor)
        self.y += self.al
        resto = " ".join(lineas[1:])
        if resto:
            for l in envolver(d, resto, self.f_n, self.max_w - 28):
                texto(d, (fx + 28, self.y), l, self.f_n, TEXTO_SEC)
                self.y += self.al

    def separador(self):
        self.y += 8
        self.d.line([_s(self.fx), _s(self.y), _s(self.x1 - 26), _s(self.y)], fill=hx("#2B4470"), width=_s(2))
        self.y += 16

    def seccion(self, icono, titulo, cuerpo, color_t="#FFFFFF", color_c=TEXTO):
        d, fx = self.d, self.fx
        icono(d, fx, self.y + 2, 34)
        ancho_t = ancho_txt(d, titulo + " ", self.f_b) if titulo else 0
        lineas = envolver(d, cuerpo, self.f_n, self.max_w - 52 - ancho_t)
        texto(d, (fx + 52, self.y), titulo, self.f_b, color_t)
        texto(d, (fx + 52 + ancho_t, self.y), lineas[0] if lineas else "", self.f_n, color_c)
        self.y += self.al
        resto = " ".join(lineas[1:])
        if resto:
            for l in envolver(d, resto, self.f_n, self.max_w - 52):
                texto(d, (fx + 52, self.y), l, self.f_n, color_c)
                self.y += self.al

    def llave2(self, l2):
        d, fx = self.d, self.fx
        self.y += 6
        y0 = self.y
        self.y += 18
        fk = fuente("negra", 30)
        ic_llave(d, fx + 2, self.y, 42)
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
        texto(d, (fx + 58, self.y + 4), titulo, fk, ORO)
        yy = self.y + 4
        f_m = fuente("media", 27)
        for n, bloque in enumerate(cuerpo):
            color = "#FFFFFF" if n == 0 else TEXTO
            if bloque.startswith("🔴") or bloque.startswith("🟢"):
                color = ROJO if bloque.startswith("🔴") else VERDE
                bloque = bloque[1:].strip()
            fnt = f_m if n == 0 else self.f_n
            sangria = fx + 58 + (ancho_txt(d, titulo + " ", fk) if n == 0 else 0)
            primera = envolver(d, bloque, fnt, self.x1 - 36 - sangria)
            texto(d, (sangria, yy + (2 if n == 0 else 0)), primera[0] if primera else "", fnt, color)
            yy += self.al
            resto = " ".join(primera[1:])
            if resto:
                for r in envolver(d, resto, fnt, self.x1 - 36 - (fx + 58)):
                    texto(d, (fx + 58, yy), r, fnt, color)
                    yy += self.al
        self.y = max(yy, self.y + 50) + 16
        self.cajas_oro.append((y0, self.y))
        self.y += 4

    def pegar(self, L, y_ini):
        alto = self.y + 18
        neon_rect(L.img, (self.x0, y_ini, self.x1, y_ini + alto), 22, "#2B4D86", grosor=2, brillo=6, relleno="#0A1428")
        for a, b in self.cajas_oro:
            neon_rect(L.img, (self.x0 + 12, y_ini + a, self.x1 - 12, y_ini + b), 20, ORO, grosor=3, brillo=10, relleno="#1A1606")
        L.img.alpha_composite(self.capa.img.crop((0, 0, self.capa.img.width, _s(alto))), (0, _s(y_ini)))
        return y_ini + alto


def _insignias(L, datos, x0, x1, y):
    ins = [i for i in (datos.get("insignias") or []) if i.get("tipo") in ("subio", "giro", "correlacion")]
    if not ins:
        return y
    d = L.d
    texto(d, (x0 + 4, y), "INSIGNIAS ACTIVAS", fuente("negra", 24), TEXTO_SEC)
    y += 38
    nombres = {"subio": ("SUBIÓ POR ALT", ic_flecha_arriba), "giro": ("GIRO", ic_giro), "correlacion": ("CORRELACIÓN", ic_chincheta)}
    for i in ins:
        p = PALETA[i["tipo"]]
        nombre, icono = nombres[i["tipo"]]
        f = fuente("negra", 30)
        w = ancho_txt(d, nombre, f) + 106
        neon_rect(L.img, (x0, y, x0 + w, y + 64), 32, p["neon"], grosor=3, brillo=10, relleno=p["fondo"])
        d = L.d
        icono(d, x0 + 22, y + 14, 36, p.get("acento", p["neon"]) if i["tipo"] == "subio" else p["neon"])
        texto(d, (x0 + 70, y + 32), nombre, f, p["texto"], "lm")
        detalle = limpiar(i.get("detalle", "")).strip()
        if detalle.upper().startswith(nombre + ":"):
            detalle = detalle[len(nombre) + 1:].strip()
        detalle = detalle[:1].upper() + detalle[1:]
        det = envolver(d, detalle, fuente("normal", 26), (x1 - x0) - w - 26)
        for k, l in enumerate(det[:3]):
            texto(d, (x0 + w + 22, y + 6 + k * 32 + (16 if len(det) == 1 else 0)), l, fuente("normal", 26), p["sec"])
        y += max(64, 32 * min(3, len(det)) + 8) + 16
    return y


def renderizar(datos: dict) -> bytes:
    """Tarjeta PNG horizontal (bytes). Columna izquierda: bloques 1–9 · derecha: 10–14. La altura se ajusta sola."""
    nivel = datos.get("nivel") if datos.get("nivel") in NIVELES else "micro"
    p_nivel = PALETA[nivel]
    L = Lienzo()
    _encabezado(L, datos)
    y_cols = L.y
    izq0, izq1 = L.x0, L.x0 + COL_IZQ
    der0, der1 = izq1 + GUTTER, L.x1

    # ----- Columna izquierda: (1) a (9)
    L.x0, L.x1 = izq0, izq1
    _barra_nivel(L, nivel, datos.get("rh_id", "#—"))          # (1)
    _banda_estado(L, datos)                                    # (2)
    _fila_fecha(L, datos)                                      # (3)
    _caja_partido(L, datos)                                    # (4)
    _caja_pick(L, datos, p_nivel)                              # (5)
    _caja_monto(L, datos)                                      # (6)
    pi = _Panel(izq0, izq1, p_nivel)
    act = datos.get("actualizacion")
    if act:
        pi.bullet("Qué cambió:", act.get("cambios") or "mejoró la señal", ORO)
    pi.bullet("Ejecución:", datos.get("ejecucion", ""))                       # (7)
    pi.bullet("Probabilidades:", datos.get("probabilidades", ""))
    pi.bullet("ROI real estimado:", datos.get("roi_txt", ""), p_nivel["neon"])
    pi.bullet("Stake guía:", datos.get("stake_guia", ""))                     # (8)
    pi.bullet("Stake calibrado:", datos.get("stake_calibrado", ""))
    pi.bullet("Motivo:", datos.get("motivo", ""))                             # (9)
    y_izq = pi.pegar(L, L.y)

    # ----- Columna derecha: (10) a (14)
    pd = _Panel(der0, der1, p_nivel)
    alt = float(datos.get("alt_delta") or 0)
    if alt > 0:                                                                # (10)
        pd.seccion(lambda dd, xx, yy, ss: ic_triangulo(dd, xx + 4, yy + 2, ss - 4, VERDE),
                   f"Alt-Line Pricing (Δ{alt:.2f} pts):",
                   f"Hard Rock rezagado frente a la línea real (Kelly ajustado a {datos.get('alt_kelly', '0.70x')}).")
        pd.separador()
    bib = datos.get("biblioteca") or {}                                        # (11)
    titulo_b = f"Biblioteca ({datos.get('liga', '')} + generales)" + (" dice NO:" if bib.get("dice_no") else ":")
    pd.seccion(lambda dd, xx, yy, ss: ic_libros(dd, xx, yy, ss), titulo_b, bib.get("texto", ""),
               ROJO if bib.get("dice_no") else "#FFFFFF")
    pd.separador()
    pd.seccion(lambda dd, xx, yy, ss: ic_diana(dd, xx, yy, ss, "#E84B5F"), "Capa A:", datos.get("capa_a") or "sin datos")  # (12)
    for n in datos.get("notas") or []:
        pd.separador()
        pd.seccion(lambda dd, xx, yy, ss: dd.ellipse([_s(xx + 8), _s(yy + 8), _s(xx + 26), _s(yy + 26)], fill=hx(TEXTO_SEC)),
                   "", n, color_c=TEXTO_SEC)
    pd.y += 10
    pd.llave2(datos.get("llave2") or {})                                       # (13)
    y_der = pd.pegar(L, y_cols)
    y_der = _insignias(L, datos, der0, der1, y_der + 20)                      # (14)

    alto = int(max(y_izq, y_der) + M + 18)
    fondo = Image.new("RGBA", (_s(ANCHO), _s(alto)), hx(FONDO_TARJETA[0]))
    grad = ImageDraw.Draw(fondo)
    c0, c1 = hx(FONDO_TARJETA[0]), hx(FONDO_TARJETA[1])
    for yy in range(0, _s(alto), 4):
        t = yy / max(1, _s(alto))
        col = tuple(int(c0[k] + (c1[k] - c0[k]) * math.sin(t * math.pi)) for k in range(3)) + (255,)
        grad.rectangle([0, yy, _s(ANCHO), yy + 4], fill=col)
    neon_rect(fondo, (M - 10, M - 10, ANCHO - M + 10, alto - M + 10), 32, p_nivel["neon"], grosor=4, brillo=18)
    fondo.alpha_composite(L.img.crop((0, 0, _s(ANCHO), _s(alto))))
    final = fondo.convert("RGB").resize((ANCHO, alto), Image.LANCZOS)
    buf = io.BytesIO()
    final.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def caption(datos: dict) -> str:
    """Sin texto de pie (decisión de Sandy): la tarjeta llega sola; el ID y el estado van dentro de la imagen."""
    return ""
