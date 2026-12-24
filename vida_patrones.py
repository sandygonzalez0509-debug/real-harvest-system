# vida_patrones.py · Real Harvest · Capa de Vida y Régimen de Patrones · V4.5.5 (23 dic 2026)
# V4.5.5 (norte de Sandy: la cuota que termina ganadora en el marcador final):
#  · V4.5.5: cada entrada guarda el motor que la abrió (3 de 3 · 360°, detección temprana o muestra).
#  · La vida se sigue por carril 360° o por sub-patrón. Termina cuando su resultado deja de cumplir (neto en USD y acierto), no por el CLV.
#  · El CLV en contra marca AJUSTE (monto mínimo) y ya no cierra la vida del patrón.
#  · Cada entrada guarda el neto del patrón, su acierto y lo que pedía la cuota. El historial anterior se conserva.
#  · Una entrada que la Llave 2 frenó sale de la cuenta: no llevó dinero.
#  · Este archivo anota; la decisión se toma en renta_estados (cierre unificado de main.py) y aquí llega ya tomada.
# vida_patrones.py · Real Harvest · Capa de Vida y Régimen de Patrones · V1.2 (15 dic 2026)
# V1.2: 🔁 memoria de la última racha en Telegram al re-graduarse un patrón (idea de Sandy).
# Módulo 100% aditivo: solo mide y anota. No cambia montos, filtros, Escudo, Regla Maestra 360°
# ni la hibernación al primer fallo. main.py V4.3.8 lo llama en 6 puntos.
# Guarda en DATA_DIR (/var/data/v2): vida_patrones.csv, giros.csv y vida_estado.json

import os
import csv
import json
import statistics
import threading
from datetime import datetime
from zoneinfo import ZoneInfo

MIAMI = ZoneInfo("America/New_York")
_LOCK = threading.Lock()
RUTAS = {}
VERSION = "4.5.5"

VENTANA = 5            # últimas entradas medidas para M5
MIN_VENTANA = 3        # mínimo de medidas para calcular M5
NEGATIVAS_AJUSTE = 3   # M5 < 0 y N5 >= 3 → AJUSTE (el mercado ya se ajustó)
VIDAS_MIN_MEDIANA = 5  # vidas cerradas para mostrar la vida típica por patrón

CAMPOS_VIDA = [
    "id_senal", "codigo_patron", "liga", "mercado", "angulo",
    "fecha_graduacion", "fecha_entrada", "n_entrada", "dias_desde_graduacion",
    "dia_semana", "cuota_entrada", "ventaja_entrada", "monto",
    "cuota_cierre", "clv_cierre", "clv_lado_opuesto", "lectura_capa_e",
    "marcador_final", "resultado", "ganancia",
    "clv_patron", "m5", "n5", "estado",
    "ultima_racha_entradas", "ultima_racha_dias", "ultima_racha_roi",
    "neto_patron_usd", "acierto_patron", "acierto_que_pide_la_cuota", "motor",
]
CAMPOS_GIROS = [
    "fecha", "codigo_patron", "liga", "mercado", "angulo", "motivo",
    "n_entrada_del_giro", "dias_de_vida", "clv_patron_final", "m5",
    "ventaja_entrada_promedio", "clv_cierre_promedio",
    "clv_angulo_opuesto_promedio", "roi_efectivo",
    "ultima_racha_entradas", "ultima_racha_dias", "ultima_racha_roi",
    "neto_real_usd", "detalle",
]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def configurar(data_dir=None):
    d = (data_dir or os.getenv("DATA_DIR") or "/var/data/v2").strip()
    RUTAS.update(dir=d, vida=os.path.join(d, "vida_patrones.csv"), giros=os.path.join(d, "giros.csv"),
                 estado=os.path.join(d, "vida_estado.json"))


configurar()


# ---------- utilidades ----------
def _ahora():
    return datetime.now(MIAMI)


def _pct(x):
    return "" if x is None else f"{float(x) * 100:+.2f}%"


def _prom(lista):
    vals = [float(v) for v in lista if v is not None]
    return sum(vals) / len(vals) if vals else None


