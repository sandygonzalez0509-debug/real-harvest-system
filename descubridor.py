"""
descubridor.py · Real Harvest Radar V4.5.5 ÉLITE (23 dic 2026) — 🌾 COSECHA POR SUB-PATRÓN (decisión de Sandy).
V4.5.5 (decisión de Sandy): MODO SUPERPROACTIVO 360°.
  6) COMBINACIONES: pares de condiciones (por ejemplo franja + movimiento de Pinnacle), con exigencia de azar más alta.
  7) FILTROS: todo lo que pasa tus filtros de Cosecha, sin pedir patrón.
  · Contexto de la Llave 2 (rotaciones, coaches, lesiones, incentivos…): se mide como condición. Llega después de la
    alerta, así que informa y propone.
  · PULSO: compara los últimos 7 días de cada mercado con los anteriores (acierto contra la cuota y CLV).
  · Cada señal guarda qué motores la habrían abierto, tengan dinero o no: así se comparan con la misma vara.
V4.5.4 (decisión de Sandy): DESCUBRIMIENTO LIBRE con dinero y ventana INTERMEDIA; cinco motores en paralelo.
  4) INTERMEDIA: un sub-patrón con 4 cerradas o más, todavía sin su muestra completa, con neto positivo.
  5) LIBRE: cualquier condición guardada en el disco (franja, día, cuota, movimiento de Pinnacle, contexto ESPN, clima…).
     No pide una cantidad fija de jugadas: pide que el azar explique ese resultado como mucho 1 vez de cada 10
     (LIBRE_AZAR). Un patrón corto muy claro y uno largo y constante pueden abrir por igual.
Los tres motores de la V4.5.3 siguen intactos:
  1) 3 DE 3 · 360°: el núcleo, intacto. Lo decide main.py con su regla de siempre y aquí llega ya decidido.
  2) TEMPRANA: 2 ganadas seguidas con CLV de cierre a favor en un sub-patrón, dentro del ritmo de cada deporte.
     Sale con el primer resultado diferente. No abre si la muestra grande de ese sub-patrón ya dio neto negativo.
  3) MUESTRA: la capa complementaria de neto en USD y acierto sobre lo que pide la cuota.
Lo nuevo está al final del archivo (sección "COSECHA POR SUB-PATRÓN"). Motor de MUESTRA:
  · Un sub-patrón (liga|mercado + lado + rango de ventaja) entra en Cosecha con RENTA_MIN_N+ cerradas, neto en USD
    positivo y acierto por encima de lo que pide la cuota. Pasa a Invernal en el cierre en que deja de cumplirlo.
  · El CLV de cierre no abre ni cierra: si el promedio es negativo o falta medirlo, el monto se queda en el mínimo.
  · Los estados se calculan siempre desde el historial del disco, en la misma transacción que cierra la jugada.
  · Los demás rasgos (franja, día, cuota, ESPN) se siguen midiendo en 🔭 observación, sin monto.
Con RENTA=false el módulo trabaja igual que en la V4.5. Descripción de la V4.5:

descubridor.py · Real Harvest Radar V4.5 ÉLITE (19 dic 2026) — módulo aparte, 100% aditivo.
Idea de Sandy: que el disco (/var/data/v2) se recorra solo, 24/7, buscando CUALQUIER patrón que demuestre
cosecha real con CLV de cierre positivo, además del 3 de 3 de la Regla Maestra 360°.

Cómo piensa:
  1) Toma las señales ya cerradas y con CLV medido al cierre que pasaron todos los filtros de la Cosecha
     (las 💵 y las que solo frenó la vertical en Invernal). Un partido sin CLV se ignora, igual que en la
     Regla Maestra 360°.
  2) A cada señal le pone sus rasgos: liga|mercado, lado (Over/Under, favorito/underdog), banda de cuota,
     franja horaria, fin de semana, y el contexto de ESPN a $0 (viene de derrota, back-to-back, rival en
     back-to-back).
  3) Busca proporciones ganadoras en cada combinación: 3 de 3, 5 de 7, 4 de 6 y 2 de 2, siempre con el CLV
     de cierre a favor.
  4) Un patrón nuevo entra en 🔭 ANTICIPACIÓN (sin monto). Solo pasa a 💵 COSECHA cuando se confirma en
     partidos NUEVOS (posteriores al descubrimiento): 3 de 3 ganados con CLV de cierre promedio ≥ 0.0%.
     Así el patrón demuestra que es real y no casualidad.
  5) En Cosecha, 1 fallo → ❄️ INVERNAL. Desde Invernal solo vuelve a descubrirse con datos posteriores al fallo.

Archivos: tablas desc_patrones, desc_eventos y desc_contexto dentro de la misma base SQLite del radar.
Si este archivo no está junto a main.py, el radar sigue igual que la V4.4.
"""
from __future__ import annotations

import math
import threading
from datetime import datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
    ET = ZoneInfo("America/New_York")
except Exception:  # pragma: no cover
    ET = timezone(timedelta(hours=-5))

CFG = {
    "rows": None, "exec": None, "estado_vertical": None, "grupo": None, "fuentes": None,
    "etq_cosecha": "", "dias": 45, "ctx_max": 60, "n_confirma": 3, "clv_min": 0.0,
}
LOCK = threading.Lock()
FAMS = ("h2h", "spreads", "totals")
FASES_TXT = {"ANTICIPACION": "🔭 Anticipación", "CONFIRMADO": "💵 Cosecha", "INVERNAL": "❄️ Invernal"}
DIM_TXT = {"lado": "lado", "banda": "cuota", "franja": "franja", "finde": "día", "pd": "contexto",
           "b2b": "descanso", "rb2b": "rival"}
DIMS_CTX = ("pd", "b2b", "rb2b")


def configurar(rows_fn, exec_fn, estado_vertical_fn, grupo_fn, fuentes_mod, etq_cosecha: str,
               dias: int = 45, ctx_max: int = 60, n_confirma: int = 3, clv_min: float = 0.0):
    CFG.update(rows=rows_fn, exec=exec_fn, estado_vertical=estado_vertical_fn, grupo=grupo_fn,
               fuentes=fuentes_mod, etq_cosecha=etq_cosecha, dias=dias, ctx_max=ctx_max,
               n_confirma=n_confirma, clv_min=clv_min)


def migrar():
    ex = CFG["exec"]
    ex("""CREATE TABLE IF NOT EXISTS desc_patrones (
        clave TEXT PRIMARY KEY, base TEXT, titulo TEXT, fase TEXT, regla TEXT, descubierto_utc TEXT,
        actualizado_utc TEXT, cosecha_desde_utc TEXT, fallo_utc TEXT, base_txt TEXT, conf_txt TEXT)""")
    ex("""CREATE TABLE IF NOT EXISTS desc_eventos (
        id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT, clave TEXT, fase TEXT, texto TEXT)""")
    ex("""CREATE TABLE IF NOT EXISTS desc_contexto (
        sig TEXT PRIMARY KEY, ok INTEGER, sel_pd INTEGER, sel_b2b INTEGER, rival_b2b INTEGER,
        alguno_b2b INTEGER, ts TEXT)""")


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _dt(iso: str):
    try:
        return datetime.fromisoformat(str(iso).replace("Z", "+00:00"))
    except Exception:
        return None


