"""
fuentes.py · Real Harvest Radar · Capa de datos $0 para la Llave 2
-----------------------------------------------------------------
Llena las 19 variables de la Llave 2 ANTES de que se dispare su búsqueda web.
No toca la lógica de la V3.9.3: main.py solo llama a preparar_llave2() después
del filtro de ventaja, y a etiquetar_llave2() después del veredicto.

Fuentes (todas $0):
  • ESPN (site.api.espn.com, sin clave): calendario, ficha del partido, árbitros,
    estadio, TV, récords, calendario de cada equipo (descanso, viaje, racha, revancha)
    y lesiones de NBA / NFL / NHL / MLB.
  • CollegeBasketballData (clave gratis, 1,000 consultas/mes): 3 consultas al día
    (stats de equipo, ratings ajustados, stats de jugadores) ≈ 90 al mes.
  • Covers + RotoWire (páginas abiertas): lesiones de NCAAB, caché de 15 min (V4.1).
  • Google News RSS: incentivos, presión, entrenador, rivalidad, contratos,
    suspensiones e investigaciones (titulares como evidencia).
  • Open-Meteo: clima solo en deportes al aire libre.
  • Apify: APAGADO (fase 2). Se enciende con APIFY_ACTIVO=1 y APIFY_TOKEN.
  • V4.5 (19 dic 2026): contexto_partido() → viene de derrota y back-to-back por equipo, para el Descubridor.

Variables de entorno en Render:
  DATA_DIR=/var/data/v2      (ya la tienes)
  CBBD_API_KEY=<tu clave gratis de collegebasketballdata.com/key>
  CBBD_SEASON=2027
  APIFY_ACTIVO=0             (opcional, fase 2)
"""

from __future__ import annotations

import datetime as dt
import difflib
import json
import logging
import os
import re
import sqlite3
import time
import unicodedata
from typing import Any
from urllib.parse import quote_plus
from xml.etree import ElementTree

import requests
from bs4 import BeautifulSoup

log = logging.getLogger("fuentes")

# ───────────────────────────── Configuración ─────────────────────────────
DATA_DIR = os.getenv("DATA_DIR", "/var/data/v2")
DB_PATH = os.path.join(DATA_DIR, "fuentes_cache.sqlite")
CBBD_KEY = os.getenv("CBBD_API_KEY", "").strip()
CBBD_SEASON = int(os.getenv("CBBD_SEASON", "2027"))
CBBD_BASE = "https://api.collegebasketballdata.com"
APIFY_ACTIVO = os.getenv("APIFY_ACTIVO", "0") == "1"
APIFY_TOKEN = os.getenv("APIFY_TOKEN", "").strip()
TIMEOUT = 15
UA = {"User-Agent": "Mozilla/5.0 (compatible; RealHarvestRadar/1.0)"}

# Tiempo de vida del caché (segundos)
TTL = {
    "scoreboard": 15 * 60,
    "summary": 60 * 60,
    "schedule": 24 * 3600,
    "cbbd": 24 * 3600,
    "lesiones": 15 * 60,         # V4.1: Covers, RotoWire y ESPN cada 15 min (Capa N antes de la biblioteca)
    "noticias": 2 * 3600,
    "clima": 3 * 3600,
    "geo": 30 * 24 * 3600,
}

# Deporte de The Odds API → ruta de ESPN
ESPN_PATH = {
    "basketball_ncaab": "basketball/mens-college-basketball",
    "basketball_nba": "basketball/nba",
    "americanfootball_nfl": "football/nfl",
    "americanfootball_ncaaf": "football/college-football",
    "icehockey_nhl": "hockey/nhl",
    "baseball_mlb": "baseball/mlb",
    "soccer_epl": "soccer/eng.1",
    "soccer_spain_la_liga": "soccer/esp.1",
    "soccer_uefa_champs_league": "soccer/uefa.champions",
    "soccer_italy_serie_a": "soccer/ita.1",
    "soccer_germany_bundesliga": "soccer/ger.1",
    "soccer_france_ligue_one": "soccer/fra.1",
    "soccer_usa_mls": "soccer/usa.1",
}
ESPN_GROUPS = {"basketball_ncaab": "50", "americanfootball_ncaaf": "80"}  # toda la División I / FBS
ESPN_LESIONES = {"basketball_nba", "americanfootball_nfl", "icehockey_nhl", "baseball_mlb"}
BAJO_TECHO = ("basketball_", "icehockey_")

# TV: estas plataformas NO cuentan como televisión nacional aunque ESPN las marque "national"
STREAMING = {
    "espn+", "espn plus", "espn+ ppv", "b1g+", "acc network extra", "accnx", "secn+",
    "sec network+", "big 12 now", "flohoops", "flosports", "pac-12 insider", "mw network",
    "mountain west network", "the cw app", "youtube", "team1sports", "nec front row",
    "summit league network", "patriot league network", "ivy league network",
}

# Ciudades de altura (≥ ~1,200 m) para la variable de altitud
ALTURA_M = {
    "denver": 1609, "boulder": 1655, "fort collins": 1525, "colorado springs": 1840,
    "usaf academy": 2210, "air force academy": 2210, "greeley": 1430, "laramie": 2184,
    "albuquerque": 1619, "provo": 1387, "orem": 1390, "salt lake city": 1288,
    "logan": 1382, "ogden": 1310, "cedar city": 1780, "flagstaff": 2106,
    "bozeman": 1461, "reno": 1373, "pocatello": 1360, "mexico city": 2240,
    "ciudad de mexico": 2240, "bogota": 2640, "quito": 2850, "la paz": 3640,
}