def _cargar():
    if os.path.exists(RUTAS["estado"]):
        try:
            with open(RUTAS["estado"], "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"vivos": {}, "pendientes": {}, "vidas": [], "ciclos": {}}


def _guardar(e):
    os.makedirs(RUTAS["dir"], exist_ok=True)
    tmp = RUTAS["estado"] + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(e, f, ensure_ascii=False, indent=1)
    os.replace(tmp, RUTAS["estado"])


def _anexar(ruta, campos, fila):
    os.makedirs(RUTAS["dir"], exist_ok=True)
    if os.path.exists(ruta):
        with open(ruta, encoding="utf-8", newline="") as f:
            lector = csv.DictReader(f)
            viejos = lector.fieldnames or []
            filas = list(lector) if (viejos != campos and set(viejos) <= set(campos)) else None
        if filas is not None and viejos:        # solo se suman columnas: se conserva todo en el mismo archivo
            with open(ruta + ".tmp", "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=campos)
                w.writeheader()
                w.writerows({k: x.get(k) or "" for k in campos} for x in filas)
            os.replace(ruta + ".tmp", ruta)
        elif viejos and viejos != campos:
            os.replace(ruta, ruta.replace(".csv", f"_anterior_{_ahora():%Y%m%d%H%M}.csv"))
    nuevo = not os.path.exists(ruta)
    with open(ruta, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        if nuevo:
            w.writeheader()
        w.writerow({k: fila.get(k, "") for k in campos})


def _dias(p, cuando=None):
    g = datetime.fromisoformat(p["fecha_graduacion"]).date()
    return max(0, ((cuando or _ahora()).date() - g).days)


def _m5_n5(clvs):
    ult = [float(c) for c in clvs if c is not None][-VENTANA:]
    neg = sum(1 for c in ult if c < 0)
    if len(ult) < MIN_VENTANA:
        return None, neg
    return sum(ult) / len(ult), neg


def _estado(m5, n5, resultado):
    if m5 is not None and m5 < 0 and n5 >= NEGATIVAS_AJUSTE:
        return "AJUSTE"
    if resultado == "DIFERENTE":
        return "VARIANZA"
    return "VIGENTE"


def _estado_real(regla, resultado):
    """V4.5.5: primero el resultado del patrón; el CLV solo dice si el monto se queda en el mínimo."""
    if not regla.get("cosecha"):
        return "INVERNAL"
    if regla.get("clv") is not None and float(regla["clv"]) < 0:
        return "AJUSTE"
    return "VARIANZA" if resultado == "DIFERENTE" else "VIGENTE"


def _racha_campos(p):
    r = p.get("ultima_racha") if p else None
    if not r:
        return {"ultima_racha_entradas": "PRIMERA", "ultima_racha_dias": "", "ultima_racha_roi": ""}
    return {"ultima_racha_entradas": r["entradas"], "ultima_racha_dias": r["dias"],
            "ultima_racha_roi": _pct(r.get("roi"))}


def _racha_txt(p):
    r = p.get("ultima_racha") if p else None
    if not r:
        return "🔁 Primera racha en Telegram"
    roi = f" · ROI {_pct(r.get('roi'))}" if r.get("roi") is not None else ""
    return (f"🔁 Última racha en Telegram: {r['entradas']} {'entrada' if r['entradas'] == 1 else 'entradas'} · "
            f"{r['dias']} {'día' if r['dias'] == 1 else 'días'}{roi}")


# ---------- consultas ----------
def vivo(codigo):
    return codigo in _cargar()["vivos"]


def vivos():
    return list(_cargar()["vivos"].keys())


def pendientes():
    """{id_senal: {"codigo", "tabla", ...}} entradas 💵 enviadas que todavía no cierran."""
    return dict(_cargar()["pendientes"])


# ---------- 1) graduación (3 de 3 llega a Telegram) ----------
def registrar_graduacion(codigo, liga, mercado, angulo, clvs_graduacion, nota=""):
    """codigo: el patrón de la Regla Maestra 360° (VERT|NCAAB|TOTALS, ESPEJO|…, MOD|FLUJO…).
    angulo: DIRECTO / OPUESTO / CAPA_E / CAPA_E_OPUESTO. clvs en fracción (0.021 = +2.1%)."""
    with _LOCK:
        e = _cargar()
        if codigo in e["vivos"]:
            return False
        previa = (e.get("ciclos") or {}).get(codigo)
        e["vivos"][codigo] = {
            "ultima_racha": previa,
            "liga": liga, "mercado": mercado, "angulo": angulo,
            "fecha_graduacion": _ahora().isoformat(), "nota": nota,
            "entradas": 0, "clvs": [float(c) for c in clvs_graduacion if c is not None],
            "ventajas": [], "clvs_entradas": [], "clvs_opuesto": [],
            "monto_total": 0.0, "ganancia_total": 0.0,
            "estado": "VIGENTE", "vida_cerrada": False,
        }
        _guardar(e)
        return True


# ---------- 2) alerta 💵 COSECHA ----------
def linea_tarjeta(codigo, regla=None):
    """Línea para la tarjeta ANTES de enviarla (muestra el número de la entrada que sale ahora)."""
    p = _cargar()["vivos"].get(codigo)
    if not p and regla and str(codigo).startswith(("LIB|", "FIL|")):      # V4.5.5: primera señal de una condición libre
        p = {"entradas": 0, "clvs": [], "estado": "NUEVO", "fecha_graduacion": _ahora().isoformat()}
    if not p:
        return ""
    if regla:       # V4.5.5: primero lo que el patrón gana en el marcador, después el CLV
        clv = f"{_pct(regla['clv'])}" if regla.get("clv") is not None else "en medición"
        return ((f"⚙️ Motor: {regla['motor']}\n" if regla.get("motor") else "") +
                f"🏁 Resultado del patrón: {regla['ganadas']} ganadas de {regla['n']} · acierto {regla['acierto'] * 100:.1f}% "
                f"(la cuota pide {regla['pedido'] * 100:.1f}%) · neto {regla['neto_usd']:+,.2f} USD a unidad fija\n"
                f"📈 CLV del patrón: {clv} · Entrada #{p['entradas'] + 1} · Día {_dias(p) + 1} · {p['estado']}\n{_racha_txt(p)}")
    medidas = len([c for c in p["clvs"] if c is not None])
    return (f"📈 CLV del patrón: {_pct(_prom(p['clvs']))} ({medidas} medidas) · "
            f"Entrada #{p['entradas'] + 1} · Día {_dias(p) + 1} · {p['estado']}\n{_racha_txt(p)}")


def registrar_entrada(id_senal, codigo, tabla, cuota_txt, ventaja_entrada, monto, liga="", motor=""):
    """Llamar solo cuando la alerta 💵 salió a Telegram. tabla: signals / sombra / flujo / combinadas."""
    with _LOCK:
        e = _cargar()
        p = e["vivos"].get(codigo)
        if p is None or str(id_senal) in e["pendientes"]:
            return False
        p["entradas"] += 1
        e["pendientes"][str(id_senal)] = {
            "codigo": codigo, "tabla": tabla, "n_entrada": p["entradas"],
            "fecha_entrada": _ahora().isoformat(), "cuota_entrada": str(cuota_txt),
            "ventaja_entrada": None if ventaja_entrada is None else float(ventaja_entrada),
            "monto": float(monto or 0.0), "liga": liga or p["liga"],
            "mercado": p["mercado"], "angulo": p["angulo"], "ultima_racha": p.get("ultima_racha"), "motor": motor,
        }
        _guardar(e)
        return True


# ---------- 3) cierre de la jugada ----------
def cerrar_entrada(id_senal, resultado, ganancia, clv=None, cuota_cierre="", marcador="",
                   clv_lado_opuesto=None, lectura_capa_e="", regla=None):
    """resultado: GANADA / DIFERENTE / PUSH / SIN DATO. clv en fracción (None si no se midió:
    se anota, pero no mueve M5, igual que la validación estricta de la V4.3.2).
    regla (V4.5.5): {"cosecha", "neto_usd", "acierto", "pedido", "clv"} del patrón, ya calculado con este cierre."""
    with _LOCK:
        e = _cargar()
        pend = e["pendientes"].pop(str(id_senal), None)
        if pend is None:
            return None
        p = e["vivos"].get(pend["codigo"])
        if p is None:
            p = {"liga": pend.get("liga", ""), "mercado": pend.get("mercado", ""), "angulo": pend.get("angulo", ""),
                 "ultima_racha": pend.get("ultima_racha"),
                 "fecha_graduacion": pend["fecha_entrada"], "clvs": [], "estado": "HIBERNADO"}
            vivo_ = False
        else:
            vivo_ = True
        if vivo_:
            if resultado in ("GANADA", "DIFERENTE"):
                p["clvs"].append(None if clv is None else float(clv))
                p["clvs_entradas"].append(None if clv is None else float(clv))
            if pend.get("ventaja_entrada") is not None:
                p["ventajas"].append(pend["ventaja_entrada"])
            if clv_lado_opuesto is not None:
                p["clvs_opuesto"].append(float(clv_lado_opuesto))
            if resultado in ("GANADA", "DIFERENTE", "PUSH"):
                p["monto_total"] += pend["monto"]
                p["ganancia_total"] += float(ganancia or 0.0)
        m5, n5 = _m5_n5(p["clvs"])
        estado_prev = p["estado"]
        if vivo_ and resultado in ("GANADA", "DIFERENTE"):
            p["estado"] = _estado_real(regla, resultado) if regla else _estado(m5, n5, resultado)
        f_ent = datetime.fromisoformat(pend["fecha_entrada"])
        _anexar(RUTAS["vida"], CAMPOS_VIDA, {
            "id_senal": id_senal, "codigo_patron": pend["codigo"],
            "liga": pend.get("liga") or p["liga"], "mercado": p["mercado"], "angulo": p["angulo"],
            "fecha_graduacion": p["fecha_graduacion"][:10],
            "fecha_entrada": pend["fecha_entrada"][:16].replace("T", " "),
            "n_entrada": pend["n_entrada"],
            "dias_desde_graduacion": _dias(p, f_ent),
            "dia_semana": DIAS[f_ent.weekday()],
            "cuota_entrada": pend["cuota_entrada"],
            "ventaja_entrada": _pct(pend.get("ventaja_entrada")),
            "monto": f'{pend["monto"]:.2f}',
            "cuota_cierre": cuota_cierre or "",
            "clv_cierre": _pct(clv),
            "clv_lado_opuesto": _pct(clv_lado_opuesto),
            "lectura_capa_e": lectura_capa_e or "", "marcador_final": marcador or "",
            "resultado": resultado, "ganancia": f"{float(ganancia or 0.0):.2f}",
            "clv_patron": _pct(_prom(p["clvs"])), "m5": _pct(m5), "n5": n5,
            "estado": p["estado"],
            **_racha_campos(p),
            "neto_patron_usd": f"{float(regla['neto_usd']):+.2f}" if regla else "",
            "acierto_patron": f"{regla['acierto'] * 100:.1f}%" if regla else "",
            "acierto_que_pide_la_cuota": f"{regla['pedido'] * 100:.1f}%" if regla else "",
            "motor": pend.get("motor", ""),
        })
        if vivo_ and not regla and p["estado"] == "AJUSTE" and estado_prev != "AJUSTE":
            _giro(e, pend["codigo"], p, "AJUSTE", m5)
        _guardar(e)
        return p["estado"]


def anular_entrada(id_senal):
    """V4.5.5: la Llave 2 bajó esta señal a Invernal antes del partido, así que no cuenta como entrada."""
    with _LOCK:
        e = _cargar()
        pend = e["pendientes"].pop(str(id_senal), None)
        if pend is None:
            return False
        p = e["vivos"].get(pend["codigo"])
        if p:
            p["entradas"] = max(0, p["entradas"] - 1)
        _guardar(e)
        return True


# ---------- 4) pase a Invernal (la decisión ya viene tomada de main.py) ----------
def registrar_hibernacion(codigo, motivo="FALLO", detalle=""):
    """Se llama cuando el ecosistema ya pasó el patrón a Invernal. Solo anota; no decide nada."""
    with _LOCK:
        e = _cargar()
        p = e["vivos"].pop(codigo, None)
        if p is None:
            return False
        m5, _ = _m5_n5(p["clvs"])
        _giro(e, codigo, p, motivo, m5, detalle)
        _guardar(e)
        return True


def _giro(e, codigo, p, motivo, m5, detalle=""):
    roi = p["ganancia_total"] / p["monto_total"] if p["monto_total"] else None
    _anexar(RUTAS["giros"], CAMPOS_GIROS, {
        "fecha": _ahora().strftime("%Y-%m-%d %H:%M"), "codigo_patron": codigo,
        "liga": p["liga"], "mercado": p["mercado"], "angulo": p["angulo"],
        "motivo": motivo, "n_entrada_del_giro": p["entradas"],
        "dias_de_vida": _dias(p) + 1,
        "clv_patron_final": _pct(_prom(p["clvs"])), "m5": _pct(m5),
        "ventaja_entrada_promedio": _pct(_prom(p["ventajas"])),
        "clv_cierre_promedio": _pct(_prom(p["clvs_entradas"])),
        "clv_angulo_opuesto_promedio": _pct(_prom(p["clvs_opuesto"])),
        "roi_efectivo": _pct(roi),
        **_racha_campos(p),
        "neto_real_usd": f"{p['ganancia_total']:+.2f}", "detalle": detalle,
    })
    if motivo != "AJUSTE":
        # el ciclo completo en Telegram queda como "última racha" para su próxima graduación
        e.setdefault("ciclos", {})[codigo] = {"entradas": p["entradas"], "dias": _dias(p) + 1, "roi": roi,
                                              "cerro": _ahora().strftime("%Y-%m-%d")}
    if not p.get("vida_cerrada"):
        p["vida_cerrada"] = True
        e["vidas"].append({"codigo": codigo, "entradas": p["entradas"], "dias": _dias(p) + 1,
                           "motivo": motivo})


# ---------- 5) balance de las 4 AM ----------
def lineas_balance(titulo=lambda c: c):
    e = _cargar()
    L = []
    if e["vivos"]:
        for cod, p in e["vivos"].items():
            m5, _ = _m5_n5(p["clvs"])
            roi = p["ganancia_total"] / p["monto_total"] if p["monto_total"] else None
            L.append(f"{titulo(cod)} · Entrada #{p['entradas']} · Día {_dias(p) + 1} · "
                     f"neto real {p['ganancia_total']:+,.2f} USD · CLV {_pct(_prom(p['clvs']))} · M5 {_pct(m5) or '—'} · "
                     f"ROI efectivo {_pct(roi) or '—'} · {p['estado']} · {_racha_txt(p)}")
    else:
        L.append("Sin patrones vivos en 💵 Cosecha ahora mismo.")
    hoy = _ahora().date()
    if os.path.exists(RUTAS["giros"]):
        with open(RUTAS["giros"], encoding="utf-8") as f:
            giros = [g for g in csv.DictReader(f)
                     if (hoy - datetime.strptime(g["fecha"][:10], "%Y-%m-%d").date()).days <= 1]
        for g in giros:
            L.append(f"Giro · {titulo(g['codigo_patron'])} · {g['motivo']} en la entrada #{g['n_entrada_del_giro']} · "
                     f"día {g['dias_de_vida']} · CLV {g['clv_patron_final']} · ROI efectivo {g['roi_efectivo'] or '—'}")
    por = {}
    for v in e["vidas"]:
        por.setdefault(v["codigo"], []).append(v)
    for cod, vidas in sorted(por.items()):
        if len(vidas) >= VIDAS_MIN_MEDIANA:
            me = statistics.median(x["entradas"] for x in vidas)
            md = statistics.median(x["dias"] for x in vidas)
            L.append(f"Vida típica · {titulo(cod)}: {me:g} entradas · {md:g} días ({len(vidas)} vidas)")
    return L


# ---------- 6) archivos para el CSV de la noche / Google Sheet ----------
def archivos_export():
    return [r for r in (RUTAS["vida"], RUTAS["giros"]) if os.path.exists(r)]