# ───────────────────────────── Rasgos de cada señal ─────────────────────────────
def _lado(fam: str, sel: str, linea, cuota: float) -> str:
    if fam == "totals":
        return "OVER" if str(sel).lower().startswith("over") else "UNDER"
    if fam == "spreads":
        try:
            pt = float(linea)
        except (TypeError, ValueError):
            return "PK"
        return "FAV" if pt < 0 else ("DOG" if pt > 0 else "PK")
    return "FAV" if cuota < 2.0 else "DOG"


def _banda(cuota: float) -> str:
    if cuota < 1.77:
        return "-130 o más cargada"
    if cuota < 1.96:
        return "-129 a -105"
    if cuota < 2.21:
        return "-104 a +120"
    if cuota < 3.01:
        return "+121 a +200"
    return "+201 o más"


def rasgos(sport: str, fam: str, sel: str, linea, cuota: float, commence_iso: str, ctx: dict | None) -> dict:
    d = _dt(commence_iso)
    loc = d.astimezone(ET) if d else None
    r = {
        "lado": _lado(fam, sel, linea, cuota),
        "banda": _banda(cuota),
        "franja": ("de noche" if loc and loc.hour >= 17 else "de día") if loc else "sin hora",
        "finde": ("fin de semana" if loc and loc.weekday() >= 5 else "entre semana") if loc else "sin día",
    }
    if ctx and ctx.get("ok"):
        if fam == "totals":
            r["b2b"] = "algún equipo en back-to-back" if ctx.get("alguno_b2b") else "sin back-to-back"
        else:
            r["pd"] = "viene de derrota" if ctx.get("sel_pd") else "viene de victoria"
            r["b2b"] = "en back-to-back" if ctx.get("sel_b2b") else "con descanso"
            r["rb2b"] = "rival en back-to-back" if ctx.get("rival_b2b") else "rival con descanso"
    return r


def _claves(base: str, r: dict) -> list:
    """Combinaciones de rasgos que forman un patrón: base + 1 rasgo, y base + lado + 1 rasgo."""
    dims = [k for k in ("lado", "banda", "franja", "finde", "pd", "b2b", "rb2b") if k in r]
    out = [(f"{base} · {k}={r[k]}", {k: r[k]}) for k in dims]
    for k in dims:
        if k != "lado":
            out.append((f"{base} · lado={r['lado']} · {k}={r[k]}", {"lado": r["lado"], k: r[k]}))
    return out


def _titulo(base: str, dims: dict) -> str:
    liga, _, mer = base.partition("|")
    partes = [f"{liga} {mer}"]
    for k, v in dims.items():
        partes.append({"OVER": "Over", "UNDER": "Under", "FAV": "favorito", "DOG": "underdog", "PK": "pick'em"}.get(v, v)
                      if k == "lado" else (f"cuota {v}" if k == "banda" else v))
    return " · ".join(partes)


# ───────────────────────────── Contexto ESPN ($0) ─────────────────────────────
def contexto_partido(sport: str, juego: str, sel: str, fam: str, commence_iso: str) -> dict:
    """Viene de derrota / back-to-back del equipo elegido y de su rival (fuentes.py, caché en disco)."""
    fu = CFG["fuentes"]
    out = {"ok": 0}
    if not fu or " @ " not in str(juego):
        return out
    away, home = str(juego).split(" @ ", 1)
    try:
        c = fu.contexto_partido(sport, home, away, commence_iso)
    except Exception as e:
        print(f"[DESCUBRIDOR] contexto: {type(e).__name__}: {e}")
        c = None
    if not c:
        return out
    h, a = c.get("home") or {}, c.get("away") or {}
    if fam == "totals":
        elegido, rival = {}, {}
    elif fu._parecido(sel, home) >= fu._parecido(sel, away):
        elegido, rival = h, a
    else:
        elegido, rival = a, h
    return {"ok": 1, "sel_pd": int(bool(elegido.get("post_derrota"))), "sel_b2b": int(bool(elegido.get("b2b"))),
            "rival_b2b": int(bool(rival.get("b2b"))), "alguno_b2b": int(bool(h.get("b2b") or a.get("b2b")))}


def _llenar_contexto(filas: list):
    """Completa el contexto ESPN de las señales que todavía no lo tienen (las más recientes primero)."""
    rows, ex = CFG["rows"], CFG["exec"]
    try:
        hechos = {r["sig"] for r in rows("SELECT sig FROM desc_contexto")}
    except Exception:
        hechos = set()
    faltan = [f for f in filas if f["sig_id"] not in hechos][-CFG["ctx_max"]:]
    for f in reversed(faltan):
        c = contexto_partido(f["deporte"], f["juego"], f["seleccion"], f["market_fam"], f["commence_utc"])
        try:
            ex("INSERT OR REPLACE INTO desc_contexto (sig, ok, sel_pd, sel_b2b, rival_b2b, alguno_b2b, ts) "
               "VALUES (?,?,?,?,?,?,?)", (f["sig_id"], c.get("ok", 0), c.get("sel_pd"), c.get("sel_b2b"),
                                          c.get("rival_b2b"), c.get("alguno_b2b"), _ahora()))
        except Exception as e:
            print(f"[DESCUBRIDOR] guardar contexto: {type(e).__name__}: {e}")


def _contextos() -> dict:
    try:
        return {r["sig"]: dict(r) for r in CFG["rows"]("SELECT * FROM desc_contexto")}
    except Exception:
        return {}


# ───────────────────────────── Lectura del disco ─────────────────────────────
def _filas_limpias() -> list:
    """Señales cerradas de los últimos N días que pasaron todos los filtros de la Cosecha
    (💵, o 🔍/❄️ frenadas solo por la vertical)."""
    desde = (datetime.now(timezone.utc) - timedelta(days=CFG["dias"])).isoformat(timespec="seconds")
    try:
        return [dict(r) for r in CFG["rows"](
            "SELECT sig_id, deporte, juego, market_fam, mercado, seleccion, linea, cuota_entrada, commence_utc, "
            "resultado, COALESCE(clv_pct, clv_novig_pct) AS clv, etiqueta, COALESCE(stake_usd, 0) AS stake "
            "FROM signals WHERE commence_utc >= ? AND resultado IN ('GANADA','PERDIDA','PUSH') "
            "AND market_fam IN ('h2h','spreads','totals') AND mercado IN ('h2h','spreads','totals') "
            "AND (etiqueta = ? OR COALESCE(motivo_observacion, '') LIKE 'vertical %') "
            "ORDER BY commence_utc", (desde, CFG["etq_cosecha"]))]
    except Exception as e:
        print(f"[DESCUBRIDOR] lectura: {type(e).__name__}: {e}")
        return []