# Las 19 variables EXACTAS de la Llave 2 (VARIABLES_B en main.py V3.9.3)
VARIABLES = [
    ("lesiones", "Lesiones"),
    ("rotaciones", "Rotaciones"),
    ("incentivos", "Incentivos"),
    ("presion_reputacional", "Presión reputacional"),
    ("rivalidad", "Rivalidad"),
    ("patron_coach", "Patrón del coach"),
    ("memoria_jugador", "Memoria del jugador"),
    ("espectaculo_taquilla", "Espectáculo y taquilla"),
    ("altitud_cancha", "Altitud y cancha"),
    ("viaje_zona_horaria", "Viaje y zona horaria"),
    ("partido_trampa", "Partido trampa"),
    ("continuidad_plantel", "Continuidad del plantel"),
    ("coach_nuevo", "Coach nuevo o interino"),
    ("torneo_neutral", "Torneo neutral"),
    ("arbitros", "Árbitros"),
    ("dependencia_triple", "Dependencia del triple"),
    ("examenes", "Exámenes"),
    ("movimiento_linea", "Movimiento de línea"),
    ("otra", "Otra anomalía"),
]

# Palabras clave de titulares → variable
CLAVES_NOTICIAS = {
    "coach_nuevo": ["interim coach", "interim head coach", "new coach", "first-year coach", "first season",
                    "fired", "dismissed", "resigned", "coaching change", "hot seat"],
    "otra": ["suspended", "suspension", "ineligible", "eligibility", "investigation", "point shaving",
             "point-shaving", "betting scandal", "fbi", "federal", "indicted", "bribe", "integrity",
             "match fixing", "game fixing", "gambling probe", "sanction", "violation"],
    "rivalidad": ["rivalry", "rival", "revenge", "rematch", "grudge"],
    "presion_reputacional": ["upset", "embarrass", "losing streak", "skid", "slump", "criticism",
                             "booed", "blowout loss", "worst start"],
    "incentivos": ["ranked", "top 25", "bubble", "seeding", "clinch", "first place", "standings",
                   "qualify", "relegation", "title race"],
    "continuidad_plantel": ["transfer portal", "transfers", "returning starters", "roster turnover",
                            "newcomers"],
    "examenes": ["finals week", "final exams", "exam break", "semester break"],
}


# ───────────────────────────── Caché en disco ─────────────────────────────
def _db() -> sqlite3.Connection:
    os.makedirs(DATA_DIR, exist_ok=True)
    con = sqlite3.connect(DB_PATH, timeout=10)
    con.execute("CREATE TABLE IF NOT EXISTS cache (k TEXT PRIMARY KEY, t REAL, v TEXT)")
    return con


def cache_get(k: str, ttl: int, permitir_viejo: bool = False) -> Any:
    try:
        con = _db()
        row = con.execute("SELECT t, v FROM cache WHERE k=?", (k,)).fetchone()
        con.close()
    except Exception as e:  # el disco nunca debe tumbar el radar
        log.warning("caché no disponible: %s", e)
        return None
    if not row:
        return None
    t, v = row
    if permitir_viejo or time.time() - t <= ttl:
        return json.loads(v)
    return None


def cache_set(k: str, v: Any) -> None:
    try:
        con = _db()
        con.execute("INSERT OR REPLACE INTO cache (k, t, v) VALUES (?,?,?)",
                    (k, time.time(), json.dumps(v)))
        con.commit()
        con.close()
    except Exception as e:
        log.warning("no se pudo guardar caché: %s", e)


def _traer(url: str, ttl: int, params: dict | None = None, headers: dict | None = None,
           tipo: str = "json") -> Any:
    """Lee del caché; si venció, consulta. Si la consulta falla, devuelve lo último guardado."""
    k = f"{tipo}|{url}|{json.dumps(params or {}, sort_keys=True)}"
    viejo = cache_get(k, ttl)
    if viejo is not None:
        return viejo
    try:
        r = requests.get(url, params=params, headers={**UA, **(headers or {})}, timeout=TIMEOUT)
        r.raise_for_status()
        data = r.json() if tipo == "json" else r.text
        cache_set(k, data)
        return data
    except Exception as e:
        log.warning("fuente sin respuesta %s: %s", url, e)
        return cache_get(k, ttl, permitir_viejo=True)


# ───────────────────────────── Utilidades ─────────────────────────────
def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = s.replace("&", " and ").replace("mt.", "mount").replace("st.", "st")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _parecido(a: str, b: str) -> float:
    a, b = _norm(a), _norm(b)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    ta, tb = set(a.split()), set(b.split())
    jac = len(ta & tb) / max(1, len(ta | tb))
    return max(jac, difflib.SequenceMatcher(None, a, b).ratio())


def _mejor(nombre: str, candidatos: dict[str, Any], minimo: float = 0.62) -> Any:
    mejor, puntos = None, 0.0
    for clave, valor in candidatos.items():
        p = _parecido(nombre, clave)
        if p > puntos:
            mejor, puntos = valor, p
    return mejor if puntos >= minimo else None


