"""
carriles.py · Real Harvest Radar V4.5.3 ÉLITE (23 dic 2026) — el marcador final manda (norte de Sandy).
V4.5.3: cada carril y cada sub-patrón guarda su resultado con dinero real: ganadas, diferentes, acierto, lo que pedía la
cuota y neto en USD. La entrada que cierra el tramo también queda contada. Este archivo anota; la decisión se toma en un
solo lugar (renta_estados, dentro del cierre unificado de main.py) y aquí llega ya tomada, igual que a vida_patrones.py.
Los tramos anteriores se conservan; las columnas nuevas quedan vacías en ellos.

carriles.py · Real Harvest Radar V4.4 ÉLITE (17 dic 2026) — módulo aparte, 100% aditivo.
Idea de Sandy: que el disco registre solo cuánto tiempo se sostiene cada carril (patrón) operando en Telegram como
Inversión Validada y cuál es su rendimiento activo, y que marque las rachas de ⚡ Doble Alineación
(CLV positivo al inicio + CLV positivo al cierre).

Archivos en la carpeta de datos (DATA_DIR, en Render /var/data/v2):
  · carriles_estado.json   estado vivo de cada carril (tramo abierto, entradas, rendimiento)
  · carriles.csv           un renglón por tramo en Telegram (alta → baja), se reescribe en cada actualización
  · doble_alineacion.csv   un renglón cada vez que un carril completa 3 de 3 en Doble Alineación

Si este archivo no está junto a main.py, el radar sigue igual que la V4.3.8.
V4.5 (19 dic 2026): lenguaje único — el carril que descansa queda "EN INVERNAL" (antes "EN LABORATORIO").
"""
import csv
import json
import os
import threading
from datetime import datetime, timezone

VERSION = "4.5.3"
RUTAS = {"dir": ".", "estado": "carriles_estado.json", "csv": "carriles.csv", "doble": "doble_alineacion.csv"}
_LOCK = threading.Lock()

COLUMNAS = ["codigo_patron", "titulo", "estado", "fecha_alta", "fecha_baja", "horas_activo", "dias_activo",
            "motivo_alta", "motivo_baja", "entradas", "ganadas", "diferentes", "roi_por_entrada", "clv_medio",
            "clv_entrada_medio", "doble_alineacion_al_subir", "tramo",
            "acierto", "acierto_que_pide_la_cuota", "invertido_usd", "neto_usd", "motor_al_subir"]
COLUMNAS_DOBLE = ["fecha", "codigo_patron", "titulo", "clv_entrada_1", "clv_entrada_2", "clv_entrada_3",
                  "clv_cierre_1", "clv_cierre_2", "clv_cierre_3", "clv_cierre_promedio", "estado_carril"]


def configurar(data_dir: str):
    d = data_dir or "."
    os.makedirs(d, exist_ok=True)
    RUTAS["dir"] = d
    for k in ("estado", "csv", "doble"):
        RUTAS[k] = os.path.join(d, os.path.basename(RUTAS[k]))


def _ahora() -> datetime:
    return datetime.now(timezone.utc)


def _iso(dt: datetime) -> str:
    return dt.isoformat(timespec="seconds")


def _leer() -> dict:
    try:
        with open(RUTAS["estado"], "r", encoding="utf-8") as f:
            d = json.load(f)
            return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _guardar(d: dict):
    tmp = RUTAS["estado"] + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(tmp, RUTAS["estado"])


def _horas(desde_iso: str, hasta: datetime) -> float:
    try:
        return max(0.0, (hasta - datetime.fromisoformat(desde_iso)).total_seconds() / 3600.0)
    except Exception:
        return 0.0


def _pct(x) -> str:
    return "" if x is None else f"{float(x) * 100:+.2f}%"


def _pos(x) -> str:
    return "" if x is None else f"{float(x) * 100:.1f}%"


def _usd(x, signo: bool = False) -> str:
    return "" if x is None else (f"{float(x):+.2f}" if signo else f"{float(x):.2f}")


def _escribir_csv(d: dict):
    ahora = _ahora()
    filas = []
    for patron, c in d.items():
        for t in c.get("tramos", []):
            fin = datetime.fromisoformat(t["baja"]) if t.get("baja") else ahora
            h = _horas(t["alta"], fin)
            filas.append([patron, c.get("titulo", patron), "EN TELEGRAM" if not t.get("baja") else "EN INVERNAL",
                          t["alta"][:16].replace("T", " "), (t.get("baja") or "")[:16].replace("T", " "),
                          f"{h:.1f}", f"{h / 24:.2f}", t.get("motivo_alta", ""), t.get("motivo_baja", ""),
                          t.get("entradas", 0), t.get("ganadas", 0), t.get("diferentes", 0), _pct(t.get("roi")),
                          _pct(t.get("clv")), _pct(t.get("clv_entrada")), "SÍ" if t.get("doble_al_subir") else "NO",
                          t.get("n", 1), _pos(t["ganadas"] / t["entradas"]) if t.get("entradas") else "",
                          _pos(t.get("pedido")), _usd(t.get("invertido")), _usd(t.get("neto_usd"), True), t.get("motor", "")])
    filas.sort(key=lambda r: r[3])
    tmp = RUTAS["csv"] + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLUMNAS)
        w.writerows(filas)
    os.replace(tmp, RUTAS["csv"])