def _medidas(fs: list) -> list:
    return [f for f in fs if f["resultado"] in ("GANADA", "PERDIDA") and f["clv"] is not None]


def _roi(fs: list) -> float:
    if not fs:
        return 0.0
    tot = 0.0
    for f in fs:
        tot += (float(f["cuota_entrada"]) - 1.0) if f["resultado"] == "GANADA" else -1.0
    return tot / len(fs)


def _regla(med: list):
    """Proporción ganadora al final de la serie (del más fuerte al más leve), con CLV de cierre a favor."""
    def prom(xs):
        return sum(float(x["clv"]) for x in xs) / len(xs)
    g = lambda xs: sum(1 for x in xs if x["resultado"] == "GANADA")
    if len(med) >= 3 and g(med[-3:]) == 3 and prom(med[-3:]) >= CFG["clv_min"]:
        return "3 de 3", med[-3:]
    if len(med) >= 7 and g(med[-7:]) >= 5 and prom(med[-7:]) > 0 and _roi(med[-7:]) > 0:
        return "5 de 7", med[-7:]
    if len(med) >= 6 and g(med[-6:]) >= 4 and prom(med[-6:]) > 0 and _roi(med[-6:]) > 0:
        return "4 de 6", med[-6:]
    if len(med) >= 2 and g(med[-2:]) == 2 and all(float(x["clv"]) > 0 for x in med[-2:]):
        return "2 de 2", med[-2:]
    return None, []


def _txt_serie(xs: list) -> str:
    clv = sum(float(x["clv"]) for x in xs) / len(xs) if xs else 0.0
    g = sum(1 for x in xs if x["resultado"] == "GANADA")
    return f"{g}-{len(xs) - g} · CLV de cierre promedio {clv * 100:+.2f}% · ROI {_roi(xs):+.1%} por entrada"


# ───────────────────────────── Motor ─────────────────────────────
def analizar() -> list:
    """Recorre el disco, descubre, confirma o manda a Invernal. Devuelve los cambios (texto) para la Voz."""
    if not LOCK.acquire(blocking=False):
        return []
    try:
        filas = _filas_limpias()
        if not filas:
            return []
        _llenar_contexto(filas)
        ctx = _contextos()
        cubos, titulos = {}, {}
        for f in filas:
            base = CFG["grupo"](f["deporte"], f["market_fam"])
            r = rasgos(f["deporte"], f["market_fam"], f["seleccion"], f["linea"], float(f["cuota_entrada"]),
                       f["commence_utc"], ctx.get(f["sig_id"]))
            for clave, dims in _claves(base, r):
                cubos.setdefault(clave, (base, []))[1].append(f)
                titulos[clave] = _titulo(base, dims)
        try:
            previos = {r["clave"]: dict(r) for r in CFG["rows"]("SELECT * FROM desc_patrones")}
        except Exception:
            previos = {}
        cambios, ahora = [], _ahora()
        for clave, (base, fs) in cubos.items():
            p = previos.get(clave)
            fase = p["fase"] if p else None
            med = _medidas(fs)
            if fase == "ANTICIPACION":
                nuevas = [x for x in med if x["commence_utc"] > p["descubierto_utc"]]
                if any(x["resultado"] == "PERDIDA" for x in nuevas):
                    cambios.append(_mover(clave, "INVERNAL", ahora, f"la confirmación en partidos nuevos tuvo un "
                                          f"resultado diferente ({_txt_serie(nuevas)})", fallo=True))
                elif len(nuevas) >= CFG["n_confirma"]:
                    prom = sum(float(x["clv"]) for x in nuevas) / len(nuevas)
                    if prom >= CFG["clv_min"]:
                        cambios.append(_mover(clave, "CONFIRMADO", ahora,
                                              f"confirmado en {len(nuevas)} partidos nuevos: {_txt_serie(nuevas)}",
                                              cosecha=True))
                continue
            if fase == "CONFIRMADO":
                nuevas = [x for x in med if x["commence_utc"] > (p["cosecha_desde_utc"] or ahora)]
                if any(x["resultado"] == "PERDIDA" for x in nuevas):
                    cambios.append(_mover(clave, "INVERNAL", ahora, "1 resultado diferente en Cosecha: baja a Invernal "
                                          "hasta que vuelva a reactivar la cosecha", fallo=True))
                continue
            # Sin fase o en Invernal: se busca un descubrimiento (en Invernal, solo con datos posteriores al fallo)
            if fase == "INVERNAL" and p.get("fallo_utc"):
                med = [x for x in med if x["commence_utc"] > p["fallo_utc"]]
            try:
                if CFG["estado_vertical"] and CFG["estado_vertical"](base) == "COSECHA":
                    continue          # la vertical completa ya cosecha con la Regla Maestra 360°
            except Exception:
                pass
            regla, serie = _regla(med)
            if not regla:
                continue
            ult = max(x["commence_utc"] for x in serie)
            CFG["exec"]("INSERT OR REPLACE INTO desc_patrones (clave, base, titulo, fase, regla, descubierto_utc, "
                        "actualizado_utc, cosecha_desde_utc, fallo_utc, base_txt, conf_txt) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                        (clave, base, titulos.get(clave, clave), "ANTICIPACION", regla, ult, ahora, None,
                         (p or {}).get("fallo_utc"), _txt_serie(serie), ""))
            txt = (f"🔭 {titulos.get(clave, clave)} · {regla} ({_txt_serie(serie)}) · entra en Anticipación sin monto; "
                   f"pasa a 💵 con {CFG['n_confirma']} de {CFG['n_confirma']} ganados en partidos nuevos con CLV ≥ "
                   f"{CFG['clv_min'] * 100:.1f}%")
            CFG["exec"]("INSERT INTO desc_eventos (ts, clave, fase, texto) VALUES (?,?,?,?)",
                        (ahora, clave, "ANTICIPACION", txt))
            cambios.append(txt)
        return [c for c in cambios if c]
    finally:
        LOCK.release()


def _mover(clave: str, fase: str, ahora: str, motivo: str, cosecha: bool = False, fallo: bool = False) -> str:
    rows, ex = CFG["rows"], CFG["exec"]
    try:
        p = dict(rows("SELECT * FROM desc_patrones WHERE clave = ?", (clave,))[0])
    except Exception:
        return ""
    ex("UPDATE desc_patrones SET fase = ?, actualizado_utc = ?, cosecha_desde_utc = ?, fallo_utc = ?, conf_txt = ? "
       "WHERE clave = ?", (fase, ahora, ahora if cosecha else p.get("cosecha_desde_utc"),
                           ahora if fallo else p.get("fallo_utc"), motivo, clave))
    if fase == "CONFIRMADO":
        txt = f"💵 {p.get('titulo') or clave} pasa a Cosecha · {motivo}"
    else:
        txt = f"❄️ {p.get('titulo') or clave} pasa a Invernal · {motivo}"
    ex("INSERT INTO desc_eventos (ts, clave, fase, texto) VALUES (?,?,?,?)", (ahora, clave, fase, txt))
    return txt