def _fecha(iso: str) -> dt.datetime:
    return dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))


def _ahora() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


# ───────────────────────────── ESPN ─────────────────────────────
def _espn_url(sport: str, resto: str) -> str:
    return f"https://site.api.espn.com/apis/site/v2/sports/{ESPN_PATH[sport]}/{resto}"


def espn_scoreboard(sport: str, yyyymmdd: str) -> dict:
    params = {"dates": yyyymmdd, "limit": 500}
    if sport in ESPN_GROUPS:
        params["groups"] = ESPN_GROUPS[sport]
    return _traer(_espn_url(sport, "scoreboard"), TTL["scoreboard"], params) or {}


def espn_evento(sport: str, home: str, away: str, commence_iso: str) -> dict | None:
    """Encuentra el partido de The Odds API dentro del calendario de ESPN."""
    if sport not in ESPN_PATH:
        return None
    inicio = _fecha(commence_iso)
    fechas = {(inicio + dt.timedelta(hours=h)).strftime("%Y%m%d") for h in (-6, 0)}
    mejor, puntos = None, 0.0
    for f in fechas:
        for ev in espn_scoreboard(sport, f).get("events", []):
            comp = (ev.get("competitions") or [{}])[0]
            equipos = {c.get("homeAway"): c.get("team", {}) for c in comp.get("competitors", [])}
            if "home" not in equipos or "away" not in equipos:
                continue

            def nombres(t):
                return [t.get("displayName", ""), f"{t.get('location', '')} {t.get('name', '')}",
                        t.get("shortDisplayName", "")]
            ph = max(_parecido(home, n) for n in nombres(equipos["home"]))
            pa = max(_parecido(away, n) for n in nombres(equipos["away"]))
            p = (ph + pa) / 2
            if min(ph, pa) >= 0.55 and p > puntos:
                mejor, puntos = ev, p
    return mejor


def espn_summary(sport: str, event_id: str) -> dict:
    return _traer(_espn_url(sport, "summary"), TTL["summary"], {"event": event_id}) or {}


def espn_calendario_equipo(sport: str, team_id: str) -> list[dict]:
    data = _traer(_espn_url(sport, f"teams/{team_id}/schedule"), TTL["schedule"]) or {}
    return data.get("events", [])


def espn_lesiones_liga(sport: str) -> dict[str, list[dict]]:
    """Lesiones oficiales de ESPN para NBA / NFL / NHL / MLB → {equipo: [bajas]}."""
    if sport not in ESPN_LESIONES:
        return {}
    data = _traer(_espn_url(sport, "injuries"), TTL["lesiones"]) or {}
    out: dict[str, list[dict]] = {}
    for eq in data.get("injuries", []):
        nombre = eq.get("displayName") or eq.get("team", {}).get("displayName", "")
        bajas = []
        for i in eq.get("injuries", []):
            bajas.append({
                "jugador": (i.get("athlete") or {}).get("displayName", ""),
                "estado": i.get("status", ""),
                "detalle": i.get("shortComment") or i.get("longComment", ""),
                "fecha": i.get("date", ""),
                "fuente": "ESPN",
            })
        if nombre:
            out[nombre] = bajas
    return out


def es_tv_nacional(broadcasts: list) -> tuple[bool, list[str]]:
    """True solo si hay una cadena nacional real (ESPN+ y similares quedan fuera)."""
    cadenas = []
    for b in broadcasts or []:
        mercado = (b.get("market") or "")
        if isinstance(mercado, dict):
            mercado = mercado.get("type", "")
        nombres = b.get("names") or [((b.get("media") or {}).get("shortName") or "")]
        for n in nombres:
            if n and str(mercado).lower() == "national" and n.strip().lower() not in STREAMING:
                cadenas.append(n.strip())
    return bool(cadenas), cadenas


def _resultado_evento(ev: dict, team_id: str) -> dict | None:
    comp = (ev.get("competitions") or [{}])[0]
    if not (comp.get("status", {}).get("type", {}).get("completed")):
        return None
    yo = rival = None
    for c in comp.get("competitors", []):
        if str(c.get("id") or c.get("team", {}).get("id")) == str(team_id):
            yo = c
        else:
            rival = c
    if not yo or not rival:
        return None

    def pts(c):
        s = c.get("score")
        s = s.get("value") if isinstance(s, dict) else s
        try:
            return float(s)
        except (TypeError, ValueError):
            return None
    venue = comp.get("venue", {}).get("address", {})
    return {
        "fecha": _fecha(ev["date"]),
        "gano": bool(yo.get("winner")),
        "local": yo.get("homeAway") == "home",
        "neutral": bool(comp.get("neutralSite")),
        "rival_id": str(rival.get("id") or rival.get("team", {}).get("id")),
        "rival": rival.get("team", {}).get("displayName", ""),
        "pts": pts(yo), "pts_rival": pts(rival),
        "ciudad": venue.get("city", ""), "estado": venue.get("state", ""),
    }


def historial_equipo(sport: str, team_id: str, antes_de: dt.datetime) -> list[dict]:
    res = []
    for ev in espn_calendario_equipo(sport, team_id):
        r = _resultado_evento(ev, team_id)
        if r and r["fecha"] < antes_de:
            res.append(r)
    return sorted(res, key=lambda x: x["fecha"])