def activos() -> list:
    with _LOCK:
        d = _leer()
    return [p for p, c in d.items() if c.get("tramos") and not c["tramos"][-1].get("baja")]


def alta(patron: str, titulo: str, motivo: str = "", doble: bool = False, motor: str = ""):
    """El carril entra a Telegram como Inversión Validada: abre un tramo nuevo."""
    with _LOCK:
        d = _leer()
        c = d.setdefault(patron, {"titulo": titulo, "tramos": []})
        c["titulo"] = titulo
        if c["tramos"] and not c["tramos"][-1].get("baja"):
            return
        c["tramos"].append({"alta": _iso(_ahora()), "motivo_alta": motivo[:300], "doble_al_subir": bool(doble),
                            "entradas": 0, "ganadas": 0, "diferentes": 0, "roi": None, "clv": None,
                            "clv_entrada": None, "n": len(c["tramos"]) + 1, "motor": motor})
        _guardar(d)
        _escribir_csv(d)


def baja(patron: str, motivo: str = ""):
    """El carril vuelve a ❄️ Invernal (silencioso): cierra su tramo con el tiempo de permanencia."""
    with _LOCK:
        d = _leer()
        c = d.get(patron)
        if not c or not c.get("tramos") or c["tramos"][-1].get("baja"):
            return
        c["tramos"][-1]["baja"] = _iso(_ahora())
        c["tramos"][-1]["motivo_baja"] = motivo[:300]
        _guardar(d)
        _escribir_csv(d)


def desde(patron: str):
    """Fecha (UTC) en que abrió el tramo actual, o None si el carril no está en Telegram."""
    with _LOCK:
        c = _leer().get(patron)
    return c["tramos"][-1]["alta"] if c and c.get("tramos") and not c["tramos"][-1].get("baja") else None


def actualizar(patron: str, entradas: int, ganadas: int, diferentes: int, roi, clv, clv_entrada,
               neto_usd=None, invertido=None, pedido=None):
    """Rendimiento activo del tramo abierto (entradas con dinero real desde que subió)."""
    with _LOCK:
        d = _leer()
        c = d.get(patron)
        if not c or not c.get("tramos") or c["tramos"][-1].get("baja"):
            return
        t = c["tramos"][-1]
        nuevo = {"entradas": int(entradas), "ganadas": int(ganadas), "diferentes": int(diferentes),
                 "roi": roi, "clv": clv, "clv_entrada": clv_entrada,
                 "neto_usd": neto_usd, "invertido": invertido, "pedido": pedido}
        if all(t.get(k) == v for k, v in nuevo.items()):
            return
        t.update(nuevo)
        _guardar(d)
        _escribir_csv(d)


def marcar_doble(patron: str, titulo: str, clv_entrada: list, clv_cierre: list, estado: str, firma: str):
    """Registra una racha de 3 de 3 en ⚡ Doble Alineación (una sola vez por racha: 'firma' la identifica)."""
    with _LOCK:
        d = _leer()
        c = d.setdefault(patron, {"titulo": titulo, "tramos": []})
        if c.get("firma_doble") == firma:
            return False
        c["firma_doble"] = firma
        _guardar(d)
        nuevo = not os.path.exists(RUTAS["doble"])
        with open(RUTAS["doble"], "a", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            if nuevo:
                w.writerow(COLUMNAS_DOBLE)
            ce = (list(clv_entrada) + [None] * 3)[:3]
            cc = (list(clv_cierre) + [None] * 3)[:3]
            prom = sum(cc) / len(cc) if cc and all(x is not None for x in cc) else None
            w.writerow([_iso(_ahora())[:16].replace("T", " "), patron, titulo] + [_pct(x) for x in ce]
                       + [_pct(x) for x in cc] + [_pct(prom), estado])
        return True


def lineas_permanencia(titulo_de=None) -> list:
    """Carriles en Telegram ahora mismo con su tiempo de permanencia y su rendimiento activo."""
    with _LOCK:
        d = _leer()
    ahora = _ahora()
    L = []
    for patron, c in d.items():
        if not c.get("tramos") or c["tramos"][-1].get("baja"):
            continue
        t = c["tramos"][-1]
        h = _horas(t["alta"], ahora)
        titulo = titulo_de(patron) if titulo_de else c.get("titulo", patron)
        tiempo = f"{h:.0f} h" if h < 48 else f"{h / 24:.1f} días"
        rend = (f"{t.get('ganadas', 0)} GANADA · {t.get('diferentes', 0)} DIFERENTE en {t.get('entradas', 0)}"
                if t.get("entradas") else "sin entradas cerradas todavía")
        extra = ""
        if t.get("neto_usd") is not None and t.get("entradas"):
            extra += f" · neto {float(t['neto_usd']):+,.2f} USD"
        if t.get("roi") is not None:
            extra += f" · {float(t['roi']):+.1%} por entrada"
        if t.get("clv") is not None:
            extra += f" · CLV {float(t['clv']) * 100:+.2f}%"
        L.append(f"{titulo} · en Telegram hace {tiempo} (tramo {t.get('n', 1)}) · {rend}{extra}"
                 + (f" · abrió por {t['motor']}" if t.get("motor") else ""))
    return L


def archivos_export() -> list:
    return [p for p in (RUTAS["csv"], RUTAS["doble"]) if os.path.exists(p)]