# ───────────────────────────── Consultas del radar ─────────────────────────────
def coincide(sport: str, fam: str, sel: str, linea, cuota: float, juego: str, commence_iso: str):
    """Si esta señal encaja en un patrón 💵 confirmado, devuelve (clave, título); si no, None."""
    if fam not in FAMS:
        return None
    base = CFG["grupo"](sport, fam)
    try:
        conf = [dict(r) for r in CFG["rows"]("SELECT clave, titulo FROM desc_patrones WHERE base = ? AND fase = "
                                             "'CONFIRMADO' ORDER BY cosecha_desde_utc", (base,))]
    except Exception:
        return None
    if not conf:
        return None
    pide_ctx = any(f"{d}=" in c["clave"] for c in conf for d in DIMS_CTX)
    ctx = contexto_partido(sport, juego, sel, fam, commence_iso) if pide_ctx else None
    r = rasgos(sport, fam, sel, linea, cuota, commence_iso, ctx)
    mias = {clave for clave, _ in _claves(base, r)}
    for c in conf:
        if c["clave"] in mias:
            return c["clave"], c["titulo"]
    return None


def en_cosecha(clave: str) -> bool:
    try:
        r = CFG["rows"]("SELECT fase FROM desc_patrones WHERE clave = ?", (clave,))
        return bool(r) and r[0]["fase"] == "CONFIRMADO"
    except Exception:
        return False


def eventos_desde(ts: str, maximo: int = 5) -> list:
    try:
        return [r["texto"] for r in CFG["rows"]("SELECT texto FROM desc_eventos WHERE ts > ? ORDER BY id DESC LIMIT ?",
                                                (ts or "", maximo))]
    except Exception:
        return []


def lineas_voz(maximo: int = 10) -> list:
    """🔭 Anticipación y 💵 patrones confirmados, para La Voz del Radar."""
    try:
        filas = [dict(r) for r in CFG["rows"]("SELECT * FROM desc_patrones WHERE fase IN ('ANTICIPACION','CONFIRMADO') "
                                              "ORDER BY fase DESC, actualizado_utc DESC")]
        n_inv = CFG["rows"]("SELECT COUNT(*) AS c FROM desc_patrones WHERE fase = 'INVERNAL'")[0]["c"]
    except Exception:
        return []
    out = []
    for f in filas[:maximo]:
        if f["fase"] == "CONFIRMADO":
            out.append(f"💵 {f['titulo']} · confirmado en partidos nuevos ({f['conf_txt']})")
        else:
            out.append(f"🔭 {f['titulo']} · {f['regla']} ({f['base_txt']}) · esperando confirmación en partidos nuevos")
    if len(filas) > maximo:
        out.append(f"… y {len(filas) - maximo} patrones más en vigilancia")
    out.append(f"❄️ En Invernal: {n_inv} patrones (vuelven solo con datos nuevos)")
    return out


def resumen_contexto() -> list:
    """Rendimiento de los rasgos de ESPN (viene de derrota / back-to-back) sobre todo lo medido."""
    filas = _medidas(_filas_limpias())
    ctx = _contextos()
    grupos = {}
    for f in filas:
        c = ctx.get(f["sig_id"])
        if not c or not c.get("ok") or f["market_fam"] == "totals":
            continue
        for nombre, val in (("viene de derrota", c.get("sel_pd")), ("en back-to-back", c.get("sel_b2b")),
                            ("rival en back-to-back", c.get("rival_b2b"))):
            if val:
                grupos.setdefault(nombre, []).append(f)
    out = []
    for nombre, fs in grupos.items():
        out.append(f"{nombre}: {len(fs)} medidas · {_txt_serie(fs)}")
    return out

# =====================================================================
# V4.5.5 · 🌾 COSECHA POR SUB-PATRÓN (idea de Sandy: manda la cuota que termina ganadora y el neto en USD)
# =====================================================================
RENTA = {"min_n": 15, "min_bibno": 30, "k": 40.0, "tope": 0.05, "clv_n": 5, "unidad": 25.0, "invertible": None,
         "min_deporte": {}, "temprana_n": 2, "temprana_on": True, "dias_deporte": {}, "dias": 3,
         "libre_on": True, "libre_azar": 0.10, "inter_n": 4, "zona": None,
         "comb_azar": 0.02, "comb_n": 4, "pulso_dias": 7, "pulso_n": 10}
VERSION = "4.5.5"


def configurar_renta(**kw):
    RENTA.update(kw)


def migrar_renta():
    CFG["exec"]("""CREATE TABLE IF NOT EXISTS renta_estados (
        clave TEXT PRIMARY KEY, tipo TEXT, base TEXT, titulo TEXT, estado TEXT, n INTEGER, ganadas INTEGER,
        requerido REAL, neto_usd REAL, clv REAL, n_clv INTEGER, actualizado_utc TEXT, motor TEXT)""")
    hay = {r["name"] for r in CFG["rows"]("PRAGMA table_info(renta_estados)")}
    for c, t in (("motor", "TEXT"), ("azar", "REAL"), ("teo", "TEXT")):
        if c not in hay:
            CFG["exec"](f"ALTER TABLE renta_estados ADD COLUMN {c} {t}")


def prob_azar(filas: list) -> float:
    """Probabilidad de ver tantas ganadas (o más) solo por suerte, con lo que pedía cada cuota.
    Exacta hasta 40 cerradas; con más, aproximación normal con corrección de continuidad."""
    ps = [1.0 / float(f["cuota_entrada"]) for f in filas]
    g = sum(1 for f in filas if f["resultado"] == "GANADA")
    if len(ps) > 40:
        var = sum(p * (1 - p) for p in ps)
        return 0.5 * math.erfc((g - 0.5 - sum(ps)) / math.sqrt(2 * var)) if var > 0 else 1.0
    dist = [1.0]
    for p in ps:
        dist = [(dist[j] if j < len(dist) else 0.0) * (1 - p) + (dist[j - 1] * p if j else 0.0) for j in range(len(dist) + 1)]
    return min(1.0, sum(dist[g:]))


SIN_LECTURA = ("", "None", "sin datos", "sin confirmar", "primera foto")
TXT_VAR = {"franja": "", "dia": "", "finde": "", "banda": "cuota ", "pinnacle": "Pinnacle: ", "referencia": "referencia ",
           "alternativa": "", "ritmo": "proyección de puntos ", "descanso": "", "gira": "", "altitud": "", "tv": "", "conferencia": "",
           "cancha": "cancha ", "clima": "clima: ", "pd": "", "b2b": "", "rb2b": "", "lado": ""}