# ───────────────────────────── Lesiones NCAAB ($0) ─────────────────────────────
def covers_ncaab() -> dict[str, list[dict]]:
    html = _traer("https://www.covers.com/sport/basketball/ncaab/injuries", TTL["lesiones"],
                  tipo="html")
    if not html:
        return {}
    soup = BeautifulSoup(html, "html.parser")
    out: dict[str, list[dict]] = {}
    for tabla in soup.find_all("table"):
        equipo = ""
        for s in tabla.find_all_previous(string=True, limit=40):
            t = s.strip()
            if not t or re.fullmatch(r"\(\d+\)", t) or t.lower().startswith("no injuries"):
                continue
            if len(t) > 3 and not re.search(r"player|pos|status", t, re.I):
                equipo = t
                break
        if not equipo:
            continue
        bajas: list[dict] = []
        for tr in tabla.find_all("tr"):
            celdas = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
            if not celdas or celdas[0].lower().startswith("no injuries"):
                continue
            if len(celdas) >= 3 and celdas[0]:
                bajas.append({"jugador": re.sub(r"\s+", " ", celdas[0]).strip(), "pos": celdas[1],   # V4.2: sin espacios de más
                              "estado": re.sub(r"\s+", " ", celdas[2]),
                              "detalle": "", "fuente": "Covers"})
            elif len(celdas) == 1 and bajas:  # fila de descripción debajo del jugador
                bajas[-1]["detalle"] = celdas[0][:300]
        if bajas:
            out[equipo] = bajas
    return out


def rotowire_ncaab() -> dict[str, list[dict]]:
    html = _traer("https://www.rotowire.com/cbasketball/news.php?view=injuries",
                  TTL["lesiones"], tipo="html")
    if not html:
        return {}
    soup = BeautifulSoup(html, "html.parser")
    out: dict[str, list[dict]] = {}
    vistos = set()
    for a in soup.select('a[href*="/cbasketball/player"]'):
        jugador = a.get_text(" ", strip=True)
        if not jugador or jugador in vistos:
            continue
        bloque = a.find_parent(lambda t: t.name in ("div", "li", "article")
                               and len(t.get_text(" ", strip=True)) > 80)
        if not bloque:
            continue
        eq = bloque.select_one('a[href*="/cbasketball/team"]')
        img = bloque.find("img", alt=True)
        equipo = (eq.get_text(" ", strip=True) if eq else "") or (img["alt"] if img else "")
        if not equipo:
            continue
        vistos.add(jugador)
        texto = bloque.get_text(" ", strip=True)
        out.setdefault(equipo, []).append({
            "jugador": re.sub(r"\s+", " ", jugador).strip(), "estado": "",
            "detalle": re.sub(r"\s+", " ", texto)[:300], "fuente": "RotoWire"})
    return out


def apify_ncaab(fecha_yyyy_mm_dd: str) -> dict[str, list[dict]]:
    """FASE 2 · apagado por defecto. Guarda la respuesta cruda para revisarla."""
    if not (APIFY_ACTIVO and APIFY_TOKEN):
        return {}
    k = f"apify|{fecha_yyyy_mm_dd}"
    viejo = cache_get(k, 12 * 3600)
    if viejo is not None:
        return viejo
    try:
        r = requests.post(
            "https://api.apify.com/v2/acts/parseforge~rotowire-scraper/run-sync-get-dataset-items",
            params={"token": APIFY_TOKEN},
            json={"sports": ["college-basketball"], "dates": [fecha_yyyy_mm_dd],
                  "includeTeamInjuries": True},
            timeout=120)
        r.raise_for_status()
        cache_set(k + "|crudo", r.json())
        cache_set(k, {})  # el formato se mapea cuando veamos la primera respuesta real
    except Exception as e:
        log.warning("Apify sin respuesta: %s", e)
    return {}


def lesiones_equipo(sport: str, equipo: str, fecha: str) -> list[dict]:
    if sport in ESPN_LESIONES:
        return _mejor(equipo, espn_lesiones_liga(sport)) or []
    if sport != "basketball_ncaab":
        return []
    bajas: list[dict] = []
    for indice in (covers_ncaab(), rotowire_ncaab(), apify_ncaab(fecha)):
        bajas += _mejor(equipo, indice) or []
    return bajas


def fuentes_lesiones_ok(sport: str) -> bool:
    """Sabemos si la fuente respondió (aunque el equipo no tenga bajas)."""
    if sport in ESPN_LESIONES:
        return bool(espn_lesiones_liga(sport))
    if sport == "basketball_ncaab":
        return bool(covers_ncaab()) or bool(rotowire_ncaab())
    return False


# ───────────────────────────── CollegeBasketballData ─────────────────────────────
def _cbbd(path: str) -> list:
    if not CBBD_KEY:
        return []
    data = _traer(f"{CBBD_BASE}{path}", TTL["cbbd"], {"season": CBBD_SEASON},
                  {"Authorization": f"Bearer {CBBD_KEY}", "accept": "application/json"})
    return data if isinstance(data, list) else []


def _buscar(d: Any, *claves: str) -> Any:
    """Busca la primera clave que exista, aunque esté anidada."""
    if isinstance(d, dict):
        for c in claves:
            if c in d and d[c] not in (None, ""):
                return d[c]
        for v in d.values():
            r = _buscar(v, *claves)
            if r is not None:
                return r
    return None