def rasgos_libres(sport, fam, sel, linea, cuota, commence_iso, fuente="", alt_delta=0.0, ctx=None, tags=None) -> dict:
    """Todas las condiciones conocidas de una señal en el momento de la alerta. Lo que no tiene lectura no participa."""
    r = rasgos(sport, fam, sel, linea, float(cuota), commence_iso, ctx)
    t = _dt(commence_iso)
    if t:
        loc = t.astimezone(ET)
        r["franja"] = ("antes de las 12 PM" if loc.hour < 12 else "de 12 a 5 PM" if loc.hour < 17 else
                       "de 5 a 8 PM" if loc.hour < 20 else "8 PM o más tarde")
        r["dia"] = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")[loc.weekday()]
    else:
        r.pop("franja", None), r.pop("finde", None)
    f = str(fuente or "")
    r["referencia"] = ("Pinnacle directo" if f.startswith("Pinnacle") else "varias casas afiladas" if f.startswith("Multi") else
                       "consenso" if f.startswith("Consenso") else "")
    r["alternativa"] = "línea alternativa" if float(alt_delta or 0) > 0 else "línea principal"
    for var, clave in (("velocidad_linea", "pinnacle"), ("ritmo", "ritmo"), ("descanso", "descanso"), ("gira", "gira"),
                       ("altitud", "altitud"), ("tv_nacional", "tv"), ("conferencia", "conferencia"), ("cancha", "cancha"),
                       ("clima", "clima")):
        r[clave] = (tags or {}).get(var, "")
    return {k: str(v).replace("|", "/") for k, v in r.items() if str(v) not in SIN_LECTURA}


def claves_libres(base: str, r: dict) -> list:
    out = [f"LIB|{base}||{k}={v}" for k, v in r.items()]
    return out + [f"LIB|{base}|{r['lado']}|{k}={v}" for k, v in r.items() if k != "lado"]


def claves_pares(base: str, r: dict) -> list:
    """Pares de condiciones. Se omiten los que dicen lo mismo dos veces (día y fin de semana)."""
    ks = sorted(k for k in r if k != "alternativa")
    return [f"LIB|{base}||{a}={r[a]} & {b}={r[b]}" for i, a in enumerate(ks) for b in ks[i + 1:]
            if {a, b} != {"dia", "finde"}]


def variables_de(clave: str) -> list:
    return [x.split("=")[0] for x in clave.split("|", 4)[4].split(" & ")]


def titulo_libre(clave: str) -> str:
    _, liga, mer, lado, cond = clave.split("|", 4)
    nom = {"OVER": "Over", "UNDER": "Under", "FAV": "favorito", "DOG": "underdog", "PK": "pick'em"}
    partes = []
    for c in cond.split(" & "):
        var, _, val = c.partition("=")
        partes.append(f"Llave 2: {var[4:].replace('_', ' ')} {val}" if var.startswith("ll2_") else
                      TXT_VAR.get(var, "") + nom.get(val, val))
    return " · ".join(x for x in (f"{liga} {mer}", nom.get(lado, lado), " + ".join(partes)) if x)


def titulo_filtros(clave: str) -> str:
    return " ".join(clave.split("|")[1:3]) + " · filtros puros"


def _tags_historial() -> dict:
    out = {}
    for r in CFG["rows"]("SELECT sig, capa, variable, valor FROM senal_etiquetas WHERE capa IN ('A', 'R', 'B')"):
        if r["capa"] != "B":
            out.setdefault(r["sig"], {})[r["variable"]] = r["valor"]
        elif r["valor"] in ("a favor", "en contra"):
            out.setdefault(r["sig"], {})["ll2_" + r["variable"]] = r["valor"]
    return out


def coincide_libre(sport, fam, sel, linea, cuota, juego, commence_iso, fuente, alt_delta, tags):
    """(condición activa más firme o None, motores de condiciones que la habrían abierto, con dinero o sin él)."""
    base = CFG["grupo"](sport, fam)
    act = {r["clave"]: dict(r) for r in CFG["rows"](
        "SELECT clave, azar, estado, teo FROM renta_estados WHERE tipo = 'LIBRE' AND base = ? "
        "AND (estado = 'COSECHA' OR COALESCE(teo, '') <> '')", (base,))}
    if not act:
        return None, set()
    vars_ = {v for c in act for v in variables_de(c)}
    ctx = contexto_partido(sport, juego, sel, fam, commence_iso) if vars_ & set(DIMS_CTX) else None
    r = rasgos_libres(sport, fam, sel, linea, cuota, commence_iso, fuente, alt_delta, ctx, tags)
    mias = [c for c in claves_libres(base, r) + claves_pares(base, r) if c in act]
    con = [c for c in mias if act[c]["estado"] == "COSECHA"]
    # primero una condición simple; los pares solo si ninguna simple abre
    mejor = min(con, key=lambda c: (" & " in c, act[c]["azar"])) if con else None
    return mejor, {act[c]["teo"] for c in mias if act[c]["teo"]}


def pulso(filas: list) -> dict:
    """Últimos días contra los anteriores: ¿cambió la relación entre acierto y cuota, o el CLV?"""
    corte = datetime.now(timezone.utc) - timedelta(days=RENTA["pulso_dias"])
    rec = [f for f in filas if (_dt(f["commence_utc"]) or corte) > corte]
    ant = [f for f in filas if (_dt(f["commence_utc"]) or corte) <= corte]

    def exceso(xs):
        ps = [1.0 / float(f["cuota_entrada"]) for f in xs]
        g = sum(1 for f in xs if f["resultado"] == "GANADA")
        return (g - sum(ps)) / len(xs), sum(p * (1 - p) for p in ps) / len(xs) ** 2
    er, ea = evaluar(rec, 1), evaluar(ant, 1)
    out = {"estado": "midiendo", "rec": er, "ant": ea, "z": None}
    if len(rec) >= RENTA["pulso_n"] and len(ant) >= RENTA["pulso_n"]:
        (m1, v1), (m0, v0) = exceso(rec), exceso(ant)
        z = (m1 - m0) / math.sqrt(v1 + v0) if v1 + v0 > 0 else 0.0
        clv_giro = (er["clv"] is not None and ea["clv"] is not None and er["n_clv"] >= RENTA["pulso_n"]
                    and er["clv"] < 0 <= ea["clv"])
        out["z"] = z
        out["estado"] = "en ajuste" if (z <= -1.64 or clv_giro) else "acelerando" if z >= 1.64 else "estable"
    return out


def filas_zona() -> dict:
    """{liga|mercado: cerradas que pasan tus filtros, una por partido y mercado, en orden}."""
    out, vistos = {}, set()
    for f in sorted(_filas_historial(), key=lambda f: f["commence_utc"]):
        if (not RENTA["zona"] or RENTA["zona"](f)) and (f["event_id"], f["market_fam"]) not in vistos:
            vistos.add((f["event_id"], f["market_fam"]))
            out.setdefault(CFG["grupo"](f["deporte"], f["market_fam"]), []).append(f)
    return out

def min_de(base: str) -> int:
    """Muestra mínima según el ritmo del deporte: los que juegan por semana reúnen menos partidos."""
    return int(RENTA["min_deporte"].get(base.split("|")[0], RENTA["min_n"]))


def racha_agil(filas: list, base: str) -> tuple:
    """(ganadas seguidas con CLV medido, CLV promedio, todas con CLV a favor), solo con partidos recientes para el
    ritmo del deporte. Un resultado diferente la reinicia; una ganada sin CLV medido no suma ni la corta."""
    dias = RENTA["dias_deporte"].get(base.split("|")[0], RENTA["dias"])
    limite = datetime.now(timezone.utc) - timedelta(days=dias)
    clvs = []
    for f in sorted(filas, key=lambda f: f["commence_utc"], reverse=True):
        t = _dt(f["commence_utc"])
        if f["resultado"] == "PERDIDA" or t is None or t < limite:
            break
        if f["clv"] is not None:
            clvs.append(float(f["clv"]))
    return len(clvs), (sum(clvs) / len(clvs) if clvs else None), bool(clvs) and min(clvs) > 0


def rango_ventaja(roi) -> str:
    v = float(roi or 0.0)
    return "menos de 2.5%" if v < 0.025 else ("2.5% a 4.9%" if v < 0.05 else "5% o más")


def clave_sub(base: str, fam: str, sel: str, linea, cuota: float, roi) -> str:
    return f"SUB|{base}|{_lado(fam, sel, linea, float(cuota))}|{rango_ventaja(roi)}"


def _titulo_sub(clave: str) -> str:
    _, liga, mer, lado, rango = clave.split("|")
    lado = {"OVER": "Over", "UNDER": "Under", "FAV": "favorito", "DOG": "underdog", "PK": "pick'em"}.get(lado, lado)
    return f"{liga} {mer} · {lado} · ventaja {rango}"


def evaluar(filas: list, minimo: int) -> dict:
    """Resultado real de un grupo a unidad fija: ganadas, acierto que pide la cuota, neto en USD y CLV promedio."""
    fs = [f for f in filas if f["resultado"] in ("GANADA", "PERDIDA")]
    n = len(fs)
    g = sum(1 for f in fs if f["resultado"] == "GANADA")
    neto = sum(((float(f["cuota_entrada"]) - 1.0) if f["resultado"] == "GANADA" else -1.0) * f.get("parte", 1.0)
               for f in fs) * RENTA["unidad"]
    req = sum(1.0 / float(f["cuota_entrada"]) for f in fs) / n if n else 0.0
    clvs = [float(f["clv"]) for f in fs if f["clv"] is not None]
    clv = sum(clvs) / len(clvs) if clvs else None
    cumple = n > 0 and neto > 1e-9 and g / n > req + 1e-12
    estado = "COSECHA" if (cumple and n >= minimo) else ("ANTICIPACION" if cumple else "INVERNAL")
    return {"n": n, "ganadas": g, "requerido": req, "neto_usd": round(neto, 2), "clv": clv, "n_clv": len(clvs),
            "estado": estado}


def _filas_historial() -> list:
    """Todas las señales directas cerradas de la ventana. Cada partido + mercado + lado cuenta una sola vez
    (si una de ellas llevó dinero, cuenta esa). Si la lectura falla, el error sube y nada se modifica."""
    desde = (datetime.now(timezone.utc) - timedelta(days=CFG["dias"])).isoformat(timespec="seconds")
    vistos, out = set(), []
    for r in CFG["rows"](
            "SELECT sig_id, event_id, deporte, juego, market_fam, seleccion, linea, cuota_entrada, commence_utc, resultado, "
            "marcador, COALESCE(clv_pct, clv_novig_pct) AS clv, COALESCE(roi_original, roi_entrada) AS roi, fuente, alt_delta "
            "FROM signals WHERE commence_utc >= ? AND resultado IN ('GANADA','PERDIDA') "
            "AND mercado IN ('h2h','spreads','totals') "
            "ORDER BY CASE WHEN COALESCE(stake_usd, 0) > 0 THEN 0 ELSE 1 END, created_utc", (desde,)):
        k = (r["event_id"], r["market_fam"], r["seleccion"])
        if k in vistos:
            continue
        vistos.add(k)
        f = dict(r)
        f["parte"] = 0.5 if "línea de cuarto" in str(f.get("marcador") or "") else 1.0
        out.append(f)
    return out


def filas_sub() -> dict:
    """{sub-patrón: cerradas en orden de partido}: el mismo historial que usa la decisión."""
    out = {}
    for f in sorted(_filas_historial(), key=lambda f: f["commence_utc"]):
        base = CFG["grupo"](f["deporte"], f["market_fam"])
        out.setdefault(clave_sub(base, f["market_fam"], f["seleccion"], f["linea"], f["cuota_entrada"], f["roi"]), []).append(f)
    return out


def _guardar(clave, tipo, base, titulo, ev, ahora):
    CFG["exec"]("INSERT OR REPLACE INTO renta_estados (clave, tipo, base, titulo, estado, n, ganadas, requerido, neto_usd, "
                "clv, n_clv, actualizado_utc, motor, azar, teo) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (clave, tipo, base, titulo, ev["estado"], ev["n"], ev["ganadas"], ev["requerido"], ev["neto_usd"],
                 ev["clv"], ev["n_clv"], ahora, ev.get("motor", ""), ev.get("azar"), ev.get("teo", "")))


def txt_renta(r) -> str:
    n = int(r["n"] or 0)
    if not n:
        return "todavía sin cerradas"
    clv = f"CLV {float(r['clv']) * 100:+.2f}% en {r['n_clv']}" if r["clv"] is not None else "CLV en medición"
    return (f"{r['ganadas']} ganadas y {n - r['ganadas']} diferentes · acierto {r['ganadas'] / n:.1%} (la cuota pide "
            f"{r['requerido']:.1%}) · neto {r['neto_usd']:+,.2f} USD a ${RENTA['unidad']:,.0f} por jugada · {clv}")


def txt_motor(r) -> str:
    m = str(r.get("motor") or "")
    nombres = {"360": "3 de 3 · Regla Maestra 360°", "3 DE 3": "3 de 3 del sub-patrón", "TEMPRANA": "detección temprana",
               "MUESTRA": "muestra con neto positivo", "SUB": "sus sub-patrones y condiciones",
               "INTERMEDIA": "ventana intermedia", "LIBRE": "descubrimiento libre",
               "COMBINACIONES": "combinaciones de condiciones", "FILTROS": "filtros puros"}
    return " + ".join(nombres.get(x, x) for x in m.split(" + ") if x) or "en medición"