def cbbd_equipo(equipo: str) -> dict:
    """1 consulta diaria por endpoint, compartida por todos los partidos del día."""
    stats = {(_buscar(x, "team") or ""): x for x in _cbbd("/stats/team/season")}
    ajust = {(_buscar(x, "team") or ""): x for x in _cbbd("/ratings/adjusted")}
    s, a = _mejor(equipo, stats), _mejor(equipo, ajust)
    out = {}
    if s:
        out["ritmo"] = _buscar(s, "pace", "tempo")
        out["posesiones"] = _buscar(s, "possessions")
        ts = s.get("teamStats") or {}
        try:
            t3 = float((ts.get("threePointFieldGoals") or {}).get("attempted"))
            tc = float((ts.get("fieldGoals") or {}).get("attempted"))
            if tc > 0:
                out["triples_pct"] = round(100 * t3 / tc, 1)
        except (TypeError, ValueError):
            pass
    if a:
        out["of_ajustada"] = _buscar(a, "offensiveRating", "offense")
        out["def_ajustada"] = _buscar(a, "defensiveRating", "defense")
        out["neto_ajustado"] = _buscar(a, "netRating", "net")
        out["rank_neto"] = _buscar(a, "ranking", "rank", "netRank")
    return {k: v for k, v in out.items() if v is not None}


def cbbd_rotacion(equipo: str, bajas: list[dict]) -> dict:
    """Top 5 en minutos y si alguno de ellos aparece en el reporte de lesiones."""
    jugadores = [x for x in _cbbd("/stats/player/season")
                 if _parecido(equipo, _buscar(x, "team") or "") >= 0.8]
    if not jugadores:
        return {}

    def minutos(x):
        try:
            return float(_buscar(x, "minutes") or 0)
        except (TypeError, ValueError):
            return 0.0
    top = sorted(jugadores, key=minutos, reverse=True)[:5]
    nombres_top = [(_buscar(x, "name", "athleteName") or "") for x in top]
    golpes = [b["jugador"] for b in bajas
              if any(_parecido(b["jugador"], n) >= 0.75 or
                     _norm(b["jugador"]).split()[-1:] == _norm(n).split()[-1:]
                     for n in nombres_top if n)]
    return {"top5": nombres_top, "bajas_en_top5": golpes}


# ───────────────────────────── Noticias y clima ─────────────────────────────
def noticias_equipo(equipo: str, deporte_txt: str) -> list[dict]:
    q = f'"{equipo}" {deporte_txt} when:7d'
    xml = _traer(f"https://news.google.com/rss/search?q={quote_plus(q)}&hl=en-US&gl=US&ceid=US:en",
                 TTL["noticias"], tipo="html")
    if not xml:
        return []
    try:
        root = ElementTree.fromstring(xml)
    except ElementTree.ParseError:
        return []
    out = []
    for item in root.iter("item"):
        out.append({"titulo": (item.findtext("title") or "").strip(),
                    "link": (item.findtext("link") or "").strip(),
                    "fecha": (item.findtext("pubDate") or "").strip()})
    return out[:25]


def clasificar_noticias(titulares: list[dict]) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for n in titulares:
        t = n["titulo"].lower()
        for var, claves in CLAVES_NOTICIAS.items():
            if any(re.search(rf"\b{re.escape(c)}\b", t) for c in claves):
                out.setdefault(var, []).append(n)
    return out


def clima(ciudad: str, estado: str, inicio: dt.datetime) -> dict | None:
    if not ciudad:
        return None
    geo = _traer("https://geocoding-api.open-meteo.com/v1/search", TTL["geo"],
                 {"name": ciudad, "count": 5, "language": "en"}) or {}
    res = geo.get("results") or []
    if estado:
        res = [r for r in res if estado.lower() in (r.get("admin1", "") + r.get("admin1_code", "")).lower()] or res
    if not res:
        return None
    lat, lon = res[0]["latitude"], res[0]["longitude"]
    dia = inicio.strftime("%Y-%m-%d")
    data = _traer("https://api.open-meteo.com/v1/forecast", TTL["clima"],
                  {"latitude": lat, "longitude": lon, "timezone": "UTC",
                   "hourly": "temperature_2m,precipitation,wind_speed_10m",
                   "start_date": dia, "end_date": dia}) or {}
    h = data.get("hourly") or {}
    try:
        i = h["time"].index(inicio.strftime("%Y-%m-%dT%H:00"))
        return {"temp_c": h["temperature_2m"][i], "lluvia_mm": h["precipitation"][i],
                "viento_kmh": h["wind_speed_10m"][i]}
    except (KeyError, ValueError, IndexError):
        return None


# ───────────────────────────── Ficha de las 19 variables ─────────────────────────────
def _var(ficha: dict, clave: str, valor: str | None, fuente: str | None, no_aplica: bool = False):
    if clave not in dict(VARIABLES):
        ficha.setdefault("extra", {})[clave] = {"valor": valor, "fuente": fuente}
        return
    if no_aplica:
        ficha["variables"][clave] = {"estado": "NO_APLICA", "valor": None, "fuente": None}
    elif valor:
        ficha["variables"][clave] = {"estado": "CON_FUENTE", "valor": valor, "fuente": fuente,
                                     "hora": _ahora()}


def _altura(ciudad: str) -> int:
    return ALTURA_M.get(_norm(ciudad), 0)