def recalcular(carriles: dict, titulo_fn, activos_360=(), avisados=(), solo_medir=(), pausados=()) -> list:
    """Recalcula carriles y sub-patrones desde el historial. main.py lo llama dentro de la transacción del cierre,
    así jugada, carril y sub-patrón se guardan juntos o no se guarda ninguno. Devuelve los cambios de estado.
    activos_360: carriles que la Regla Maestra 360° tiene en Cosecha · avisados: los que ella misma ya anunció ·
    solo_medir: carriles que se siguen sin dinero · pausados: motores nuevos que su propio resultado puso en medición."""
    ahora = _ahora()
    antes = {r["clave"]: r["estado"] for r in CFG["rows"]("SELECT clave, estado FROM renta_estados")}
    ctx = _contextos()
    tags = _tags_historial() if RENTA["libre_on"] else {}
    subs, libres, pares, zona = {}, {}, {}, {}
    for f in _filas_historial():
        base = CFG["grupo"](f["deporte"], f["market_fam"])
        O = float(f["cuota_entrada"])
        subs.setdefault(clave_sub(base, f["market_fam"], f["seleccion"], f["linea"], O, f["roi"]), []).append(f)
        if RENTA["libre_on"] and (not RENTA["zona"] or RENTA["zona"](f)):       # solo lo que tus filtros dejan invertir
            r = rasgos_libres(f["deporte"], f["market_fam"], f["seleccion"], f["linea"], O, f["commence_utc"], f["fuente"],
                              f["alt_delta"], ctx.get(f["sig_id"]), tags.get(f["sig_id"]))
            for clave in claves_libres(base, r):
                libres.setdefault(clave, []).append(f)
            for clave in claves_pares(base, r):
                pares.setdefault(clave, []).append(f)
            for k, v in (tags.get(f["sig_id"]) or {}).items():
                if k.startswith("ll2_"):                 # contexto de la Llave 2: se mide y se propone
                    libres.setdefault(f"LIB|{base}||{k}={v}", []).append(f)
        if not RENTA["zona"] or RENTA["zona"](f):
            zona.setdefault(base, []).append(f)
    nuevos = []
    for clave, fs in subs.items():
        base = "|".join(clave.split("|")[1:3])
        minimo = min_de(base)
        ev = evaluar(fs, minimo)
        motores = ["MUESTRA"] if ev["estado"] == "COSECHA" else []
        if ev["estado"] == "ANTICIPACION" and ev["n"] >= RENTA["inter_n"] > 0:
            motores.append("INTERMEDIA")
        if RENTA["temprana_on"] and not (ev["n"] >= minimo and ev["estado"] == "INVERNAL"):
            k, clv_r, a_favor = racha_agil(fs, base)
            if k >= 3 and clv_r >= CFG["clv_min"]:
                motores.append("3 DE 3")
            elif k >= RENTA["temprana_n"] and a_favor:
                motores.append("TEMPRANA")
        ev["teo"] = " + ".join(motores)
        motores = [x for x in motores if x not in pausados]
        if motores:
            ev["estado"], ev["motor"] = "COSECHA", " + ".join(motores)
        if ev["estado"] == "COSECHA" and RENTA["invertible"] and not RENTA["invertible"](clave):
            ev["estado"] = "MEDICION"               # rentable en el historial, pero tus filtros no dejan invertir ahí
        nuevos.append((clave, "SUB", base, _titulo_sub(clave), ev))
    for clave, fs in libres.items():
        ev = evaluar(fs, 2)
        ev["azar"] = prob_azar(fs)
        if ev["estado"] == "COSECHA":
            if ev["azar"] > RENTA["libre_azar"]:
                ev["estado"] = "ANTICIPACION"
            elif "|ll2_" in clave:
                ev["estado"] = "MEDICION"                # llega después de la alerta
            else:
                ev["teo"] = "LIBRE"
                ev["estado"], ev["motor"] = ("MEDICION", "") if "LIBRE" in pausados else ("COSECHA", "LIBRE")
        nuevos.append((clave, "LIBRE", "|".join(clave.split("|")[1:3]), titulo_libre(clave), ev))
    for clave, fs in pares.items():
        # Son miles: solo se guarda el par que ya es claro por sí mismo, con más exigencia que una condición simple
        if len(fs) < RENTA["comb_n"]:
            continue
        ev = evaluar(fs, RENTA["comb_n"])
        if ev["estado"] != "COSECHA":
            continue
        ev["azar"] = prob_azar(fs)
        if ev["azar"] > RENTA["comb_azar"]:
            continue
        ev["teo"] = "COMBINACIONES"
        ev["estado"], ev["motor"] = ("MEDICION", "") if "COMBINACIONES" in pausados else ("COSECHA", "COMBINACIONES")
        nuevos.append((clave, "LIBRE", "|".join(clave.split("|")[1:3]), titulo_libre(clave), ev))
    for base, fs in zona.items():
        ev = evaluar(fs, 1)
        ev["teo"] = "FILTROS"
        ev["estado"], ev["motor"] = ("MEDICION", "") if "FILTROS" in pausados else ("COSECHA", "FILTROS")
        nuevos.append((f"FIL|{base}", "FILTRO", base, titulo_filtros(f"FIL|{base}"), ev))
        CFG["exec"]("INSERT INTO meta (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v",
                    (f"pulso|{base}", pulso(sorted(fs, key=lambda f: f["commence_utc"]))["estado"]))
    for patron, fs in carriles.items():
        ev = evaluar(fs, RENTA["min_bibno"] if patron == "MOD|BIBNO" else RENTA["min_n"])
        if patron == "MOD|BIBNO" and ev["estado"] == "COSECHA" and (ev["clv"] is None or ev["clv"] <= 0):
            ev["estado"] = "ANTICIPACION"           # el Bloque NO conserva su exigencia de CLV positivo
        if patron.startswith("ESPEJO|") and ev["estado"] == "COSECHA" and (ev["clv"] is None or ev["clv"] < 0):
            ev["estado"] = "ANTICIPACION"           # el Espejo conserva su exigencia de CLV de cierre ≥ 0.0%
        if ev["estado"] == "COSECHA":
            ev["motor"] = "MUESTRA"
        if patron.startswith("VERT|"):
            # Sin el 3 de 3 del carril completo, el carril sigue en Cosecha mientras un sub-patrón suyo lo esté
            base = patron.split("|", 1)[1]
            est = {e["estado"] for _, t, b, _, e in nuevos if t in ("SUB", "LIBRE", "FILTRO") and b == base}
            ev["estado"] = next((x for x in ("COSECHA", "ANTICIPACION") if x in est), "INVERNAL")
            ev["motor"] = "SUB" if ev["estado"] == "COSECHA" else ""
        if patron in activos_360:
            ev["estado"], ev["motor"] = "COSECHA", "360"
        if patron in solo_medir and ev["estado"] == "COSECHA":
            ev["estado"] = "MEDICION"
        nuevos.append((patron, "CARRIL", patron.split("|", 1)[1], titulo_fn(patron), ev))
    cambios, libres_mas, libres_menos = [], [], 0
    for clave, tipo, base, titulo, ev in nuevos:
        _guardar(clave, tipo, base, titulo, ev, ahora)
        viejo = antes.get(clave)
        if not antes or viejo == ev["estado"] or "COSECHA" not in (viejo, ev["estado"]):
            continue
        r = dict(ev)
        if tipo == "LIBRE":                      # muchas condiciones a la vez: van juntas en una sola línea
            if ev["estado"] != "COSECHA":
                libres_menos += 1
                continue
            libres_mas.append((ev["azar"], f"{titulo} ({ev['ganadas']} de {ev['n']})"))
            CFG["exec"]("INSERT INTO desc_eventos (ts, clave, fase, texto) VALUES (?,?,?,?)",
                        (ahora, clave, "COSECHA", f"💵 {titulo} se activa por descubrimiento libre · {txt_renta(r)}"))
            continue
        txt = (f"💵 {titulo} pasa a Cosecha por {txt_motor(r)} · {txt_renta(r)}" if ev["estado"] == "COSECHA"
               else f"❄️ {titulo} pasa a Invernal · {txt_renta(r)}")
        CFG["exec"]("INSERT INTO desc_eventos (ts, clave, fase, texto) VALUES (?,?,?,?)", (ahora, clave, ev["estado"], txt))
        if clave not in avisados:
            cambios.append(txt)
    if libres_mas or libres_menos:
        libres_mas.sort()
        cambios.append(f"🔭 Descubrimiento libre: {len(libres_mas)} condiciones nuevas en Cosecha" +
                       (": " + ", ".join(t for _, t in libres_mas[:5]) if libres_mas else "") +
                       f" · {libres_menos} pasan a observación")
    vivas = {x[0] for x in nuevos}
    for clave in set(antes) - vivas:                # salió de la ventana de días: sin historial reciente, sin Cosecha
        CFG["exec"]("DELETE FROM renta_estados WHERE clave = ?", (clave,))
    if not antes:
        c = [f"{t} ({txt_motor(e)})" for _, tp, _, t, e in nuevos if tp in ("SUB", "CARRIL") and e["estado"] == "COSECHA"
             and e.get("motor") != "SUB"]
        cambios.append("🌾 Primera lectura de los motores con todo el historial · en Cosecha: " + (", ".join(sorted(c)) or
                       "ninguno todavía"))
    return cambios