def _bloque_equipo(sport, nombre, team, inicio, ciudad_partido) -> dict:
    """Descanso, viaje, racha y revancha de un equipo, desde su calendario en ESPN."""
    tid = str(team.get("id", ""))
    hist = historial_equipo(sport, tid, inicio) if tid else []
    out: dict[str, Any] = {"nombre": nombre, "historial": hist}
    if hist:
        ult = hist[-1]
        out["descanso_dias"] = round((inicio - ult["fecha"]).total_seconds() / 86400, 1)
        out["partidos_7d"] = sum(1 for h in hist if (inicio - h["fecha"]).days < 7)
        gira = 0
        for h in reversed(hist):
            if h["local"] and not h["neutral"]:
                break
            gira += 1
        out["fuera_seguidos"] = gira
        out["venia_de"] = f"{ult['ciudad']}, {ult['estado']}".strip(", ")
        out["ultimos5"] = "".join("G" if h["gano"] else "P" for h in hist[-5:])
        racha, signo = 0, hist[-1]["gano"]
        for h in reversed(hist):
            if h["gano"] != signo:
                break
            racha += 1
        out["racha"] = f"{racha}{'G' if signo else 'P'}"
    out["altura_destino_m"] = _altura(ciudad_partido)
    return out


def preparar_llave2(evento: dict, capa_a: dict | None = None, prellenado: dict | None = None) -> dict:
    """
    evento: dict de The Odds API (sport_key, home_team, away_team, commence_time).
    capa_a: etiquetas de tu Capa A (si vienen, NCAAB no repite consultas de calendario a ESPN).
    prellenado: {variable: (valor, fuente)} que main.py ya conoce (Capa A, velocidad de línea).
    Devuelve la ficha con las 19 variables de VARIABLES_B, el conteo y el texto para la Llave 2.
    Nunca lanza error: lo que falle queda SIN COBERTURA.
    """
    sport = evento.get("sport_key", "")
    home, away = evento.get("home_team", ""), evento.get("away_team", "")
    inicio = _fecha(evento["commence_time"])
    ficha: dict[str, Any] = {"partido": f"{away} @ {home}", "deporte": sport, "variables": {}, "extra": {}}

    for clave, par in (prellenado or {}).items():
        if par and par[0]:
            _var(ficha, clave, par[0], par[1])

    def libre(clave):
        return ficha["variables"].get(clave, {}).get("estado") != "CON_FUENTE"

    # ESPN: un calendario compartido (caché 15 min) + una ficha por partido (caché 60 min)
    try:
        ev = espn_evento(sport, home, away, evento["commence_time"])
    except Exception as e:
        log.warning("ESPN no encontró el partido: %s", e)
        ev = None
    comp = ev.get("competitions", [{}])[0] if ev else {}
    equipos = {c.get("homeAway"): c for c in comp.get("competitors", [])}
    venue = comp.get("venue", {})
    ciudad = venue.get("address", {}).get("city", "")
    estado_us = venue.get("address", {}).get("state", "")

    if ev:
        summ = espn_summary(sport, ev["id"])
        ofi = [o.get("displayName") or o.get("fullName") for o in (summ.get("gameInfo") or {}).get("officials", [])]
        ofi = [o for o in ofi if o]
        if ofi and libre("arbitros"):
            _var(ficha, "arbitros", "Asignados: " + ", ".join(ofi), "ESPN")
        nac, cadenas = es_tv_nacional(comp.get("broadcasts") or summ.get("broadcasts") or [])
        rk = []
        for lado, nombre in (("home", home), ("away", away)):
            n = (equipos.get(lado, {}).get("curatedRank") or {}).get("current")
            if n and n <= 25:
                rk.append(f"{nombre} #{n}")
        if libre("espectaculo_taquilla"):
            _var(ficha, "espectaculo_taquilla",
                 (f"TV nacional: {', '.join(cadenas)}" if nac else "Sin TV nacional (ESPN+ y streaming no cuentan)")
                 + (f" · ranking AP: {', '.join(rk)}" if rk else ""), "ESPN")
        if libre("torneo_neutral"):
            _var(ficha, "torneo_neutral",
                 "Cancha neutral" if comp.get("neutralSite") else "No es cancha neutral (juega el local en casa)",
                 "ESPN")
        inc = []
        if rk:
            inc.append("ranking AP: " + ", ".join(rk))
        if comp.get("conferenceCompetition"):
            inc.append("juego de conferencia")
        if inc and libre("incentivos"):
            _var(ficha, "incentivos", " · ".join(inc), "ESPN")

    # Calendario por equipo: solo si la Capa A no lo tiene ya (NCAAB usa tu tabla espn_juegos)
    usar_calendario = not (sport == "basketball_ncaab" and capa_a)
    if equipos and usar_calendario:
        bloques = {}
        for lado, nombre in (("home", home), ("away", away)):
            try:
                if lado in equipos:
                    bloques[lado] = _bloque_equipo(sport, nombre, equipos[lado].get("team", {}), inicio, ciudad)
            except Exception as e:
                log.warning("calendario %s: %s", nombre, e)
        a = bloques.get("away", {})
        if "fuera_seguidos" in a and libre("viaje_zona_horaria"):
            _var(ficha, "viaje_zona_horaria",
                 f"{away}: {a['fuera_seguidos']} partidos seguidos fuera de casa"
                 + (f", venía de {a['venia_de']}" if a.get("venia_de") else ""), "ESPN calendario")
        alt = a.get("altura_destino_m", 0) if a else _altura(ciudad)
        if ciudad and libre("altitud_cancha"):
            _var(ficha, "altitud_cancha", f"Se juega a {alt} m de altura" if alt >= 1200 else "Sin altura", "ESPN")
        h, aw = bloques.get("home", {}), equipos.get("away", {}).get("team", {})
        previo = [x for x in h.get("historial", []) if x["rival_id"] == str(aw.get("id"))]
        if previo and libre("rivalidad"):
            p = previo[-1]
            res = f" {p['pts']:.0f}-{p['pts_rival']:.0f}" if p["pts"] is not None else ""
            _var(ficha, "rivalidad", f"Revancha: el {p['fecha']:%d/%m} {home} {'ganó' if p['gano'] else 'perdió'}{res}",
                 "ESPN calendario")
        con_datos = [b for b in bloques.values() if "descanso_dias" in b]
        if con_datos:   # contexto extra (no es una de las 19, pero ayuda a la Llave 2)
            _var(ficha, "descanso", " | ".join(
                f"{b['nombre']}: {b['descanso_dias']} días de descanso, {b['partidos_7d']} juegos en 7 días, "
                f"últimos 5 {b['ultimos5']}, racha {b['racha']}" for b in con_datos), "ESPN calendario")

    # Lesiones (Covers + RotoWire en NCAAB · ESPN en NBA/NFL/NHL/MLB) y rotación (CBBD)
    fecha_txt = inicio.strftime("%Y-%m-%d")
    bajas = {n: lesiones_equipo(sport, n, fecha_txt) for n in (home, away)}
    if any(bajas.values()):
        partes = []
        for n, lst in bajas.items():
            partes.append(f"{n}: " + ("; ".join(
                f"{b['jugador']} ({b.get('estado') or 'ver detalle'}, {b['fuente']})" for b in lst[:6])
                if lst else "sin bajas reportadas"))
        _var(ficha, "lesiones", " | ".join(partes), "Covers/RotoWire/ESPN")
    elif fuentes_lesiones_ok(sport):
        _var(ficha, "lesiones", "Sin bajas reportadas en ningún equipo", "Covers/RotoWire/ESPN")

    if sport == "basketball_ncaab":
        rot = {n: cbbd_rotacion(n, bajas[n]) for n in (home, away)}
        if any(rot.values()):
            _var(ficha, "rotaciones", " | ".join(
                f"{n}: top 5 en minutos {', '.join(r['top5'])}"
                + (f" · BAJA EN EL TOP 5: {', '.join(r['bajas_en_top5'])}" if r.get("bajas_en_top5") else "")
                for n, r in rot.items() if r), "CollegeBasketballData")
        stats = {n: cbbd_equipo(n) for n in (home, away)}
        trip = {n: r["triples_pct"] for n, r in stats.items() if r.get("triples_pct") is not None}
        if trip:
            _var(ficha, "dependencia_triple", " | ".join(
                f"{n}: {v}% de sus tiros son de 3" + (" (depende del triple)" if v >= 40 else "")
                for n, v in trip.items()), "CollegeBasketballData")
        if any(stats.values()):
            _var(ficha, "ritmo_ajustado", " | ".join(
                f"{n}: ritmo {r.get('ritmo', '?')}, of. ajust. {r.get('of_ajustada', '?')}, "
                f"def. ajust. {r.get('def_ajustada', '?')}" for n, r in stats.items() if r), "CollegeBasketballData")

    # Noticias (Google News RSS): coach nuevo, presión, rivalidad, incentivos, suspensiones/investigaciones
    dep_txt = {"basketball_ncaab": "basketball", "basketball_ncaaw": "women's basketball", "basketball_nba": "NBA",
               "americanfootball_nfl": "NFL", "americanfootball_ncaaf": "football",
               "icehockey_nhl": "NHL", "baseball_mlb": "MLB"}.get(sport, "football club")
    vistos, titulares = set(), []
    for n in (home, away):
        for x in noticias_equipo(n, dep_txt):
            if x["titulo"] not in vistos:
                vistos.add(x["titulo"])
                titulares.append(x)
    for var, lst in clasificar_noticias(titulares).items():
        texto = " | ".join(x["titulo"][:140] for x in lst[:3])
        actual = ficha["variables"].get(var)
        if actual and actual.get("estado") == "CON_FUENTE":
            actual["valor"] += " · Noticias: " + lst[0]["titulo"][:120]
        else:
            _var(ficha, var, texto, "Google News")

    # Clima (solo al aire libre) → va en "otra" como contexto si hay viento o lluvia fuerte
    if not (sport.startswith(BAJO_TECHO) or venue.get("indoor")):
        c = clima(ciudad, estado_us, inicio)
        if c:
            txt = f"Clima: {c['temp_c']}°C, lluvia {c['lluvia_mm']} mm, viento {c['viento_kmh']} km/h"
            if libre("otra") and (c["viento_kmh"] >= 25 or c["lluvia_mm"] >= 2):
                _var(ficha, "otra", txt, "Open-Meteo")
            else:
                _var(ficha, "clima", txt, "Open-Meteo")

    for clave, _ in VARIABLES:
        ficha["variables"].setdefault(clave, {"estado": "SIN_COBERTURA", "valor": None, "fuente": None})
    estados = [v["estado"] for v in ficha["variables"].values()]
    ficha["con_fuente"] = estados.count("CON_FUENTE")
    ficha["sin_cobertura"] = estados.count("SIN_COBERTURA")
    ficha["no_aplica"] = estados.count("NO_APLICA")
    ficha["texto_llave2"] = texto_para_llave2(ficha)
    return ficha


def contexto_partido(sport: str, home: str, away: str, commence_iso: str) -> dict | None:
    """V4.5 (idea de Sandy, ESPN a $0): por equipo, si viene de derrota y si juega en back-to-back.
    Usa el mismo caché en disco (calendario 24 h, scoreboard 15 min). Nunca lanza error: devuelve None."""
    try:
        ev = espn_evento(sport, home, away, commence_iso)
        if not ev:
            return None
        inicio = _fecha(commence_iso)
        comp = (ev.get("competitions") or [{}])[0]
        equipos = {c.get("homeAway"): c.get("team", {}) for c in comp.get("competitors", [])}
        out = {}
        for lado in ("home", "away"):
            tid = str((equipos.get(lado) or {}).get("id", ""))
            hist = historial_equipo(sport, tid, inicio) if tid else []
            if not hist:
                out[lado] = {}
                continue
            ult = hist[-1]
            descanso = (inicio - ult["fecha"]).total_seconds() / 86400
            out[lado] = {"post_derrota": not ult["gano"], "b2b": descanso <= 1.25,
                         "descanso_dias": round(descanso, 1)}
        return out
    except Exception as e:
        log.warning("contexto_partido: %s", e)
        return None


def texto_para_llave2(ficha: dict) -> str:
    nombres = dict(VARIABLES)
    con = [f"- {k}: {v['valor']} [fuente: {v['fuente']}]"
           for k, v in ficha["variables"].items() if v["estado"] == "CON_FUENTE"]
    extra = [f"- {k}: {v['valor']} [fuente: {v['fuente']}]" for k, v in (ficha.get("extra") or {}).items() if v.get("valor")]
    sin = [k for k, v in ficha["variables"].items() if v["estado"] == "SIN_COBERTURA"]
    return (
        f"DATOS VERIFICADOS POR FUENTES DIRECTAS ({ficha['con_fuente']} de 19):\n"
        + ("\n".join(con) if con else "- ninguno")
        + ("\nCONTEXTO EXTRA:\n" + "\n".join(extra) if extra else "")
        + "\nPara estas variables NO busques de nuevo: decide si el dato va a favor, en contra o es neutral "
          "para la señal, y usa como fuente la que aparece entre corchetes.\n"
        + "BUSCA EN LA WEB SOLO ESTAS (sin dato todavía): " + (", ".join(sin) if sin else "ninguna") + "."
    )