def fila(clave: str):
    try:
        r = CFG["rows"]("SELECT * FROM renta_estados WHERE clave = ?", (clave,))
        return dict(r[0]) if r else None
    except Exception as e:
        print(f"[RENTA] fila {clave}: {type(e).__name__}: {e}")
        return None


def fraccion(r: dict, cuota: float) -> tuple:
    """(fracción del bankroll, motivo). Medio Kelly con la ventaja demostrada, encogida según la muestra:
    con pocas cerradas casi no se mueve; cada cierre la sube o la baja. None en fracción = queda en el mínimo.
    La detección temprana y el 3 de 3 de un sub-patrón entran siempre con el mínimo."""
    if "MUESTRA" not in str(r.get("motor") or ""):
        return None, "entrada ágil: monto mínimo"
    if r["clv"] is None or int(r["n_clv"] or 0) < RENTA["clv_n"]:
        return None, "CLV todavía en medición: monto mínimo"
    if float(r["clv"]) < 0:
        return None, f"CLV promedio {float(r['clv']) * 100:+.2f}%: monto mínimo"
    O = float(cuota)
    ventaja = (r["ganadas"] - r["n"] * r["requerido"]) / (r["n"] + RENTA["k"])
    p = 1.0 / O + ventaja
    f = max(0.0, 0.5 * (p * O - 1.0) / (O - 1.0))
    return min(RENTA["tope"], f), f"medio Kelly {f:.2%} con {r['n']} cerradas"


def llenar_contexto_historial():
    """Contexto ESPN de las cerradas (usa la red: se llama siempre fuera de la transacción)."""
    _llenar_contexto(sorted(_filas_historial(), key=lambda f: f["commence_utc"]))


def lineas_renta(maximo: int = 14, con_obs: bool = True) -> list:
    filas = [dict(r) for r in CFG["rows"]("SELECT * FROM renta_estados ORDER BY n DESC")]
    out = []
    for icono, est in (("💵 Cosecha", "COSECHA"), ("🔬 Medición", "MEDICION"), ("🔭 Anticipación", "ANTICIPACION"), ("❄️ Invernal", "INVERNAL")):
        grupo = [f for f in filas if f["tipo"] == "SUB" and f["estado"] == est]
        for f in grupo[:maximo if est == "COSECHA" else 6]:
            nota = " · sin monto: tus filtros de Cosecha siguen activos" if est == "MEDICION" else (
                f" · la muestra se completa con {min_de(f['base'])} cerradas; la detección temprana puede abrirlo antes"
                if est == "ANTICIPACION" else f" · abre {txt_motor(f)}" if est == "COSECHA" else "")
            out.append(f"{icono} · {f['titulo']} · {txt_renta(f)}{nota}")
    for f in [f for f in filas if f["tipo"] == "CARRIL" and f["n"] and (f["motor"] == "360" or not f["clave"].startswith("VERT|"))]:
        out.append(f"{'💵' if f['estado'] == 'COSECHA' else '❄️'} Carril {f['titulo']} · {txt_renta(f)}"
                   + (f" · abre {txt_motor(f)}" if f["estado"] == "COSECHA" else ""))
    if con_obs:
        act = sorted([f for f in filas if f["tipo"] == "LIBRE" and f["estado"] == "COSECHA"], key=lambda f: f["azar"])
        prop = sorted([f for f in filas if f["tipo"] == "LIBRE" and f["estado"] == "MEDICION" and f["azar"] is not None],
                      key=lambda f: f["azar"])
        if act:
            out.append(f"🔭 Descubrimiento libre: {len(act)} condiciones activas de "
                       f"{sum(1 for f in filas if f['tipo'] == 'LIBRE')} que se miden a la vez. Las más firmes:")
        for f in act[:8]:
            out.append(f"💵 {f['titulo']} · {txt_renta(f)} · la suerte sola lo daría {f['azar']:.1%} de las veces")
        for f in prop[:5]:
            out.append(f"🔬 Propuesta en medición · {f['titulo']} · {txt_renta(f)} · la suerte sola lo daría {f['azar']:.1%}")
    return out