# ───────────────────────────── Etiquetado honesto ─────────────────────────────
def etiquetar_llave2(veredicto: str, confianza: str, ficha: dict,
                     con_fuente_extra: int = 0) -> tuple[str, str]:
    """
    Corrige el veredicto según los datos reales que hay detrás.
    con_fuente_extra: variables que la búsqueda web de la Llave 2 sí confirmó con fuente.
    - 0 variables con fuente  → "SIN COBERTURA", confianza "sin datos"
    - 1 a 3                   → confianza "baja"
    - 4 a 7                   → confianza "media" (nunca más alta que lo que dijo la Llave 2)
    - 8 o más                 → se respeta la confianza de la Llave 2
    """
    total = ficha.get("con_fuente", 0) + con_fuente_extra
    if total == 0:
        return "SIN COBERTURA", "sin datos"
    orden = ["sin datos", "baja", "media", "alta"]
    tope = "baja" if total <= 3 else "media" if total <= 7 else "alta"
    actual = (confianza or "baja").lower()
    if actual not in orden:
        actual = "baja"
    final = orden[min(orden.index(actual), orden.index(tope))]
    return veredicto, final


def linea_variables(ficha: dict, con_fuente_extra: int = 0) -> str:
    con = ficha.get("con_fuente", 0) + con_fuente_extra
    sin = max(0, ficha.get("sin_cobertura", 0) - con_fuente_extra)
    return f"• Variables: {con} con fuente · {sin} sin cobertura · {ficha.get('no_aplica', 0)} no aplican"


# ───────────────────────────── Prueba desde la consola de Render ─────────────────────────────
if __name__ == "__main__":
    import sys
    logging.basicConfig(level=logging.INFO)
    if len(sys.argv) < 5:
        print('Uso: python fuentes.py basketball_ncaab "Equipo Local" "Equipo Visitante" 2026-12-08T00:00:00Z')
        sys.exit(1)
    f = preparar_llave2({"sport_key": sys.argv[1], "home_team": sys.argv[2],
                         "away_team": sys.argv[3], "commence_time": sys.argv[4]})
    print("CBBD clave:", "sí" if CBBD_KEY else "NO (falta CBBD_API_KEY)", "· temporada", CBBD_SEASON)
    print("Lesiones NCAAB: Covers", len(covers_ncaab()), "equipos · RotoWire", len(rotowire_ncaab()), "equipos")
    print(linea_variables(f))
    print(f["texto_llave2"])
