"""
V4.5.5 ÉLITE (23 dic 2026) — 🌾 COSECHA POR SUB-PATRÓN (decisión de Sandy), sobre la V4.5.
000) V4.5.5 · MODO SUPERPROACTIVO 360° (decisión de Sandy):
   · FILTROS PUROS y COMBINACIONES entran como motores propios. Arrancan en medición y se activan con un mensaje:
     /motor filtros on · /motor combinaciones on (o FILTROS_DINERO / COMBINACIONES_DINERO = true en Render).
   · Cada señal guarda qué motores la habrían abierto. /motores compara todos con la misma vara, con dinero y sin él.
   · PULSO (/pulso): últimos 7 días de cada mercado contra los anteriores. Un mercado "en ajuste" invierte solo el mínimo.
   · El freno propio mira las últimas MOTOR_FRENO_N entradas con dinero, y el motor vuelve solo cuando sus últimas
     MOTOR_FRENO_N señales medidas después de la pausa quedan en positivo.
   · La Voz propone qué motor conviene encender o dejar en medición, con los números a la vista.
00) DESCUBRIMIENTO LIBRE Y VENTANA INTERMEDIA (decisión de Sandy), con dinero desde el arranque y monto mínimo:
   · LIBRE: cualquier condición del disco (franja, día, cuota, movimiento de Pinnacle, contexto ESPN, clima) que resulte
     rentable. Sin cantidad fija: pide que la suerte sola lo explique como mucho 1 vez de cada 10 (LIBRE_AZAR=0.10).
   · INTERMEDIA: sub-patrón con 4+ cerradas y neto positivo que aún no completa su muestra.
   · Cada uno de estos dos motores se vigila a sí mismo: con MOTOR_FRENO_N (20) entradas cerradas con dinero y neto
     negativo pasa solo a medición. /motor libre on lo reactiva y empieza su cuenta de nuevo.
0) Los tres motores de la V4.5.3 siguen igual; cualquiera abre la Cosecha:
   · 3 DE 3 + REGLA MAESTRA 360°: el núcleo, con su regla de siempre (sube con 3 de 3, hiberna con 1 fallo). Los carriles
     que hoy están en Cosecha en tu disco siguen en Cosecha.
   · TEMPRANA: 2 ganadas seguidas con CLV a favor en un sub-patrón, según el ritmo de cada deporte. Monto mínimo.
   · MUESTRA: el punto 1, como capa complementaria.
   Cada entrada guarda qué motor la abrió, y /motores compara el resultado real de cada uno.
1) Motor de MUESTRA: un sub-patrón (liga|mercado + lado + rango de ventaja) entra en 💵 con RENTA_MIN_N (15)
   cerradas, neto en USD positivo y acierto por encima de lo que pide la cuota.
   Flujo, Espejo, Capa E y Competidor B también pueden entrar por esta vía; el Bloque NO conserva 30 cerradas y CLV > 0,
   y el Espejo su CLV de cierre ≥ 0.
2) CLV: si el promedio es negativo (o falta medirlo), el monto se queda en el mínimo. No abre ni cierra carriles.
3) cierre_unificado(): jugadas, combinadas, carriles y sub-patrones se guardan en una sola transacción.
4) Monto entre $25 (o 2.5%) y 5%: medio Kelly con la ventaja demostrada, según la muestra. El Escudo sigue mandando.
   Combinadas en medición sin dinero (COMB_DINERO=true las reactiva).
5) Respaldo del disco en DATA_DIR/respaldos: antes del primer arranque de esta versión y cada madrugada (guarda 3).
6) carriles.py y vida_patrones.py leen la misma decisión (renta_estados) apenas se guarda: los cuatro archivos dicen lo
   mismo. Si uno no es de esta versión, el saludo de arranque lo avisa.
Interruptores: RENTA_DINERO=false mide todo sin poner dinero · RENTA=false vuelve a la V4.5.

V4.5 ÉLITE (19 dic 2026) — 🌾 Cosecha validada en disco, Invernal y Descubridor abierto (decisiones de Sandy).
100% aditiva: todo lo de la V4.4 sigue igual (Regla Maestra 360°, carriles, Escudo, exposición simultánea, freno del
10%, una entrada por partido, Capa de Vida, Lupita, Llave 2 quirúrgica, combinadas, ESPEJO, Competidor B).
1) Telegram de día: solo llega la 💵 Cosecha validada en el disco. Al terminar cada partido que llegó como Cosecha,
   sale al instante el CIERRE DE PARTIDO (GANADA o DIFERENTE, CLV de cierre, si el carril sigue en Cosecha o pasa a
   ❄️ Invernal, y la Oportunidad Detectada 360°). La liquidación se acelera sola mientras haya Cosecha pendiente.
   Los movimientos de la Regla Maestra y de las categorías pasan a La Voz del Radar.
2) La Voz del Radar (4:00 AM y 9:00 AM) suma: "Motor Real Harvest activo 24/7", consumo de créditos contra el plan
   de 5M, lo que aprendió el disco, 🔭 Anticipación, contexto ESPN, la unidad del día y propuestas del radar.
3) Doble Referencia Aguda: Pinnacle + Circa Sports (circasports) contra Hard Rock FL (hardrockbet_fl/hardrockbet),
   en una sola llamada de hasta 10 casas (cuesta 1 región). Frescura por mercado (last_update). Si Pinnacle y Circa
   discrepan más de SHARPS_DIV_MAX, la señal queda en ❄️ Invernal con la marca "⚖️ SHARPS DIVIDIDOS".
4) Doble de-vig: potencia y proporcional; manda siempre el más conservador. El 5%+ sigue a revisión (V3.9.3).
5) Unidad real: arranque con $1,000 el 19 dic 2026 → escalera $25 → $50 → $75 → $100 (2.5% · 5% · 7.5% · 10% del
   bankroll vivo), en dólares enteros, mínimo $25, y escalando sola con el bankroll. CAPITAL_REAL_DESDE separa el dinero real de la simulación.
   Exposición simultánea y freno del 10% intactos.
6) El CLV de cierre es el juez principal: la ⚡ Doble Alineación pide CLV de cierre positivo; la ventaja de entrada
   queda como dato de apoyo, sin veto.
7) Lenguaje único: "Cosecha" (activo) e "Invernal" (en observación) en Telegram, /var/data y Google Sheets.
8) Descubridor abierto (descubridor.py): recorre el disco 24/7 buscando cualquier patrón con CLV de cierre a favor
   (3 de 3, 5 de 7, 4 de 6, 2 de 2, después de derrota, back-to-back…). Entra en 🔭 Anticipación sin monto y sube a
   💵 solo al confirmarse en partidos nuevos (3 de 3 con CLV ≥ 0.0%). 1 fallo en Cosecha → ❄️ Invernal.
9) ESPN a $0: viene de derrota y back-to-back (fuentes.contexto_partido) como rasgos del Descubridor.
10) Escaneo por ventanas: alta precisión de 4 h a 0 antes de cada partido; cadencia ligera de 1:00 a 9:00 AM ET
    para lo lejano. /props mide qué player props traen Pinnacle, Circa y Hard Rock antes de abrir ese barrido.
V4.4 ÉLITE (17 dic 2026) — 🛤️ Carriles propios, Doble Alineación y Escalera de capital (decisiones de Sandy).
100% aditiva: todo lo de la V4.3.8 sigue igual (Regla Maestra 360°, Escudo, exposición simultánea, freno del 10%,
filtros de la Cosecha, una entrada por partido, Capa de Vida, Lupita, Llave 2 quirúrgica).
1) Capa E ángulo opuesto en dos carriles: CAPAE_OP_OVER y CAPAE_OP_UNDER (totales), cada uno con su propia
   Regla Maestra 360°. El Over arranca en 💵 Cosecha (6-2, CLV de +4.21% a +9.17%) y la regla lo protege; el Under
   se calibra en el Laboratorio. El ángulo opuesto en spreads y moneyline sigue como CAPAE_OPUESTO.
2) Flujo Puro en carriles propios: FLUJO_TOTALS y FLUJO_SPREADS (y FLUJO para moneyline). Cada uno sube a 💵 por
   mérito propio con la Regla Maestra 360°; Totales con vía libre, Spreads acumulando precisión en el Laboratorio.
3) Bloque NO de la biblioteca por muestra sólida: sube a 💵 con BIBNO_MUESTRA_N+ cerradas, ROI por señal positivo y
   CLV promedio positivo; se sostiene mientras sus últimas BIBNO_VENTANA mantengan ROI y CLV ≥ 0.0%.
   carriles.py (módulo aparte) registra en /var/data/v2 el tiempo de permanencia y el rendimiento activo de cada
   carril mientras opera en Telegram como Inversión Validada (carriles.csv), en todas las áreas.
4) Combinadas en carril propio: suben a 💵 con 3 de 3 cierres con CLV positivo + ROI acumulado positivo (sin exigir
   que las 3 ganen) y se sostienen mientras cada entrada con dinero cierre con CLV ≥ 0.0% y el ROI siga positivo.
5) ⚡ Doble Alineación (base permanente del ecosistema): CLV positivo al inicio (ventaja de entrada contra el precio
   afilado desde que nace la alerta) + CLV positivo al cierre, en las últimas 3 cerradas del carril. Se guarda en
   doble_alineacion.csv. Escalera: piso fijo $25 para toda 💵 (manda sobre el 2.5% bajo el pico) · $50 con Doble
   Alineación · $75 con Doble Alineación + CLV de cierre promedio ≥ DA_CLV_N2 y ventaja de entrada ≥ DA_VENT_N2 ·
   $100 con ≥ DA_CLV_N3 y ≥ DA_VENT_N3. Techo de TECHO_DA (10.5%) solo para $75 y $100 en Doble Alineación.
6) Cada 💵 imprime el monto y el % exacto sobre el bankroll vivo ("$21.25 · 2.21% de $961.73"). La voz de las 4 AM
   suma "🚀 Carriles acelerando", "🔧 En zona de ajuste" y "⏳ Permanencia en Telegram" · /carriles en Telegram.
V4.3.8 (15 dic 2026) — 🌱 Capa de Vida y Régimen de Patrones (decisión de Sandy). Todo lo demás, V4.3.7 intacta
(montos, Escudo, Regla Maestra 360°, hibernación al primer fallo, filtros y topes):
1) vida_patrones.py (módulo aparte, 100% aditivo) mide cuántas entradas y cuántos días sostiene cada patrón
   después de graduarse y llegar a Telegram, con el CLV del patrón, M5 (promedio del CLV de las últimas 5) y su
   estado: VIGENTE · VARIANZA (resultado DIFERENTE con M5 ≥ 0.0%) · AJUSTE (M5 < 0.0% y 3 de 5 cierres en contra).
2) Cada tarjeta 💵 (señal, ESPEJO, Capa E, Flujo, Competidor B y Combinadas) muestra:
   "📈 CLV del patrón: +x.xx% (n medidas) · Entrada #n · Día n · ESTADO".
3) Al cerrar cada entrada cruza la ventaja de entrada, el CLV de cierre, el CLV del lado opuesto y la lectura de la
   Capa E; guarda vida_patrones.csv y giros.csv en /var/data/v2 (mismas columnas que el Google Sheet).
4) Balance de las 4 AM con la sección "🌱 Vida de los patrones", /vida en Telegram y los 2 CSV junto al /export.
   Si vida_patrones.py no está, el radar sigue igual que la V4.3.7.
V4.3.7 (15 dic 2026) — 🧭 Capa E 360° (decisión de Sandy). Todo lo demás, V4.3.6 intacta:
1) La Capa E entra a la Regla Maestra 360° como dos patrones: lado directo (la Capa E respalda la señal) y ángulo
   opuesto (la Capa E no la respalda). Cada uno sube a 💵 con 3 de 3 ganados con CLV medido y promedio ≥ 0.0%,
   entra en Escudo, pasa a Nivel 1 tras su primer acierto en vivo e hiberna con 1 fallo en Cosecha.
2) Cuando la lectura de la Capa E llega (dentro de la Llave 2) y su patrón está en 💵, una señal del Laboratorio cuyo
   único freno era la vertical en 🔍 sube a Cosecha con dinero real y sale a Telegram (burbuja Lupita + tarjeta).
   Exige toda la alineación: filtros de la Cosecha, biblioteca sin NO, Llave 2 sin dato duro en contra, una entrada
   por partido, partido sin empezar, lectura fresca (CAPAE_MAX_DEMORA_SEG) y topes de Escudo y exposición.
V4.3.6 (15 dic 2026) — 🌱 Primavera 3 de 3 (decisión de Sandy). Todo lo demás, V4.3.5 intacta:
1) Solo manda la Regla Maestra 360°: una vertical o patrón que cierre 3 de 3 ganados con CLV medido y promedio
   ≥ 0.0%, pasando toda la alineación del ecosistema, entra directo a 💵 Cosecha y a Telegram. 1 fallo → hiberna.
2) Fuera la espera de muestras grandes: sin "graduación clásica 30+" (mapa vivo apagado por defecto) ni avisos de 30.
3) La Capa E sale de todo filtro: nunca baja una 💵, no se vuelve filtro con 50 y sale del balance, el reporte,
   el estado y las tarjetas. Sigue guardándose en silencio en el disco (/capae para consultarla).
V4.3.5 (14 dic 2026) — TURBO 24/7 (TURBO_24_7=true) y freno de estirado apagado (ESTIRADO_ON=false). Todo lo demás, V4.3.4 intacta.
V4.3.4 ÉLITE (13 dic 2026) — 🔎 Lupita de Hard Rock (idea de Sandy), V4.3.3 intacta:
1) texto_lupita_hrb(equipo, liga): NBA/NFL/NHL/MLB → la mascota (con las compuestas Trail Blazers, Blue Jackets,
   Golden Knights, Maple Leafs, Red Wings, Red Sox, White Sox, Blue Jays) · NCAA → la universidad · Fútbol → el
   nombre limpio del club (LUPITA_ALIAS editable: Guadalajara Chivas → Chivas).
2) Cada 💵 Cosecha nueva sale en 2 burbujas: primero una línea propia en <code> para copiar de un toque
   ("Pelicans SPREAD -4.5 (-115) · 9:00 PM", columnas SPREAD · TOTAL O/U · WINNER) y enseguida la tarjeta completa
   1-10 de siempre. Aplica a la señal principal, ESPEJO, Flujo Puro, Competidor B y Combinadas (una línea por pieza).
   El seguimiento (tg_msg_id, respuestas y Llave 2) sigue atado a la tarjeta. LUPITA_ON=false la apaga.
V4.3.3 ÉLITE (13 dic 2026) — ideas de Sandy:
1) 🔑 Llave 2 quirúrgica: la biblioteca (gpt-4o) dice NO solo ante datos duros objetivos (baja confirmada de último
   minuto que el mercado no refleja, línea desfasada o rota, cuota vieja). La Llave 2 web solo baja a 🔍 si lo que va en
   contra es un dato duro (lesiones o movimiento de línea). Capa A, TV nacional y eficiencia percibida = contexto (Capa D).
2) 🐺 Competidor B: underdogs moderados +110 a +200 con ventaja de precio, medidos en silencio en /var/data/v2 con su
   propio CLV de cierre; suben a 💵 con la misma Regla Maestra 360° estricta, entran en Escudo e hibernan con 1 fallo.
Motor de captura, Regla Maestra 360° estricta, Escalera y topes (una entrada por partido, 10% y 30%) intactos.
V4.3.2 ÉLITE (13 dic 2026) — Validación estricta de la Regla Maestra 360° (decisión de Sandy): un patrón sube a 💵
solo con 3 de 3 victorias seguidas donde los 3 partidos tienen CLV real medido al cierre y su promedio es ≥ 0.0%.
Un partido sin CLV se ignora por completo (no suma como victoria, no gradúa). Hibernación y protecciones intactas.
V4.3.1 ÉLITE (13 dic 2026) — Regla Maestra 360° desde 0.0% (decisión de Sandy): un patrón sube a 💵 con 3 de 3
ganados seguidos y CLV promedio ≥ 0.0% (0.0% exacto incluido). El promedio se calcula solo sobre los partidos de la
racha que tienen CLV registrado: un cierre sin CLV suma la victoria y no corta la racha (pide al menos 1 con CLV).
Escalera, Escudo, hibernación al primer fallo y demás protecciones intactas.
V4.3 ÉLITE (13 dic 2026) — ⚖️ Regla Maestra 360° (decisión de Sandy), arquitectura V4.2 intacta:
1) Una sola regla para todo el ecosistema (reemplaza el 5 de 7 y el Régimen Bayesiano como compuerta):
   cualquier patrón (vertical liga|mercado, su ESPEJO = lado contrario medido en sombra, Flujo Puro, Combinadas,
   Compuerta Alt-Line y bloque NO de la biblioteca) que cierre 3 de 3 aciertos seguidos, cada uno con CLV positivo
   real (probabilidad justa al cierre sin margen), sube solo a 💵 Cosecha y a Telegram.
2) Entrada escalonada por patrón: primera entrada en Escudo ($25 sobre $1,000) y Nivel 1 ($50) desde su primer acierto
   con dinero real. El Escudo de V4.2 sigue mandando: con el bankroll bajo el pico, todo queda en el tope protegido.
3) Hibernación inmediata: 1 fallo con dinero real en Cosecha → el patrón vuelve al Laboratorio silencioso hasta
   validar otra vez 3 de 3 con CLV positivo.
4) ESPEJO: cuando el lado contrario de una vertical está en 💵, el radar manda ese lado como Cosecha (una entrada
   por partido) y lo liquida con dinero real.
5) Bloque NO de la biblioteca: sin espera de 30 cerradas; lo gobierna la misma Regla Maestra 360° desde ya.
V4.2 ÉLITE (13 dic 2026) — 🛡️ Blindaje y marcadores (decisiones de Sandy), núcleo V4.1 intacto:
1) Marcadores completos ($0): columna "Marcador" en el CSV (señales, sombras y Flujo Puro); las sombras y el
   Flujo guardan su marcador al liquidarse; el balance de las 4 AM muestra cada jugada con marcador y GANADA /
   DIFERENTE (sin íconos de resultado) e incluye las entradas del 🌊 Flujo Puro con dinero real.
2) Blindaje del Flujo Puro: se gradúa igual con la Regla Maestra (5 de 7). Ya graduado, cada entrada pasa por los
   mismos filtros de la Cosecha (piso de 2.5%, reglas del perfil, biblioteca) y por "una sola entrada por partido"
   (cuenta las 💵 normales y las del propio Flujo, también después de un reinicio). Lo filtrado se mide en silencio.
3) Jerarquía del Escudo: con el bankroll debajo del pico, la Escalera baja a su escalón Escudo y no sube con la
   Llave 2; todo monto 💵 (Escalera y Flujo) queda topado en ESCUDO_PISO_PCT (2.5%) del bankroll vivo.
4) Capa N limpia: nombres de jugadores sin espacios de más.
5) 📚 Bloque "NO de la biblioteca": las señales cuyo único freno fue la biblioteca se miden aparte. Con 30 cerradas
   y ROI positivo quedan elegibles; desde ahí la Regla Maestra (5 de 7 con ROI y CLV positivos) decide si van a 💵,
   siempre con el Escudo y una entrada por partido.
V4.1 ÉLITE (12 dic 2026) — 📰 Noticias antes del filtro + ⏱️ Reloj por cercanía (ideas de Sandy), núcleo V4.0 intacto:
1) Capa N: antes de la auditoría de la biblioteca, el radar trae las bajas y reportes con fuente de fuentes.py
   (ESPN, Covers, RotoWire, Google News) y la biblioteca los cruza. Una baja confirmada en contra que el precio
   afilado todavía no recogió → la biblioteca dice NO y la señal pasa a 🔍 con su motivo.
2) Reloj por cercanía 24/7: cada deporte corre a su propio ritmo según su próximo partido (3 min en pico y 4 min fuera
   de pico a 2 h o menos · 5 min hasta 6 h · 20 min más lejos), a cualquier hora. El ciclo despierta cuando le toca
   al deporte más cercano (las mañanas de fútbol ya no esperan 90 min).
3) Gobernador de créditos: mide el gasto real de las últimas 24 h y lo compara con lo que queda hasta la renovación
   (menos una reserva). Si el ritmo se adelanta, estira los intervalos solo; nunca corta las citas de cierre ni /scores.
V4.0 ÉLITE (12 dic 2026) — 🧮 Motor de crecimiento compuesto (decisión de Sandy), sobre la V3.9.9.4:
1) Medio Kelly Dinámico: f_i = min(0.05, 0.50 · s_v · f_kelly), siempre sobre el bankroll vivo. La probabilidad se
   ancla a la referencia afilada del momento: p = p_sharp_now + clip(λ · (p_modelo − p_sharp_now), 0, tope_CLV), con
   tope_CLV = CLV histórico de la vertical (en probabilidad) y nunca más de V4_CLV_CAP_MAX. El 5% se aplica al final.
2) Régimen Estacional Bayesiano: cada vertical vive en una Beta con olvido exponencial γ = 0.97. Su percentil 20 se
   compara contra el equilibrio de cada posición (1 / cuota decimal). Percentil 20 ≤ equilibrio → s_v = 0 y la
   vertical hiberna en /var/data/v2 hasta recuperar tracción. Reemplaza el corte de 1 fallo y el mapa de madurez
   para las verticales (lo que Sandy movió a mano con /laboratorio sigue mandando). Los módulos siguen con su Regla.
3) Rotación uniforme: PILARES vacío por defecto (todas las verticales bajo el mismo motor Bayesiano).
4) Intactos: piso $1.00, escalones de $0.25, techo 5% por posición, exposición simultánea 20%, compuerta Alt-Line
   hasta 2.5 pts, Biblioteca, spread underdog, correlación, Llave 2 y freno del 10%.
V3.9.9.4 (12 dic 2026) — rotación estacional pura (decisión de Sandy): PILARES vacío por defecto. NCAAB|TOTALS y
NCAAB|H2H también hibernan al primer fallo y regresan a 💵 al 5% con 5 de 7. Sus reglas de entrada (el ROI del núcleo
sin recorte de calibración, sin pausa por categoría, piezas élite de combinadas) siguen igual a través de NUCLEO_GRUPOS.
V3.9.9.3 (12 dic 2026) — 🌱 Rotación Estacional al 5% (decisión de Sandy), sobre la V3.9.9.2:
1) Stake operativo fijo en 💵: 5.0% del bankroll actual, en escalones de $0.25 (piso $1.00). El techo del Escudo y el
   tope por partido suben a 5.0% para que entre el disparo completo. Kelly ≥ $0.50 sigue siendo la puerta de entrada.
2) Hibernación con 1 fallo: una vertical o módulo en 💵 que falla baja de inmediato a 🔍 en /var/data/v2 (sin dinero
   real) y vuelve sola a 💵 al 5.0% cuando recupera su primavera (5 de 7). Los Pilares Base mantienen su regla.
3) Tope de exposición simultánea: 20% del bankroll en jugadas 💵 abiertas (máximo 4 disparos del 5% a la vez).
V3.9.9.2 (12 dic 2026) — decisiones de Sandy tras la radiografía del Laboratorio (87 señales, 48-39):
1) 📐 Compuerta Alt-Line: las alternativas NCAAB (TOTALS y SPREADS) entran a 💵 hasta Δ 2.5 pts, gobernadas por la
   Regla Maestra como módulo propio (sube con 5 de 7 con ROI y CLV positivos, descansa con 2 fallos seguidos).
   Con la compuerta abierta ya no esperan las 50 confirmaciones del tope Micro: el monto lo pone el Kelly del núcleo.
   Δ > 2.5 sigue en 🔍. Biblioteca, spread underdog, correlación y Llave 2 quedan intactos.
2) 💰 Kelly del núcleo como motor oficial del monto en 💵: monto = Kelly del núcleo (con el techo del Escudo y el
   tope del partido), en escalones de $0.25 y con piso coherente de $1.00. Con bankroll chico todo entra a $1.00 y,
   cuando Kelly pide más, la diferencia de peso aparece sola ($1.25, $1.50…).
V3.9.9.1 (11 dic 2026) — auditoría de RAM (ideas de Sandy): gc.collect() al cierre de cada ciclo · topes fijos a los
cachés en memoria (todo lo acumulado vive en /var/data/v2) · las respuestas grandes de The Odds API se sueltan apenas
se procesan · "RAM: XX MB" junto a "Capa B: X/150" en cada ciclo del log · arranque solo con la Regla Maestra 5 de 7.
Real Harvest Radar V3.9.9 ÉLITE (11 dic 2026) — 6 módulos aditivos (ideas de Sandy), núcleo V3.9.8 intacto:
1) 🏛️ Pilares Base: NCAAB|TOTALS y NCAAB|H2H siempre en 💵 (nunca bajan por varianza corta) · ⚖️ Regla Maestra para
   todo lo demás: sube a 💵 con 5 de 7 (ROI y CLV positivos), baja al disco con 2 fallos seguidos; corre al liquidar,
   en el cierre de las 4 AM y al arrancar (retroactiva sobre /var/data/v2). NCAAB|SPREADS madura en 🔍.
2) 🎯 Combinadas (Sinergia Interna y Sinergia Cruzada, 2 o 3 piezas, pago libre) incubando en silencio en el disco.
3) 💰 Motor de Capital: el ROI y el Kelly del núcleo mandan · ajuste por cuota · Escudo de Ganancias con pico máximo
   (techo 1% → 2.5% → 5%, se contrae ante fallos o 5% de retroceso) · piso $1.00 plano MICRO cuando Kelly ≥ $0.50.
4) NCAAB|H2H por calidad de precio en todo su rango (incluido 5%+ con fuente afilada y cuota fresca) · Llave 2
   "confianza alta" solo con 2+ variables a favor con fuente ligadas al mercado, 0 en contra y 40%+ de cobertura.
5) 🌊 Canalizador de Flujo Puro (movimientos afilados que Hard Rock no ha seguido) en incubación silenciosa ·
   escaneo cada 8 min en horas pico y en las ventanas previas al partido.
6) Reconexión silenciosa de comandos (Errno 104) · Capa B X/150 en el log · CLV operativo y CLV sombras separados ·
   un solo ROI por señal · "Dónde enfocar capital" por muestra · progreso 5 de 7 y 30 por vertical · fecha de cierre
   corregida · el auditor cierra con una acción concreta.
Real Harvest Radar V3.9.8 ÉLITE (9 dic 2026) — el ecosistema aprende solo (ideas de Sandy): 🗺️ mapa de madurez vivo
en /var/data/v2 (sube a 💵 con 30+ cerradas, ROI y CLV positivos y 55%+ ganando al cierre; vuelve a 🔍 si sus últimas
20 dan ROI y CLV negativos; /promover y /laboratorio de Sandy siempre mandan) · 📏 pisos dinámicos (un paso por noche,
piso duro 2.0%) · 🧭 Capa E "¿Quién gana y quién pierde?" dentro de la misma llamada de la Llave 2, medida contra
Pinnacle y el resultado; con 50+ cerradas a favor pasa a filtro oficial · alertas en texto, orden 1-10 (V3.9.6-V3.9.7).
Real Harvest Radar V3.9.5 ÉLITE (8 dic 2026) — Bloque 1 (ideas de Sandy): 💵 COSECHA / 🔍 LABORATORIO como lenguaje
único; mapa de madurez por liga × mercado (MADUREZ, /madurez, /promover, /laboratorio); biblioteca con los números
reales que puede decir NO (la señal pasa a 🔍 con su motivo); una sola entrada 💵 por partido con 🔀 GIRO y
📌 CORRELACIÓN; Llave 2 en contra con confianza alta → 🔍; ⬆️ SUBIÓ POR ALT medido aparte; conteo exacto de la
Llave 2; 5 columnas nuevas en /var/data/v2 (modo, motivo_observacion, conflicto_partido, subio_por_alt, roi_original).
V3.9.4 ÉLITE · fuentes.py (8 dic 2026) — comando /fuentes (diagnóstico $0 desde Telegram).
V3.9.3 + fuentes.py (8 dic 2026) — la Llave 2 recibe hasta 19 variables con fuente directa
($0: ESPN, CollegeBasketballData, Covers, RotoWire, Google News, Open-Meteo) y busca en la web solo lo que falta;
sin datos dice SIN COBERTURA (nunca un falso NEUTRAL de confianza alta). Núcleo V3.9.3 intacto.
V3.9.3 ÉLITE (7 dic 2026) — reglas del Registro (ideas de Sandy y análisis de 242 jugadas):
5%+ de ventaja estimada nunca es 🌠 (va 10-28) y su lado contrario se mide en sombra; moneyline con inversión
solo por debajo de +150; spreads underdog y de 10+ puntos a 🔍; CLV limpio en /export y CSV automático cada noche;
tope firme de 3% por partido contando solo dinero real; alerta de 5 líneas con ID consecutivo y referencia a la
señal original; evaluar_categorias decide con dinero real.
V3.9.2 ÉLITE (7 dic 2026) — bloque 1-2-3 (ideas de Sandy): Kelly guía mientras la calibración
completa sus confirmaciones en vivo; confianza única según la muestra (n / (n + 40)) en alertas, voz y reporte;
reporte con ROI real (ganancia ÷ invertido), bankroll exacto, desgloses solo con inversión y acumulado de todo el disco.
V3.9.1 ÉLITE (6 dic 2026) — la Llave 2 consulta la biblioteca enriquecida rh-libros-v2 (deporte de la
señal + fichas generales + lecciones en vivo) antes de buscar en la web, y dice qué principio usó.
V3.9 ÉLITE (6 dic 2026) — Doble Llave (ideas de Sandy): Capa A contexto automático (ESPN),
Capa B auditor V10.12 con búsqueda web que actualiza la alerta, Capa C 🌠🌠, Capa D medición por etiqueta;
alternativas NCAAB ≤ 1.5 pts suben a 🌠 con tope Micro hasta confirmarse en vivo.
V3.8.2 ÉLITE (6 dic 2026) — citas de cierre (CLV real, ideas de Sandy): cada señal y cada sombra
exacta se mide contra Pinnacle/consenso afilado sin margen 10 y 3 min antes del partido, en una sola llamada por deporte,
con las citas guardadas en SQLite; los movimientos de línea se convierten a CLV %; la voz avisa pausas y reactivaciones.
V3.8.1 ÉLITE — formato en dos bloques (idea de Sandy): arriba lo que se ejecuta,
abajo el seguimiento de patrones; lenguaje de inversión (🌠 INVERSIÓN VALIDADA / 🔍 EN MONITOREO); MIN_INVERSION_USD.
Base V3.8.1 — 🌠 con monto jugable (mínimo de la casa), biblioteca enfocada
en el deporte de la señal, textos al día. Núcleo, pisos y etiquetas de la V3.8 intactos.
V3.8 ÉLITE (6 dic 2026) — /importar historial (medio peso), lectura inteligente de la biblioteca,
regla fija spreads +20 sin Pinnacle → 🔍, líneas de cuarto, solo mercados principales.
V3.7.2 (5 dic 2026) — dónde empieza la cosecha por deporte y mercado (con el porqué) y patrones diarios.
V3.7.1 — compara Kelly núcleo vs calibrado y sugiere programación por área.
V3.7 — La voz del radar (idea de Sandy): cierre 4:00 AM, autodiagnóstico,
Kelly calibrado con incertidumbre, señales sombra, propuestas de piso y freno del 10% con /aprobar.
Incluye V3.6 ÉLITE — sobre V3.5.2.1: bankroll USD por escalón, etiqueta
🌠 Cosecha / 🔍 Calibración, liquidación /scores cada 4 h, filtro adaptativo por categoría,
reporte 9:00 AM ET, /reporte y /export. Núcleo intacto.
Motor +EV / ROI para Hard Rock Bet (Florida)
V3.5.2 (idea de Sandy): una sola señal por partido y mercado (sin Over+Under ni dos líneas
del mismo lado), salvo ROI excepcional; sin re-envíos por tiempo; memoria que sobrevive reinicios.
Base V3.4 ÉLITE intacta + piso mínimo 2.5% + auditoría 92 libros + persistencia (DATA_DIR)
SQLite/CSV + cierre de CLV + Kelly dinámico por perfil + endpoint /stats.
"""
import os
import json
import re
import time
import csv
import shutil
import contextlib
import math
import html
import gzip
import random
import signal
import gc
import sqlite3
import threading
import statistics
import difflib
import urllib.request
import urllib.parse
import urllib.error
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from openai import OpenAI
from pinecone import Pinecone
# V3.9.6: las alertas vuelven a ser mensajes de texto normales de Telegram (sin tarjetas PNG, sin tarjeta.py)
try:
    import fuentes as FUENTES   # capa de datos $0 para la Llave 2 (fuentes.py)
except Exception as _e_fuentes:
    FUENTES = None
    print(f"[FUENTES] no disponible: {type(_e_fuentes).__name__}: {_e_fuentes}")

# =====================================================================
# V3.9.5 · MAPA DE MADUREZ POR VERTICAL (liga × mercado) — idea de Sandy
#   💵 COSECHA     → la vertical ya está alineada: sus señales pueden salir para invertir.
#   🔍 LABORATORIO → la vertical sigue viva capturando datos y afinándose; sus señales salen en observación.
#   Todas las ligas y mercados siguen escaneando siempre. Este mapa solo decide si una señal puede ser 💵.
#   Cambio rápido sin deploy desde Telegram: /promover NBA TOTALS · /laboratorio NBA TOTALS · /madurez
#   (lo que cambies por Telegram se guarda en /var/data/v2 y manda sobre este diccionario).
# =====================================================================
MADUREZ = {
    # NCAAB: la vertical con más muestra en vivo (análisis del Registro 30 nov – 8 dic)
    "NCAAB|TOTALS": "COSECHA",
    "NCAAB|SPREADS": "LABORATORIO",   # V3.9.9: madura en 🔍 hasta cumplir la Regla Maestra (5 de 7)
    "NCAAB|H2H": "COSECHA",
    # El resto sigue en laboratorio hasta confirmar con resultados y CLV
    "NBA|TOTALS": "LABORATORIO", "NBA|SPREADS": "LABORATORIO", "NBA|H2H": "LABORATORIO",
    "NCAAW|TOTALS": "LABORATORIO", "NCAAW|SPREADS": "LABORATORIO", "NCAAW|H2H": "LABORATORIO",
    "NFL|TOTALS": "LABORATORIO", "NFL|SPREADS": "LABORATORIO", "NFL|H2H": "LABORATORIO",
    "NCAAF|TOTALS": "LABORATORIO", "NCAAF|SPREADS": "LABORATORIO", "NCAAF|H2H": "LABORATORIO",
    "NHL|TOTALS": "LABORATORIO", "NHL|SPREADS": "LABORATORIO", "NHL|H2H": "LABORATORIO",
    "EPL|TOTALS": "LABORATORIO", "EPL|SPREADS": "LABORATORIO", "EPL|H2H": "LABORATORIO",
    "LALIGA|TOTALS": "LABORATORIO", "LALIGA|SPREADS": "LABORATORIO", "LALIGA|H2H": "LABORATORIO",
    "SERIEA|TOTALS": "LABORATORIO", "SERIEA|SPREADS": "LABORATORIO", "SERIEA|H2H": "LABORATORIO",
    "UCL|TOTALS": "LABORATORIO", "UCL|SPREADS": "LABORATORIO", "UCL|H2H": "LABORATORIO",
}
MADUREZ_DEFAULT = "LABORATORIO"   # cualquier vertical que no esté en el mapa

# V3.9.8 · el ecosistema aprende solo (variables opcionales en Render)
MAPA_VIVO_ON = os.getenv("MAPA_VIVO", "false").lower() == "true"   # V4.3.6: sin graduación clásica 30+; manda el 3 de 3
MV_PROMO_N = int(os.getenv("MV_PROMO_N", "30"))                      # señales cerradas en vivo para subir a 💵
MV_PROMO_GANA_CIERRE = float(os.getenv("MV_PROMO_GANA_CIERRE", "0.55"))
MV_PROMO_MIN_CLV_N = int(os.getenv("MV_PROMO_MIN_CLV_N", "15"))      # mínimo de señales con cierre medido
MV_BAJA_N = int(os.getenv("MV_BAJA_N", "20"))                        # últimas N para regresar a 🔍
PISOS_AUTO_ON = os.getenv("PISOS_AUTO", "true").lower() == "true"
PISO_DURO = float(os.getenv("PISO_DURO", "0.02"))                    # nunca por debajo de 2.0%
CAPA_E_ON = os.getenv("CAPA_E", "true").lower() == "true"
CAPA_E_N = int(os.getenv("CAPA_E_N", "50"))                          # V4.3.6: sin uso (la Capa E ya no es filtro)
CAPAE_MAX_DEMORA_SEG = int(os.getenv("CAPAE_MAX_DEMORA_SEG", "900"))   # V4.3.7: la lectura de la Capa E debe llegar en 15 min
CAPA_E_MARGEN = float(os.getenv("CAPA_E_MARGEN", "0.03"))            # como filtro: baja una 💵 si su lectura queda 3 pts bajo el mercado
# V3.9.8 (regla 1 de Sandy): el 🔍 Laboratorio se guarda, liquida y mide en silencio en /var/data/v2; a Telegram
# solo llega la 💵 Cosecha. /silencio off lo vuelve a mostrar (o LAB_SILENCIOSO=false en Render).
LAB_SILENCIOSO_DEF = os.getenv("LAB_SILENCIOSO", "true").lower() == "true"

# V3.9.9 · Pilares Base y Regla Maestra (ideas de Sandy)
# V3.9.9.4: PILARES vacío por defecto → todas las verticales siguen la Rotación Estacional (1 fallo hiberna, 5 de 7 regresa)
PILARES = {p.strip().upper() for p in os.getenv("PILARES", "").split(",") if p.strip()}
# V3.9.9.4: grupos cuyas reglas de ENTRADA se conservan (ROI del núcleo sin recorte de calibración, sin pausa por categoría)
NUCLEO_GRUPOS = {p.strip().upper() for p in os.getenv("NUCLEO_GRUPOS", "NCAAB|TOTALS,NCAAB|H2H").split(",") if p.strip()}
REGLA_MAESTRA_ON = os.getenv("REGLA_MAESTRA", "true").lower() == "true"
RM_VENTANA = int(os.getenv("RM_VENTANA", "7"))          # últimas N cerradas
RM_GANADAS = int(os.getenv("RM_GANADAS", "5"))          # ganadas dentro de la ventana para subir
RM_FALLOS = int(os.getenv("RM_FALLOS", "1"))            # V3.9.9.3: 1 fallo → hiberna en el disco (Rotación Estacional)
RM_MIN_CLV_N = int(os.getenv("RM_MIN_CLV_N", "3"))      # mínimo de cierres medidos dentro de la ventana
# V3.9.9 · Motor de Capital
KELLY_NUCLEO = os.getenv("KELLY_NUCLEO", "true").lower() == "true"        # el Kelly del núcleo decide el monto
NUCLEO_MANDA_ENTRADA = os.getenv("NUCLEO_MANDA_ENTRADA", "true").lower() == "true"  # sin recorte de calibración en pilares
ESCUDO_ON = os.getenv("ESCUDO", "true").lower() == "true"
ESCUDO_TECHOS = [float(x) for x in os.getenv("ESCUDO_TECHOS", "0.05,0.05,0.05").split(",")]   # V3.9.9.3: techo 5%
ESCUDO_RETROCESO = float(os.getenv("ESCUDO_RETROCESO", "0.05"))           # 5% bajo el pico máximo → piso
PISO_PLANO_USD = float(os.getenv("PISO_PLANO_USD", "1.00"))                # entrada plana mientras el bankroll es chico
PISO_PLANO_KELLY_USD = float(os.getenv("PISO_PLANO_KELLY_USD", "0.50"))    # Kelly del núcleo mínimo para entrar
PISO_PLANO_HASTA = float(os.getenv("PISO_PLANO_HASTA", "200"))             # la regla del $1 plano aplica hasta este bankroll
# V3.9.9.2 · Kelly del núcleo como motor oficial del monto (decisión de Sandy, 12 dic)
KELLY_PROPORCIONAL = os.getenv("KELLY_PROPORCIONAL", "true").lower() == "true"  # monto = Kelly del núcleo con piso
MONTO_ESCALON_USD = float(os.getenv("MONTO_ESCALON_USD", "0.25"))          # el monto se redondea en escalones de $0.25
# V3.9.9.3 · 🌱 Rotación Estacional (decisión de Sandy, 12 dic)
STAKE_FIJO_ON = os.getenv("STAKE_FIJO", "false").lower() == "true"         # V4.0: reemplazado por el Medio Kelly Dinámico
STAKE_FIJO_PCT = float(os.getenv("STAKE_FIJO_PCT", "0.05"))                # 5.0% del bankroll actual
EXPOSICION_MAX_PCT = float(os.getenv("EXPOSICION_MAX_PCT", "0.30"))        # V4.0 ÉLITE: 30% del bankroll en 💵 abiertas a la vez
# V4.0 ÉLITE · 🪜 Escalera Firme de Cosecha Validada (decisión de Sandy, 12 dic)
ESCALERA_ON = os.getenv("ESCALERA", "true").lower() == "true"
ESCALERA_BASE = 1000.0                                                      # referencia fija de la escalera
ESCALERA_BANKROLL = float(os.getenv("ESCALERA_BANKROLL", "1000"))          # único parámetro: $2000 → $100/$150/$200 · escudo $50
ESCALERA_USD = {"n1": 50.0, "n2": 75.0, "n3": 100.0, "escudo": 25.0}       # montos sobre la base de $1,000
ESCALERA_NOMBRE = {"n1": "Nivel 1", "n2": "Nivel 2", "n3": "Nivel 3", "escudo": "Escudo",
                   "minimo": "Monto mínimo", "n1_360": "Nivel 1", "muestra": "Monto por muestra"}
ESCALERA_ROI_N2 = 0.035                                                     # ROI calibrado para Nivel 2
ESCALERA_ROI_N3 = 0.042                                                     # ROI calibrado para Nivel 3
ESCALERA_ROI_TECHO = 0.05                                                   # Nivel 3 solo hasta 4.9%; 5%+ sigue en 🔍 con sombra
ESCALERA_FALLOS = 2                                                         # 2 fallos seguidos → Escudo hasta 1 acierto
CAPA_A_COLCHON = float(os.getenv("CAPA_A_COLCHON", "3.0"))                 # puntos a favor en la proyección de Capa A
# V4.0 · 🧮 Motor de crecimiento compuesto (todo configurable desde Render)
MOTOR_V4 = os.getenv("MOTOR_V4", "true").lower() == "true"
V4_FRACCION_KELLY = float(os.getenv("V4_FRACCION_KELLY", "0.50"))          # medio Kelly
V4_TECHO_POS = float(os.getenv("V4_TECHO_POS", "0.05"))                    # min(0.05, …) al final
V4_LAMBDA = float(os.getenv("V4_LAMBDA", "0.50"))                          # λ: cuánto de la ventaja del modelo se suma
V4_CLV_CAP_MAX = float(os.getenv("V4_CLV_CAP_MAX", "0.03"))                # tope absoluto del ajuste (3 pts de probabilidad)
V4_GAMMA = float(os.getenv("V4_GAMMA", "0.97"))                            # olvido exponencial por vertical
V4_PERCENTIL = float(os.getenv("V4_PERCENTIL", "0.20"))                    # percentil de la Beta contra el equilibrio
V4_SV_ESCALA = float(os.getenv("V4_SV_ESCALA", "0.03"))                    # margen sobre el equilibrio para s_v = 1
V4_PRIOR_A = float(os.getenv("V4_PRIOR_A", "1.0"))                         # Beta(1,1) de partida
V4_PRIOR_B = float(os.getenv("V4_PRIOR_B", "1.0"))
# V3.9.9 · NCAAB|H2H por calidad de precio
H2H_LIBRE_ON = os.getenv("H2H_LIBRE", "true").lower() == "true"
H2H_LIBRE_ROI_MAX = float(os.getenv("H2H_LIBRE_ROI_MAX", "0.18"))
H2H_FRESCURA_SEG = int(os.getenv("H2H_FRESCURA_SEG", "120"))
# V3.9.9 · Combinadas y Flujo Puro (incuban en silencio en el disco)
COMB_ON = os.getenv("COMBINADAS", "true").lower() == "true"
COMB_ROI_PIEZA_MIN = float(os.getenv("COMB_ROI_PIEZA_MIN", "0.025"))
COMB_ROI_PIEZA_MAX = float(os.getenv("COMB_ROI_PIEZA_MAX", "0.05"))
COMB_MAX_DIA = int(os.getenv("COMB_MAX_DIA", "4"))
FLUJO_ON = os.getenv("FLUJO_PURO", "true").lower() == "true"
FLUJO_DP_MIN = float(os.getenv("FLUJO_DP_MIN", "0.015"))   # el precio afilado se movió 1.5+ puntos de probabilidad
# V4.3.3 · 🐺 Competidor B (idea de Sandy): underdogs moderados +110 a +200 con ventaja de precio, en paralelo al Ecosistema A
DOG_ON = os.getenv("COMPETIDOR_B", "true").lower() == "true"
DOG_CUOTA_MIN = float(os.getenv("DOG_CUOTA_MIN", "2.10"))    # +110
DOG_CUOTA_MAX = float(os.getenv("DOG_CUOTA_MAX", "3.00"))    # +200
DOG_ROI_MIN = float(os.getenv("DOG_ROI_MIN", "0.015"))      # ventaja de precio mínima frente al precio justo
# V4.3.3 · 🔑 Llave 2 quirúrgica: solo estas variables (datos duros) pueden frenar una señal
LLAVE2_DUROS = ("lesiones", "movimiento_linea")
PRE_PARTIDO_H = float(os.getenv("PRE_PARTIDO_H", "4.0"))   # ventana previa al partido con escaneo turbo
# V4.1 · ⏱️ Reloj por cercanía (cada deporte según su próximo partido, 24/7)
GAP_CALIENTE_PICO = int(os.getenv("GAP_CALIENTE_PICO", "180"))   # partido a ≤ PRE_PARTIDO_H y hora pico: 3 min
GAP_CALIENTE = int(os.getenv("GAP_CALIENTE", "240"))             # partido a ≤ PRE_PARTIDO_H fuera de pico: 4 min
GAP_TIBIO = int(os.getenv("GAP_TIBIO", "300"))                   # partido a ≤ GAP_TIBIO_H: 5 min
GAP_TIBIO_H = float(os.getenv("GAP_TIBIO_H", "6.0"))
GAP_LEJOS = int(os.getenv("GAP_LEJOS", "1200"))                  # partido a más de GAP_TIBIO_H: 20 min
# V4.1 · Gobernador de créditos (The Odds API)
CREDITOS_RESERVA = int(os.getenv("CREDITOS_RESERVA", "1500"))    # nunca se planifica gastar esta reserva
CREDITOS_RENUEVAN = (os.getenv("CREDITOS_RENUEVAN") or "").strip()  # AAAA-MM-DD; vacío = día 1 del mes siguiente
RITMO_MAX = float(os.getenv("RITMO_MAX", "4.0"))                 # cuánto puede estirar los intervalos como máximo
# V4.1 · 📰 Capa N: noticias y bajas antes del filtro de la biblioteca
NOTICIAS_PREVIAS_ON = os.getenv("NOTICIAS_PREVIAS", "true").lower() == "true"
NOTICIAS_TTL_SEG = int(os.getenv("NOTICIAS_TTL_SEG", "600"))     # una lectura por partido cada 10 min
NOTICIAS_MAX_CHARS = int(os.getenv("NOTICIAS_MAX_CHARS", "1200"))
NOTICIAS_VARIABLES = ("lesiones", "rotaciones", "coach_nuevo")
# V4.2 · 🛡️ Jerarquía del Escudo y 📚 bloque "NO de la biblioteca"
ESCUDO_PISO_PCT = float(os.getenv("ESCUDO_PISO_PCT", "0.025"))   # tope de toda 💵 mientras el bankroll esté bajo el pico
ESCUDO_TOLERANCIA = float(os.getenv("ESCUDO_TOLERANCIA", "0.0"))  # caída desde el pico que ya cuenta como "debajo"
BIBNO_ON = os.getenv("BIBNO", "true").lower() == "true"
BIBNO_MIN_N = int(os.getenv("BIBNO_MIN_N", "0"))                  # V4.3: sin espera (la Regla Maestra 360° decide)
# V4.3 · ⚖️ Regla Maestra 360°
RM360_ON = os.getenv("RM360", "true").lower() == "true"
RM360_N = int(os.getenv("RM360_N", "3"))                          # partidos ganados seguidos para subir
RM360_CLV_MIN = float(os.getenv("RM360_CLV_MIN", "0.0"))          # V4.3.1: CLV promedio de la racha ≥ 0.0%
# V4.3.2: validación estricta · solo cuentan los partidos con CLV real medido al cierre (los "sin CLV" se ignoran)
ESPEJO_ON = os.getenv("ESPEJO", "true").lower() == "true"
RM_TXT = f"{RM360_N} de {RM360_N} ganados con CLV medido y promedio ≥ {RM360_CLV_MIN * 100:.1f}%"
BIBNO_PREFIJO = "la biblioteca dice NO"
# V4.4 ÉLITE · 🛤️ carriles propios, ⚡ Doble Alineación y escalera de capital (decisiones de Sandy, 17 dic)
CAPAE_SPLIT_ON = os.getenv("CAPAE_SPLIT", "true").lower() == "true"       # Capa E opuesta: Over y Under por separado
FLUJO_SPLIT_ON = os.getenv("FLUJO_SPLIT", "true").lower() == "true"       # Flujo Puro: totales, spreads y moneyline
BIBNO_MUESTRA_ON = os.getenv("BIBNO_MUESTRA", "true").lower() == "true"   # Bloque NO por muestra sólida
BIBNO_MUESTRA_N = int(os.getenv("BIBNO_MUESTRA_N", "30"))                 # cerradas mínimas para subir a 💵
BIBNO_MUESTRA_CLV_N = int(os.getenv("BIBNO_MUESTRA_CLV_N", "10"))         # cierres con CLV medido dentro de la muestra
BIBNO_VENTANA = int(os.getenv("BIBNO_VENTANA", "20"))                     # se sostiene mientras sus últimas 20 rindan
COMB_CLV_ON = os.getenv("COMB_CLV", "true").lower() == "true"             # combinadas: 3 de 3 con CLV + ROI positivo
ESCALERA_V44_ON = os.getenv("ESCALERA_V44", "true").lower() == "true"     # escalera por Doble Alineación
PISO_VALIDADA_ON = os.getenv("PISO_VALIDADA", "true").lower() == "true"   # $25 fijo manda sobre el 2.5% bajo el pico
TECHO_DA = float(os.getenv("TECHO_DA", "0.105"))                          # techo solo para $75 y $100 en Doble Alineación
DA_CLV_N2 = float(os.getenv("DA_CLV_N2", "0.02"))      # $75: CLV de cierre promedio de las 3 ≥ 2.0%
DA_VENT_N2 = float(os.getenv("DA_VENT_N2", "0.030"))   #      y ventaja de entrada de la señal ≥ 3.0%
DA_CLV_N3 = float(os.getenv("DA_CLV_N3", "0.03"))      # $100: CLV de cierre promedio de las 3 ≥ 3.0%
DA_VENT_N3 = float(os.getenv("DA_VENT_N3", "0.035"))   #       y ventaja de entrada de la señal ≥ 3.5%
VOZ_PROACTIVA_ON = os.getenv("VOZ_PROACTIVA", "true").lower() == "true"   # carriles acelerando / en zona de ajuste
ACELERA_CLV_MIN = float(os.getenv("ACELERA_CLV_MIN", "0.02"))             # M5 de arranque para "acelerando"
# V4.5 ÉLITE · 🌾 Cosecha validada en disco, ❄️ Invernal y 🔭 Descubridor abierto (decisiones de Sandy, 19 dic)
V45_ON = os.getenv("V45", "true").lower() == "true"
CAPITAL_REAL_DESDE = (os.getenv("CAPITAL_REAL_DESDE") or "").strip()      # AAAA-MM-DD: el bankroll cuenta desde aquí
UNIDAD_V45_ON = os.getenv("UNIDAD_V45", "true").lower() == "true"         # escalera $25 → $50 → $75 → $100 sobre $1,000
UNIDAD_PCTS = [float(x) for x in os.getenv("UNIDAD_PCTS", "0.025,0.05,0.075,0.10").split(",")]  # escudo,n1,n2,n3
UNIDAD_MIN_USD = float(os.getenv("UNIDAD_MIN_USD", "25"))                 # entrada mínima: $25
DA_SOLO_CIERRE = os.getenv("DA_SOLO_CIERRE", "true").lower() == "true"    # el CLV de cierre es el juez principal
DEVIG_DOBLE_ON = os.getenv("DEVIG_DOBLE", "true").lower() == "true"       # potencia + proporcional, el más conservador
SHARPS_DIV_MAX = float(os.getenv("SHARPS_DIV_MAX", "0.03"))               # Pinnacle vs Circa: 3 puntos de probabilidad
SHARPS_DIV_TXT = "⚖️ SHARPS DIVIDIDOS"
CIERRE_INSTANTE_ON = os.getenv("CIERRE_INSTANTE", "true").lower() == "true"
CIERRE_RAPIDO_MIN = int(os.getenv("CIERRE_RAPIDO_MIN", "15"))             # cada cuánto se busca el marcador final
AVISOS_A_VOZ = os.getenv("AVISOS_A_VOZ", "true").lower() == "true"        # de día solo Cosecha; lo demás a la Voz
DESC_ON = os.getenv("DESCUBRIDOR", "true").lower() == "true"
DESC_CADA_MIN = int(os.getenv("DESC_CADA_MIN", "20"))
DESC_DIAS = int(os.getenv("DESC_DIAS", "45"))
DESC_CTX_MAX = int(os.getenv("DESC_CTX_MAX", "60"))                       # contextos ESPN nuevos por pasada
# V4.5.5 · 🌾 Cosecha por sub-patrón (decisión de Sandy, 23 dic)
RENTA_PEDIDA = os.getenv("RENTA", "true").lower() == "true"
RENTA_ON = False                                                          # se activa al cargar descubridor.py (V4.5.5)
RENTA_DINERO = os.getenv("RENTA_DINERO", "true").lower() == "true"        # false: mide y decide, sin poner dinero
RENTA_MIN_N = int(os.getenv("RENTA_MIN_N", "15"))                         # cerradas mínimas del sub-patrón
RENTA_MIN_DEPORTE = os.getenv("RENTA_MIN_DEPORTE", "NFL:10,NCAAF:10,EPL:10,LALIGA:10,SERIEA:10,UCL:10")  # juegan por semana
TEMPRANA_ON = os.getenv("TEMPRANA", "true").lower() == "true"             # motor de detección temprana
TEMPRANA_N = max(2, int(os.getenv("TEMPRANA_N", "2")))                    # ganadas seguidas con CLV a favor
TEMPRANA_DIAS = int(os.getenv("TEMPRANA_DIAS", "3"))                      # vigencia en deportes de juego diario
TEMPRANA_DIAS_DEPORTE = os.getenv("TEMPRANA_DIAS_DEPORTE", "NFL:10,NCAAF:10,EPL:10,LALIGA:10,SERIEA:10,UCL:16")
LIBRE_ON = os.getenv("LIBRE", "true").lower() == "true"                    # descubrimiento libre
LIBRE_AZAR = min(0.5, float(os.getenv("LIBRE_AZAR", "0.10")))             # cuánto puede explicar la suerte sola
INTER_N = int(os.getenv("INTER_N", "4"))                                  # ventana intermedia (0 = apagada)
FILTROS_DINERO = os.getenv("FILTROS_DINERO", "false").lower() == "true"             # motor de filtros puros
COMBINACIONES_DINERO = os.getenv("COMBINACIONES_DINERO", "false").lower() == "true"  # motor de pares de condiciones
MOTOR_FRENO_N = int(os.getenv("MOTOR_FRENO_N", "20"))                     # 0 = sin freno propio
RENTA_K = float(os.getenv("RENTA_K", "40"))                               # peso de la cuota frente a la muestra
RENTA_TOPE = min(0.05, float(os.getenv("RENTA_TOPE", "0.05")))            # tope por entrada, nunca más de 5%
RENTA_CLV_N = int(os.getenv("RENTA_CLV_N", "5"))                          # cierres con CLV para dejar crecer el monto
COMB_DINERO = os.getenv("COMB_DINERO", "false").lower() == "true"         # combinadas: solo medición
RESPALDOS_MAX = int(os.getenv("RESPALDOS_MAX", "3"))
RM_BAJA_TXT = "hiberna con 1 fallo en Cosecha"
VERSION_RADAR = "4.5.5"
PLAN_CREDITOS = int(os.getenv("PLAN_CREDITOS", "5000000"))
LIGERA_INI_ET = float(os.getenv("LIGERA_INI_ET", "1"))
LIGERA_FIN_ET = float(os.getenv("LIGERA_FIN_ET", "9"))
LIGERA_FACTOR = float(os.getenv("LIGERA_FACTOR", "3"))

# --- LLAVES DESDE VARIABLES DE ENTORNO (Render -> Environment) ---
ODDS_API_KEY = (os.getenv("ODDS_API_KEY") or "").strip()
OPENAI_API_KEY = (os.getenv("OPENAI_API_KEY") or "").strip()
PINECONE_API_KEY = (os.getenv("PINECONE_API_KEY") or "").strip()
TELEGRAM_BOT_TOKEN = (os.getenv("TELEGRAM_BOT_TOKEN") or "").strip()
TELEGRAM_CHAT_ID = (os.getenv("TELEGRAM_CHAT_ID") or "").strip()

PINECONE_INDEX_NAME = (os.getenv("PINECONE_INDEX") or "rh-vectors-1024-v1").strip()
PINECONE_NAMESPACE = (os.getenv("PINECONE_NAMESPACE") or "rh-te3small-1024-v1").strip()

# --- PERSISTENCIA EN RENDER (DATA_DIR) ---
DATA_DIR = (os.getenv("DATA_DIR") or ".").strip()
DB_FILE = os.getenv("DB_FILE", os.path.join(DATA_DIR, "real_harvest_v35.db"))
# V4.3.8 · 🌱 Capa de Vida y Régimen de Patrones (módulo aparte; si falta, el radar sigue igual)
try:
    import vida_patrones as vida
    if RENTA_PEDIDA and getattr(vida, "VERSION", "") != VERSION_RADAR:
        raise ImportError(f"vida_patrones.py no es la versión {VERSION_RADAR}")
    vida.configurar(DATA_DIR)
    VIDA_ON = os.getenv("VIDA_ON", "true").lower() != "false"
except Exception as _e_vida:
    vida = None
    VIDA_ON = False
    print(f"[VIDA] módulo no disponible: {type(_e_vida).__name__}: {_e_vida}")
# V4.4 · 🛤️ permanencia y rendimiento de cada carril en Telegram (módulo aparte; si falta, el radar sigue igual)
try:
    import carriles
    if RENTA_PEDIDA and getattr(carriles, "VERSION", "") != VERSION_RADAR:
        raise ImportError(f"carriles.py no es la versión {VERSION_RADAR}")
    carriles.configurar(DATA_DIR)
    CARRILES_ON = os.getenv("CARRILES_ON", "true").lower() != "false"
except Exception as _e_car:
    carriles = None
    CARRILES_ON = False
    print(f"[CARRILES] módulo no disponible: {type(_e_car).__name__}: {_e_car}")

# Inicialización segura del Cerebro RAG (92 libros)
oai_client = None
rh_index = None

try:
    if OPENAI_API_KEY:
        oai_client = OpenAI(api_key=OPENAI_API_KEY, timeout=15.0)
except Exception as e:
    print(f"Error inicializando OpenAI: {type(e).__name__}: {e}")

try:
    if PINECONE_API_KEY:
        pc = Pinecone(api_key=PINECONE_API_KEY)
        rh_index = pc.Index(PINECONE_INDEX_NAME)
except Exception as e:
    print(f"Error inicializando Pinecone: {type(e).__name__}: {e}")

AUDIT_CACHE = {}
# V3.9.9.1 · topes fijos de memoria (lo acumulado vive en /var/data/v2, no en RAM)
AUDIT_CACHE_MAX = int(os.getenv("AUDIT_CACHE_MAX", "400"))
RAG_SCORES_MAX = int(os.getenv("RAG_SCORES_MAX", "200"))
LAST_P_HORAS = float(os.getenv("LAST_P_HORAS", "30"))
LAST_P_MAX = int(os.getenv("LAST_P_MAX", "6000"))
MAPA_EQ_MAX = int(os.getenv("MAPA_EQ_MAX", "1500"))

# V3.8: lectura inteligente (idea de Sandy: "que lea lo necesario")
RAG_BUSCAR = int(os.getenv("RAG_BUSCAR", "15"))
RAG_MIN = int(os.getenv("RAG_MIN", "3"))
RAG_MAX = int(os.getenv("RAG_MAX", "12"))
RAG_SIM_MIN = float(os.getenv("RAG_SIM_MIN", "0.40"))
RAG_GAP = float(os.getenv("RAG_GAP", "0.08"))   # solo fragmentos cercanos al mejor
FICHA_DEPORTE = {
    "basketball_nba": "NBA - basketball_nba (ficha de deporte)",
    "basketball_ncaab": "NCAAB - basketball_ncaab baloncesto universitario masculino (ficha de deporte)",
    "basketball_ncaaw": "NCAAW - basketball_ncaaw baloncesto universitario femenino (ficha de deporte)",
    "americanfootball_nfl": "NFL - americanfootball_nfl (ficha de deporte)",
    "americanfootball_ncaaf": "NCAAF - americanfootball_ncaaf fútbol americano universitario (ficha de deporte)",
    "icehockey_nhl": "NHL - icehockey_nhl (ficha de deporte)",
    "soccer_epl": "Premier League - soccer_epl (ficha de deporte)",
    "soccer_spain_la_liga": "La Liga y Serie A - soccer_spain_la_liga, soccer_italy_serie_a (ficha de deporte)",
    "soccer_italy_serie_a": "La Liga y Serie A - soccer_spain_la_liga, soccer_italy_serie_a (ficha de deporte)",
    "soccer_uefa_champs_league": "Champions League - soccer_uefa_champs_league (ficha de deporte)",
}
FICHA_KELLY = "Edward O. Thorp - Beat the Dealer y el Kelly en la práctica (ficha profunda)"


def lectura_inteligente(vector, deporte: str) -> list:
    """Devuelve los fragmentos realmente relevantes: entre RAG_MIN y RAG_MAX, cerca del mejor,
    y siempre la ficha del deporte y un principio de Kelly."""
    res = rh_index.query(vector=vector, top_k=RAG_BUSCAR, namespace=PINECONE_NAMESPACE, include_metadata=True)
    matches = list(getattr(res, "matches", []) or [])
    if not matches:
        return []
    # V3.8.1: biblioteca enfocada. Las fichas de otros deportes no entran en la lectura.
    propia = FICHA_DEPORTE.get(deporte)
    ajenas = set(FICHA_DEPORTE.values()) - {propia}
    enfocados = [m for m in matches if (getattr(m, "metadata", None) or {}).get("title") not in ajenas]
    if enfocados:
        matches = enfocados
    mejor = float(getattr(matches[0], "score", 0) or 0)
    corte = max(RAG_SIM_MIN, mejor - RAG_GAP)
    elegidos = [m for m in matches if float(getattr(m, "score", 0) or 0) >= corte][:RAG_MAX]
    if len(elegidos) < RAG_MIN:
        elegidos = matches[:RAG_MIN]
    titulos = {(getattr(m, "metadata", None) or {}).get("title") for m in elegidos}
    for obligatorio in (FICHA_DEPORTE.get(deporte), FICHA_KELLY):
        if obligatorio and obligatorio not in titulos:
            try:
                extra = rh_index.query(vector=vector, top_k=1, namespace=PINECONE_NAMESPACE, include_metadata=True,
                                       filter={"title": {"$eq": obligatorio}})
                em = list(getattr(extra, "matches", []) or [])
                if em:
                    elegidos.append(em[0])
                    titulos.add(obligatorio)
            except Exception as e:
                print(f"[RAG] ficha obligatoria: {type(e).__name__}: {e}")
    return elegidos


def titulo_corto(t: str) -> str:
    t = str(t or "")
    return t.split(" - ")[0].split(" (")[0][:28]


def auditar_con_biblioteca(alerta: dict) -> dict:
    """Filtro obligatorio contra los 92 libros. Sin aprobación explícita, bloquea la señal."""
    cache_key = (
        f"{alerta.get('deporte')}|{alerta.get('mercado')}|"
        f"{alerta.get('cuota_hrb')}|{alerta.get('roi_pct')}|"
        f"{alerta.get('delta_pts')}|{alerta.get('fuente')}|{alerta.get('piso_exigido_pct')}|"
        f"{alerta.get('roi_calibrado_pct')}|{alerta.get('capa_a')}|{hash(alerta.get('noticias') or '')}"
    )
    if cache_key in AUDIT_CACHE:
        return AUDIT_CACHE[cache_key]

    if oai_client is None or rh_index is None:
        return {
            "aprobada": False,
            "resumen": "Bloqueada: motor RAG (OpenAI/Pinecone) no inicializado.",
            "principio_clave": "Filtro Obligatorio Biblioteca",
        }

    try:
        query_text = (
            f"Auditoría +EV {alerta['deporte']} mercado {alerta['mercado']} "
            f"cuota {alerta['cuota_hrb']} (dec {alerta.get('cuota_dec')}) "
            f"ROI {alerta['roi_pct']}% nivel {alerta.get('nivel')} "
            f"fuente {alerta.get('fuente')} ({alerta.get('n_casas')} casas) "
            f"alt-line delta {alerta['delta_pts']} puntos gestión Kelly varianza "
            f"piso {alerta.get('piso_exigido_pct')}% calibración en vivo {alerta.get('roi_calibrado_pct')}% "
            f"contexto {alerta.get('capa_a') or ''}"
        )
        emb_resp = oai_client.embeddings.create(
            model="text-embedding-3-small",
            input=query_text,
            dimensions=1024,
        )
        elegidos = lectura_inteligente(emb_resp.data[0].embedding, str(alerta.get("deporte")))
        chunks = []
        try:
            _sc = [float(getattr(m_, "score", 0) or 0) for m_ in elegidos]
            if _sc:
                _lista = RAG_SCORES.setdefault(str(alerta.get("deporte")), [])
                _lista.append(max(_sc))
                del _lista[:-RAG_SCORES_MAX]          # V3.9.9.1: solo los últimos puntajes viven en RAM
        except Exception:
            pass
        libros = []
        for match in elegidos:
            tc = titulo_corto((getattr(match, "metadata", None) or {}).get("title"))
            if tc and tc not in libros:
                libros.append(tc)
        for match in elegidos:
            meta = getattr(match, "metadata", None) or {}
            txt = meta.get("text") or meta.get("chunk_text") or ""
            if txt:
                chunks.append(str(txt))

        if not chunks:
            return {
                "aprobada": False,
                "resumen": "Bloqueada: sin fragmentos de respaldo en la biblioteca.",
                "principio_clave": "Evidencia RAG Requerida",
            }

        contexto_libros = "\n---\n".join(chunks)
        # V3.9.5 (mejora 1): la biblioteca recibe los números reales y puede decir NO.
        # Un NO no borra la señal: la manda a 🔍 LABORATORIO con su motivo para seguir midiéndola.
        prompt_sistema = (
            "Eres el Auditor Cuantitativo de Real Harvest. Recibes los NÚMEROS REALES de una señal y fragmentos "
            "de la biblioteca. Reglas:\n"
            "1) Usa solo los números de SEÑAL. La cuota es exactamente 'cuota_dec' (y 'cuota_hrb' en americano): "
            "nunca menciones otra cuota, probabilidad o ROI distinto a los que recibes.\n"
            "2) La ventaja de precio de la Primera Llave es la base: por defecto 'aprobada': true. Usa los principios "
            "de la biblioteca para explicar la señal en el resumen.\n"
            "3) V4.3.3 · LLAVE QUIRÚRGICA: responde 'aprobada': false EXCLUSIVAMENTE ante uno de estos tres datos duros "
            "objetivos: (a) una baja confirmada de último minuto en contra de la selección que el mercado todavía no "
            "refleja (ver regla 6); (b) una línea desfasada o rota: la línea o la cuota de Hard Rock no corresponde al "
            "mercado afilado (por ejemplo 'roi_pct' por encima de 'roi_sospechoso_pct' con fuente de consenso o pocas "
            "casas, o una línea claramente distinta a la del mercado), señal de error de la casa y no de ventaja real; "
            "(c) una cuota vieja: 'edad_cuota_seg' supera 'edad_max_seg'.\n"
            "4) Todo lo demás es CONTEXTO INFORMATIVO y nunca es motivo de NO: la Capa A ('capa_a': ritmo, descanso, "
            "gira, TV nacional, proyección), el 'roi_calibrado_pct' frente al 'piso_exigido_pct', la eficiencia "
            "percibida del mercado y los principios generales de la biblioteca. Puedes mencionarlos en el resumen.\n"
            "5) Un solo ROI: si mencionas la ventaja, usa exactamente 'roi_pct'. 'roi_calibrado_pct' es contexto interno: "
            "no lo cites como otro ROI en el resumen.\n"
            "6) 'noticias' trae bajas y reportes recientes con fuente (ESPN, Covers, RotoWire, Google News). Si una baja "
            "confirmada de un jugador importante va en contra de la selección (por ejemplo, el equipo elegido pierde a su "
            "mejor anotador, o en un Over sale un anotador clave) y la 'velocidad linea' de la Capa A no muestra que el "
            "precio afilado ya se movió a favor, responde 'aprobada': false y nombra la baja en 'motivo_no'. Una baja que "
            "favorece la selección o que el mercado ya recogió no es motivo para decir NO. Una duda, un rumor o un "
            "'probable' tampoco: solo bajas confirmadas. Si 'noticias' dice 'sin reportes', no lo uses como argumento.\n"
            "Responde estrictamente en JSON con las claves: 'aprobada' (boolean), 'resumen' (máximo 2 líneas "
            "técnicas y directas, citando la cuota decimal exacta), 'principio_clave' (ley o concepto de la "
            "biblioteca que respalda el veredicto) y 'motivo_no' (si 'aprobada' es false: el dato duro concreto "
            "—baja confirmada, línea desfasada o cuota vieja— en una frase; si es true: cadena vacía)."
        )
        chat_resp = oai_client.chat.completions.create(
            model="gpt-4o",
            temperature=0.1,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": prompt_sistema},
                {
                    "role": "user",
                    "content": f"SEÑAL:\n{json.dumps(alerta, ensure_ascii=False)}\n\nBIBLIOTECA:\n{contexto_libros}",
                },
            ],
        )
        parsed = json.loads(chat_resp.choices[0].message.content)
        result = {
            "aprobada": bool(parsed.get("aprobada", False)),
            "resumen": str(parsed.get("resumen", "Dictamen de biblioteca generado.")),
            "principio_clave": str(parsed.get("principio_clave", "Valor Esperado (+EV)")),
            "motivo_no": str(parsed.get("motivo_no", "") or ""),
            "n_frag": len(chunks),
            "libros": libros,
        }
        AUDIT_CACHE[cache_key] = result
        if len(AUDIT_CACHE) > AUDIT_CACHE_MAX:
            _recortar_dict(AUDIT_CACHE, AUDIT_CACHE_MAX)
        return result
    except Exception as e:
        print(f"Fallo auditoría RAG: {type(e).__name__}: {e}")
        return {
            "aprobada": False,
            "resumen": f"Bloqueada por seguridad ({type(e).__name__}): sin validación de la biblioteca.",
            "principio_clave": "Protección de Bankroll",
        }


NOTICIAS_CACHE = {}


def noticias_previas(sport: str, ev: dict) -> str:
    """V4.1 · Capa N: bajas y reportes con fuente de fuentes.py ($0), para que la biblioteca los cruce ANTES de
    decidir. Usa el mismo contrato que ya usa la Llave 2 (preparar_llave2 → variables con estado CON_FUENTE).
    Una lectura por partido cada NOTICIAS_TTL_SEG; fuentes.py además guarda su propio caché en el disco."""
    if not NOTICIAS_PREVIAS_ON or FUENTES is None or not ev.get("id"):
        return ""
    c = NOTICIAS_CACHE.get(ev["id"])
    if c and time.monotonic() - c[0] < NOTICIAS_TTL_SEG:
        return c[1]
    txt = ""
    try:
        evento = {"id": ev["id"], "sport_key": sport, "home_team": ev.get("home_team"),
                  "away_team": ev.get("away_team"), "commence_time": ev.get("commence_time")}
        ficha = FUENTES.preparar_llave2(evento, capa_a={}, prellenado={}) or {}
        variables = ficha.get("variables") or {}
        partes = []
        for k in NOTICIAS_VARIABLES:
            d = variables.get(k) or {}
            if d.get("estado") == "CON_FUENTE" and d.get("valor"):
                valor = re.sub(r"\s+", " ", str(d["valor"])).strip()      # V4.2: sin espacios de más (Covers)
                partes.append(f"{k.replace('_', ' ')}: {valor[:500]} ({d.get('fuente') or 'fuentes.py'})")
        txt = " | ".join(partes)[:NOTICIAS_MAX_CHARS]
    except Exception as e:
        print(f"[NOTICIAS] {type(e).__name__}: {e}")
    NOTICIAS_CACHE[ev["id"]] = (time.monotonic(), txt)
    if len(NOTICIAS_CACHE) > 300:
        _recortar_dict(NOTICIAS_CACHE, 300)
    return txt


try:
    from zoneinfo import ZoneInfo
    ET_TZ = ZoneInfo("America/New_York")
except Exception:
    ET_TZ = timezone(timedelta(hours=-5))

PORT = int(os.getenv("PORT", "10000"))
API_BASE = "https://api.the-odds-api.com/v4"

SPORTS = [
    s.strip()
    for s in os.getenv(
        "SPORTS",
        "basketball_nba,americanfootball_nfl,basketball_ncaab,icehockey_nhl,"
        "americanfootball_ncaaf,basketball_ncaaw,soccer_epl,soccer_spain_la_liga,"
        "soccer_italy_serie_a,soccer_uefa_champs_league",
    ).split(",")
    if s.strip()
]

# V3.8: solo mercados principales. Mitades, cuartos y jugadores no llegan por /odds (respondían error en cada ciclo);
# se abrirán partido a partido en una fase posterior.
DEFAULT_MARKETS = "h2h,spreads,totals"
MARKETS = os.getenv("MARKETS", DEFAULT_MARKETS)

PERIOD_MARKET_PREFIXES = ("h2h_h1", "spreads_h1", "totals_h1", "h2h_h2", "spreads_h2", "totals_h2", "h2h_q1", "spreads_q1", "totals_q1", "h2h_q2", "spreads_q2", "totals_q2")
BLOCKED_MARKET_PREFIXES = ("player_", "batter_", "pitcher_", "goalscorer_", "anytime_td")

CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "1800"))
PEAK_INTERVAL = int(os.getenv("PEAK_INTERVAL", "480"))
QUIET_INTERVAL = int(os.getenv("QUIET_INTERVAL", "5400"))
TURBO_MODE = os.getenv("TURBO_MODE", "true").lower() == "true"
TURBO_HORIZON_H = float(os.getenv("TURBO_HORIZON_H", "3.5"))
PEAK_START_ET = float(os.getenv("PEAK_START_ET", "16.0"))
PEAK_END_ET = float(os.getenv("PEAK_END_ET", "23.0"))   # V3.9.9: cubre los juegos de la costa oeste
WKND_PEAK_START = float(os.getenv("WKND_PEAK_START", "11.0"))
QUIET_START_ET = float(os.getenv("QUIET_START_ET", "0.5"))
QUIET_END_ET = float(os.getenv("QUIET_END_ET", "9.0"))

HOURS_AHEAD = int(os.getenv("HOURS_AHEAD", "24"))
MAX_AGE_SEC = int(os.getenv("MAX_AGE_SEC", "300"))
MAX_SKEW_SEC = int(os.getenv("MAX_SKEW_SEC", "300"))
PERIOD_MAX_AGE_SEC = int(os.getenv("PERIOD_MAX_AGE_SEC", "120"))
PERIOD_MAX_SKEW_SEC = int(os.getenv("PERIOD_MAX_SKEW_SEC", "120"))
SMART_SCHEDULING = os.getenv("SMART_SCHEDULING", "true").lower() == "true"

TARGET_BOOKS = [b.strip() for b in os.getenv("TARGET_BOOKS", "hardrockbet_fl,hardrockbet").split(",") if b.strip()]
SHARP_BOOKS = [b.strip() for b in os.getenv("SHARP_BOOKS", "pinnacle,circasports,lowvig,betonlineag").split(",") if b.strip()]
REF_BOOKS = [b.strip() for b in os.getenv("REF_BOOKS", "draftkings,fanduel,betmgm,williamhill_us").split(",") if b.strip()]

MIN_ROI = float(os.getenv("MIN_ROI", "0.025"))
HEAVY_ODDS_ROI_BUFFER = float(os.getenv("HEAVY_ODDS_ROI_BUFFER", "0.005"))
BASE_ROI = float(os.getenv("BASE_ROI", "0.035"))
HIGH_ROI = float(os.getenv("HIGH_ROI", "0.080"))
ELITE_ROI = float(os.getenv("ELITE_ROI", "0.18"))
NEAR_MISS_ROI = float(os.getenv("NEAR_MISS_ROI", "0.015"))
SUSPECT_ROI = float(os.getenv("SUSPECT_ROI", "0.45"))

DEVIG_METHOD = os.getenv("DEVIG_METHOD", "power").lower()
MIN_OVERROUND = float(os.getenv("MIN_OVERROUND", "1.0"))
MAX_OVERROUND = float(os.getenv("MAX_OVERROUND", "1.15"))
MIN_REF_BOOKS = int(os.getenv("MIN_REF_BOOKS", "3"))
# -140 americano equivale a 1.7143 decimal; -300 equivale a 1.3333
MIN_DEC_ODDS = float(os.getenv("MIN_DEC_ODDS", "1.714"))
MAX_REF_SPREAD = float(os.getenv("MAX_REF_SPREAD", "0.035"))
MAX_SHARP_GAP = float(os.getenv("MAX_SHARP_GAP", "0.04"))
MAX_DEC_ODDS = float(os.getenv("MAX_DEC_ODDS", "0"))
LONGSHOT_ODDS = float(os.getenv("LONGSHOT_ODDS", "6.0"))
LONGSHOT_KELLY = float(os.getenv("LONGSHOT_KELLY", "0.5"))
CONSENSUS_KELLY = float(os.getenv("CONSENSUS_KELLY", "0.5"))

ALT_LINE_ENABLED = os.getenv("ALT_LINE_ENABLED", "true").lower() == "true"
ALT_LINE_KELLY = float(os.getenv("ALT_LINE_KELLY", "0.70"))

ALT_LINE_PARAMS = {
    "basketball_nba":          {"spreads": (12.5, 3.5), "totals": (18.5, 4.5)},
    "basketball_ncaab":        {"spreads": (11.8, 3.5), "totals": (16.0, 4.5)},
    "basketball_ncaaw":        {"spreads": (12.2, 3.5), "totals": (16.0, 4.5)},
    "americanfootball_nfl":    {"spreads": (13.8, 1.5), "totals": (13.8, 2.0)},
    "americanfootball_ncaaf":  {"spreads": (15.8, 1.5), "totals": (16.5, 2.5)},
}
FOOTBALL_KEY_NUMBERS = (3.0, 7.0)

PUSH_PROB_SPREAD = float(os.getenv("PUSH_PROB_SPREAD", "0.045"))
PUSH_PROB_TOTAL = float(os.getenv("PUSH_PROB_TOTAL", "0.040"))

BANKROLL = float(os.getenv("BANKROLL", "0"))
KELLY_FRACTION = float(os.getenv("KELLY_FRACTION", "0.25"))
MAX_STAKE_PCT = float(os.getenv("MAX_STAKE_PCT", "0.02"))
MAX_EVENT_PCT = float(os.getenv("MAX_EVENT_PCT", "0.10"))   # V4.0 ÉLITE: 10% por partido (libera el Nivel 3 de la escalera)
MAX_TOTAL_PCT = float(os.getenv("MAX_TOTAL_PCT", "0.10"))

# --- PARÁMETROS CLV + KELLY DINÁMICO ---
CLV_ENABLED = os.getenv("CLV_ENABLED", "true").lower() == "true"
CLV_CLOSE_WINDOW_MIN = int(os.getenv("CLV_CLOSE_WINDOW_MIN", "15"))
CLV_MIN_SAMPLES = int(os.getenv("CLV_MIN_SAMPLES", "20"))
CLV_MAX_BOOST = float(os.getenv("CLV_MAX_BOOST", "1.15"))
CLV_MIN_PENALTY = float(os.getenv("CLV_MIN_PENALTY", "0.45"))

MIN_CREDITS = int(os.getenv("MIN_CREDITS", "50"))
DAILY_CREDIT_BUDGET = int(os.getenv("DAILY_CREDIT_BUDGET", "0"))
# 0 = no re-enviar una señal solo porque pasó el tiempo (solo si mejora la cuota o el ROI)
ALERT_TTL_SEC = int(os.getenv("ALERT_TTL_SEC", "0"))
# --- V3.5.2: UNA JUGADA POR PARTIDO Y MERCADO (idea de Sandy) ---
ONE_PICK_PER_MARKET = os.getenv("ONE_PICK_PER_MARKET", "true").lower() == "true"
# Una segunda señal en el mismo partido y mercado solo pasa si su ROI llega a este nivel (8% = ALTO)
SAME_MARKET_OVERRIDE_ROI = float(os.getenv("SAME_MARKET_OVERRIDE_ROI", "0.08"))
REALERT_ROI_DELTA = float(os.getenv("REALERT_ROI_DELTA", "0.02"))
WATCHDOG_SEC = int(os.getenv("WATCHDOG_SEC", "900"))
LOG_FILE = os.getenv("LOG_FILE", os.path.join(DATA_DIR, "senales_v34.csv"))
MAX_LOG_BYTES = int(os.getenv("MAX_LOG_BYTES", "50000000"))

CSV_COLUMNS = [
    "hora_utc", "event_id", "deporte", "juego", "inicio", "mercado",
    "seleccion", "linea", "alt_delta", "casa", "cuota_dec", "p_imp",
    "p_ref", "q_push", "p_req_min", "roi", "nivel", "fuente", "n_casas",
    "edad_seg", "stake_pct", "alertada", "resultado", "clv_cuota",
]

STATE = {
    "status": "running",
    "version": "V4.4-ELITE",
    "data_dir": DATA_DIR,
    "schedule_mode": "INIT",
    "last_scan_utc": None,
    "credits_left": None,
    "credits_last": None,
    "daily_credits_spent": 0,
    "alerts_sent": 0,
    "rag_blocked": 0,
    "alt_line_alerts": 0,
    "clv_captured": 0,
    "clv_avg_pct": 0.0,
    "near_misses": 0,
    "stale_rejected": 0,
    "skew_rejected": 0,
    "dispersion_rejected": 0,
    "incomplete_rejected": 0,
    "longshot_blocked": 0,
    "same_market_blocked": 0,
    "sports_skipped_free": 0,
    "max_roi_seen": 0.0,
    "last_error": None,
}

SENT_CACHE = {}
SIG_RHID = {}
EVENT_ALERTS = {}
SPORT_NEXT = {}
EVENT_CACHE = {}
ACTIVE_CACHE = {"ts": 0.0, "keys": set()}
CREDIT_DAY = {"day": None, "spent": 0}
API_BLOCK_UNTIL = 0.0

STOP = threading.Event()
CSV_LOCK = threading.Lock()
DB_LOCK = threading.Lock()
HEARTBEAT_MONO = time.monotonic()
SCANNER_THREAD = None
SQRT2 = math.sqrt(2.0)

TIER_ICONS = {"micro": "🌱", "base": "🌾", "alto": "⚡", "elite": "🔥"}


def is_period_market(mkey: str) -> bool:
    return any(mkey.startswith(p) for p in PERIOD_MARKET_PREFIXES)


def market_family(mkey: str) -> str:
    if mkey == "h2h" or mkey.startswith("h2h_"):
        return "h2h"
    if mkey == "totals" or mkey.startswith("totals_"):
        return "totals"
    if mkey == "spreads" or mkey.startswith("spreads_"):
        return "spreads"
    return ""


def required_roi_for_odds(dec_odds: float) -> float:
    # Cuotas más cargadas que -120 (dec < 1.8333) piden margen extra sobre MIN_ROI
    if dec_odds < 1.8333:
        return MIN_ROI + HEAVY_ODDS_ROI_BUFFER
    return MIN_ROI


def esc(val) -> str:
    return html.escape(str(val), quote=False)


def classify_tier(roi: float) -> tuple[str, str]:
    if roi >= ELITE_ROI:
        return "🔥 NIVEL ÉLITE (+18%+)", "elite"
    if roi >= HIGH_ROI:
        return "⚡ NIVEL ALTO (+8.0% a +17.9%)", "alto"
    if roi >= BASE_ROI:
        return "🌾 NIVEL BASE (+3.5% a +7.9%)", "base"
    return "🌱 NIVEL MICRO (+2.5% a +3.4% — Compuesto)", "micro"


def format_cycle_summary(cycle_hits: list, mode_label: str) -> str:
    best = max(cycle_hits, key=lambda x: x["roi"])
    n_micro = sum(1 for x in cycle_hits if x["tier_code"] == "micro")
    n_base = sum(1 for x in cycle_hits if x["tier_code"] == "base")
    n_alto = sum(1 for x in cycle_hits if x["tier_code"] == "alto")
    n_elite = sum(1 for x in cycle_hits if x["tier_code"] == "elite")
    n_alt = sum(1 for x in cycle_hits if x.get("is_alt"))

    dist_parts = []
    if n_micro > 0:
        dist_parts.append(f"🌱 Micro (2.5%–3.4%): <b>{n_micro}</b>")
    if n_base > 0:
        dist_parts.append(f"🌾 Base (3.5%–7.9%): <b>{n_base}</b>")
    if n_alto > 0:
        dist_parts.append(f"⚡ Alto (8.0%–17.9%): <b>{n_alto}</b>")
    if n_elite > 0:
        dist_parts.append(f"🔥 Élite (18%+): <b>{n_elite}</b>")
    if n_alt > 0:
        dist_parts.append(f"📐 Alt-Line: <b>{n_alt}</b>")

    total = len(cycle_hits)
    cuota_word = "cuota aprobada" if total == 1 else "cuotas aprobadas"
    best_icon = TIER_ICONS.get(best["tier_code"], "🌱")
    dist_line = " | ".join(dist_parts)

    return (
        f"📊 <b>RESUMEN DE ESCANEO [{mode_label}] ({total} {cuota_word} por la biblioteca)</b>\n"
        f"• 💵 Cosecha: <b>{sum(1 for x in cycle_hits if x.get('cosecha'))}</b> | ❄️ Invernal: "
        f"<b>{sum(1 for x in cycle_hits if not x.get('cosecha') and not x.get('actualizacion'))}</b>"
        + (f" | 🔁 Actualizaciones: <b>{sum(1 for x in cycle_hits if x.get('actualizacion'))}</b>"
           if any(x.get('actualizacion') for x in cycle_hits) else "") + "\n"
        f"• Distribución: {dist_line}\n"
        f"• {best_icon} Máximo del ciclo: <b>{best['roi']:+.1%}</b> (Prob. estimada: <b>{best['p_ref']:.1%}</b>) en <b>{esc(best['juego'])}</b> ({esc(best['sport'])}) → {esc(best['pick'])} @ {best['cuota_am']}"
    )


def parse_iso(ts: str):
    if not isinstance(ts, str) or not ts:
        return None
    try:
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            return None
        return dt.astimezone(timezone.utc)
    except (ValueError, TypeError):
        return None


def is_fresh(ts_str: str, now_utc: datetime, max_age_override: int | None = None) -> tuple[bool, int, datetime | None]:
    dt = parse_iso(ts_str)
    if dt is None:
        return False, 999999, None
    age = int((now_utc - dt).total_seconds())
    limit_age = max_age_override if max_age_override is not None else MAX_AGE_SEC
    return (-30 <= age <= limit_age), max(0, age), dt


TURBO_24_7 = os.getenv("TURBO_24_7", "true").lower() == "true"     # V4.3.5: TURBO continuo las 24 horas


def get_schedule_profile(now_utc: datetime) -> tuple[str, int]:
    if not TURBO_MODE:
        return "NORMAL", CHECK_INTERVAL
    if TURBO_24_7:
        return "TURBO", PEAK_INTERVAL                 # V4.3.5: sin modo AHORRO ni horario: TURBO 24/7
    local_dt = now_utc.astimezone(ET_TZ)
    hour_f = local_dt.hour + (local_dt.minute / 60.0)
    is_weekend = local_dt.weekday() >= 5
    peak_start = WKND_PEAK_START if is_weekend else PEAK_START_ET

    if peak_start <= hour_f < PEAK_END_ET:
        return "TURBO", PEAK_INTERVAL
    if QUIET_START_ET <= hour_f < QUIET_END_ET:
        return "AHORRO", QUIET_INTERVAL
    return "NORMAL", CHECK_INTERVAL


def norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / SQRT2))


def norm_ppf(p: float) -> float:
    lo, hi = -8.0, 8.0
    for _ in range(64):
        mid = 0.5 * (lo + hi)
        if norm_cdf(mid) < p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def crosses_football_key_number(pt_ref: float, pt_target: float) -> bool:
    lo, hi = sorted((abs(pt_ref), abs(pt_target)))
    return any(lo <= key <= hi for key in FOOTBALL_KEY_NUMBERS)


def interpolate_alt_prob(
    sport: str,
    mkey: str,
    outcome_name: str,
    p_ref: float,
    pt_ref: float,
    pt_target: float,
) -> float | None:
    if not ALT_LINE_ENABLED or mkey not in ("spreads", "totals"):
        return None
    sport_cfg = ALT_LINE_PARAMS.get(sport)
    if not sport_cfg or mkey not in sport_cfg:
        return None
    sigma, max_diff = sport_cfg[mkey]
    diff = abs(pt_target - pt_ref)
    if diff <= 1e-9 or diff > max_diff + 1e-9:
        return None
    if not (0.02 <= p_ref <= 0.98):
        return None
    if mkey == "spreads" and sport.startswith("americanfootball_") and crosses_football_key_number(pt_ref, pt_target):
        return None

    z_ref = norm_ppf(p_ref)
    if mkey == "spreads":
        dz = (pt_target - pt_ref) / sigma
    elif outcome_name == "Over":
        dz = (pt_ref - pt_target) / sigma
    elif outcome_name == "Under":
        dz = (pt_target - pt_ref) / sigma
    else:
        return None

    p_alt = norm_cdf(z_ref + dz)
    if not (0.01 <= p_alt <= 0.99):
        return None
    return p_alt


def outcome_key(o: dict) -> tuple[str, float | None]:
    point = o.get("point")
    if point is not None:
        if isinstance(point, bool) or not isinstance(point, (int, float)) or not math.isfinite(point):
            raise ValueError("Punto inválido")
        point = round(float(point), 4)
    return o["name"], point


def valid_market(m: dict) -> bool:
    try:
        kind = m.get("key", "")
        if not kind or any(kind.startswith(bp) for bp in BLOCKED_MARKET_PREFIXES):
            return False
        fam = market_family(kind)
        if not fam:
            return False

        outs = m["outcomes"]
        if len(outs) < 2:
            return False
        keys = [outcome_key(o) for o in outs]
        if len(set(keys)) != len(keys):
            return False
        prices = [o["price"] for o in outs]
        if any(
            isinstance(p, bool)
            or not isinstance(p, (int, float))
            or not math.isfinite(p)
            or p <= 1.0
            for p in prices
        ):
            return False

        if fam == "h2h":
            return len(outs) in (2, 3) and all(pt is None for _, pt in keys)
        if len(outs) != 2:
            return False
        if fam == "totals":
            return (
                {name for name, _ in keys} == {"Over", "Under"}
                and all(pt is not None for _, pt in keys)
                and math.isclose(keys[0][1], keys[1][1], abs_tol=1e-9)
            )
        if fam == "spreads":
            return (
                keys[0][0] != keys[1][0]
                and all(pt is not None for _, pt in keys)
                and math.isclose(keys[0][1] + keys[1][1], 0.0, abs_tol=1e-9)
            )
        return False
    except (KeyError, TypeError, ValueError):
        return False


def fair_probs(market: dict) -> dict:
    if not valid_market(market):
        return {}
    outs = market["outcomes"]
    q = [1.0 / o["price"] for o in outs]
    overround = math.fsum(q)
    if not (MIN_OVERROUND <= overround <= MAX_OVERROUND):
        return {}

    if DEVIG_METHOD == "multiplicative":
        probs = [v / overround for v in q]
    else:
        lo, hi = 1.0, 2.0
        while math.fsum(v ** hi for v in q) > 1.0:
            hi *= 2.0
            if hi > 1024.0:
                return {}
        for _ in range(70):
            mid = (lo + hi) * 0.5
            if math.fsum(v ** mid for v in q) > 1.0:
                lo = mid
            else:
                hi = mid
        k = (lo + hi) * 0.5
        raw = [v ** k for v in q]
        total = math.fsum(raw)
        probs = [v / total for v in raw]

    return {outcome_key(o): p for o, p in zip(outs, probs)}


def fair_probs_doble(market: dict) -> dict:
    """V4.5: de-vig por potencia y proporcional; para cada lado queda la probabilidad MÁS BAJA (la conservadora)."""
    global DEVIG_METHOD
    if not DEVIG_DOBLE_ON:
        return fair_probs(market)
    original = DEVIG_METHOD
    try:
        DEVIG_METHOD = "power"
        a = fair_probs(market)
        DEVIG_METHOD = "multiplicative"
        b = fair_probs(market)
    finally:
        DEVIG_METHOD = original
    if not a or not b:
        return a or b
    return {k: min(a[k], b.get(k, a[k])) for k in a}


def estimate_push_prob(mkey: str, point) -> float | None:
    fam = market_family(mkey)
    if fam not in ("spreads", "totals"):
        return 0.0
    if point is None or isinstance(point, bool) or not isinstance(point, (int, float)):
        return None
    if not math.isclose(point * 2.0, round(point * 2.0), abs_tol=1e-9):
        return None
    if math.isclose(abs(point) % 1.0, 0.5, abs_tol=1e-9):
        return 0.0
    scale = 0.65 if is_period_market(mkey) else 1.0
    base_push = PUSH_PROB_SPREAD if fam == "spreads" else PUSH_PROB_TOTAL
    return base_push * scale


def calc_metrics_and_kelly(
    p_cond: float,
    decimal_odds: float,
    q_push: float = 0.0,
    factor: float = 1.0,
    roi_floor: float | None = None,
) -> tuple[float, float, float]:
    floor_val = MIN_ROI if roi_floor is None else roi_floor
    roi = (1.0 - q_push) * ((p_cond * decimal_odds) - 1.0)
    p_req = (1.0 + (floor_val / (1.0 - q_push))) / decimal_odds
    b = decimal_odds - 1.0
    if b <= 0 or not (0.0 < p_cond < 1.0) or roi <= 0:
        return roi, p_req, 0.0
    f_full = ((p_cond * decimal_odds) - 1.0) / b
    stake = max(0.0, min(f_full * KELLY_FRACTION * factor, MAX_STAKE_PCT))
    return roi, p_req, stake


def init_db():
    with DB_LOCK:
        parent = os.path.dirname(os.path.abspath(DB_FILE))
        if parent:
            os.makedirs(parent, exist_ok=True)
        conn = sqlite3.connect(DB_FILE, timeout=30)
        try:
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute("PRAGMA synchronous=NORMAL;")
            conn.execute("""
                CREATE TABLE IF NOT EXISTS signals (
                    sig_id TEXT PRIMARY KEY,
                    created_utc TEXT NOT NULL,
                    event_id TEXT NOT NULL,
                    deporte TEXT NOT NULL,
                    juego TEXT NOT NULL,
                    commence_utc TEXT NOT NULL,
                    mercado TEXT NOT NULL,
                    market_fam TEXT NOT NULL,
                    seleccion TEXT NOT NULL,
                    linea REAL,
                    casa TEXT NOT NULL,
                    cuota_entrada REAL NOT NULL,
                    p_imp_entrada REAL NOT NULL,
                    p_novig_entrada REAL,
                    p_ref_entrada REAL NOT NULL,
                    roi_entrada REAL NOT NULL,
                    nivel TEXT NOT NULL,
                    fuente TEXT NOT NULL,
                    n_casas INTEGER NOT NULL,
                    stake_pct REAL NOT NULL,
                    kelly_clv_mult REAL NOT NULL,
                    profile_key TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'OPEN',
                    cuota_cierre REAL,
                    p_cierre_novig REAL,
                    clv_novig_pct REAL,
                    clv_price_pct REAL,
                    closed_utc TEXT
                )
            """)
            conn.execute("CREATE INDEX IF NOT EXISTS idx_signals_status_commence ON signals(status, commence_utc);")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_signals_profile ON signals(profile_key, status);")
            conn.commit()
            cur = conn.execute("SELECT COUNT(*), AVG(clv_novig_pct) FROM signals WHERE status = 'CLOSED' AND clv_novig_pct IS NOT NULL")
            tot_c, avg_c = cur.fetchone()
            STATE["clv_captured"] = int(tot_c or 0)
            STATE["clv_avg_pct"] = round(float(avg_c or 0.0) * 100.0, 2)
        finally:
            conn.close()


def make_profile_key(sport: str, fam: str, tier_code: str, source: str) -> str:
    if "Pinnacle" in source:
        src_tag = "PINNACLE"
    elif "Multi-Sharp" in source:
        src_tag = "MULTISHARP"
    else:
        src_tag = "CONSENSO"
    return f"{sport}|{fam}|{tier_code}|{src_tag}"


def get_dynamic_kelly_multiplier(profile_key: str) -> tuple[float, int, float]:
    if not CLV_ENABLED:
        return 1.0, 0, 0.0
    try:
        with DB_LOCK:
            conn = sqlite3.connect(DB_FILE, timeout=15)
            try:
                cur = conn.execute(
                    """
                    SELECT COUNT(*), AVG(clv_novig_pct)
                    FROM signals
                    WHERE profile_key = ? AND status = 'CLOSED' AND clv_novig_pct IS NOT NULL
                    """,
                    (profile_key,),
                )
                row = cur.fetchone()
            finally:
                conn.close()
        n_samples = int(row[0] or 0)
        avg_clv = float(row[1] or 0.0)
        if n_samples < CLV_MIN_SAMPLES:
            return 1.0, n_samples, avg_clv

        if avg_clv >= 0.005:
            ratio = min(1.0, avg_clv / 0.03)
            mult = 1.0 + ratio * (CLV_MAX_BOOST - 1.0)
        elif avg_clv <= -0.005:
            ratio = min(1.0, abs(avg_clv) / 0.02)
            mult = 1.0 - ratio * (1.0 - CLV_MIN_PENALTY)
        else:
            mult = 0.85
        return round(mult, 3), n_samples, avg_clv
    except Exception as e:
        print(f"[CLV] Error obteniendo multiplicador: {type(e).__name__}: {e}")
        return 1.0, 0, 0.0


def register_open_signal(record: dict):
    try:
        with DB_LOCK:
            conn = sqlite3.connect(DB_FILE, timeout=15)
            try:
                conn.execute(
                    """
                    INSERT OR IGNORE INTO signals (
                        sig_id, created_utc, event_id, deporte, juego, commence_utc,
                        mercado, market_fam, seleccion, linea, casa, cuota_entrada,
                        p_imp_entrada, p_novig_entrada, p_ref_entrada, roi_entrada,
                        nivel, fuente, n_casas, stake_pct, kelly_clv_mult, profile_key, status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'OPEN')
                    """,
                    (
                        record["sig_id"], record["created_utc"], record["event_id"],
                        record["deporte"], record["juego"], record["commence_utc"],
                        record["mercado"], record["market_fam"], record["seleccion"],
                        record["linea"], record["casa"], record["cuota_entrada"],
                        record["p_imp_entrada"], record["p_novig_entrada"], record["p_ref_entrada"],
                        record["roi_entrada"], record["nivel"], record["fuente"],
                        record["n_casas"], record["stake_pct"], record["kelly_clv_mult"],
                        record["profile_key"],
                    ),
                )
                conn.commit()
            finally:
                conn.close()
    except Exception as e:
        print(f"[DB] Error registrando señal abierta: {type(e).__name__}: {e}")


def sync_closing_to_csv(event_id: str, mercado: str, seleccion: str, linea, cuota_cierre: float, clv_cuota: float):
    with CSV_LOCK:
        if not os.path.exists(LOG_FILE) or os.path.getsize(LOG_FILE) == 0:
            return
        try:
            with open(LOG_FILE, "r", newline="", encoding="utf-8") as fh:
                reader = csv.DictReader(fh)
                fieldnames = reader.fieldnames or CSV_COLUMNS
                rows = list(reader)

            linea_target = None if linea is None else round(float(linea), 4)
            updated = False
            for r in reversed(rows):
                if r.get("event_id") != event_id or r.get("mercado") != mercado or r.get("seleccion") != seleccion:
                    continue
                raw_pt = r.get("linea", "")
                try:
                    r_pt = None if raw_pt in ("", "None", None) else round(float(raw_pt), 4)
                except ValueError:
                    r_pt = None
                if r_pt == linea_target and not r.get("clv_cuota"):
                    r["clv_cuota"] = f"{clv_cuota:+.4f}"
                    updated = True
                    break

            if updated:
                tmp_path = f"{LOG_FILE}.tmp"
                with open(tmp_path, "w", newline="", encoding="utf-8") as out_fh:
                    writer = csv.DictWriter(out_fh, fieldnames=fieldnames, extrasaction="ignore")
                    writer.writeheader()
                    writer.writerows(rows)
                os.replace(tmp_path, LOG_FILE)
        except Exception as e:
            print(f"[CSV] Error sincronizando cierre CLV: {type(e).__name__}: {e}")


def update_closing_clv_for_event(ev: dict, now_utc: datetime):
    if not CLV_ENABLED or CITAS_ON:   # V3.8.2: el cierre lo miden las citas
        return
    commence = parse_iso(ev.get("commence_time", ""))
    if commence is None:
        return
    mins_to_start = (commence - now_utc).total_seconds() / 60.0
    if not (-5.0 <= mins_to_start <= CLV_CLOSE_WINDOW_MIN):
        return

    event_id = ev.get("id")
    if not event_id:
        return

    try:
        with DB_LOCK:
            conn = sqlite3.connect(DB_FILE, timeout=15)
            conn.row_factory = sqlite3.Row
            try:
                open_rows = conn.execute(
                    "SELECT * FROM signals WHERE event_id = ? AND status = 'OPEN'",
                    (event_id,),
                ).fetchall()
            finally:
                conn.close()
    except Exception as e:
        print(f"[CLV] Error leyendo señales abiertas: {type(e).__name__}: {e}")
        return

    if not open_rows:
        return

    books = {b["key"]: b for b in ev.get("bookmakers", [])}
    target_key = next((k for k in TARGET_BOOKS if k in books), None)
    sharp_keys = [k for k in SHARP_BOOKS if k in books]

    for row in open_rows:
        mkey = row["mercado"]
        sel_name = row["seleccion"]
        sel_pt = row["linea"]
        wanted_key = (sel_name, round(float(sel_pt), 4) if sel_pt is not None else None)

        closing_price = None
        closing_novig_prob = None

        candidate_books = ([target_key] if target_key else []) + sharp_keys
        for bk in candidate_books:
            b_obj = books.get(bk)
            if not b_obj:
                continue
            for m in b_obj.get("markets", []):
                if m.get("key") != mkey or not valid_market(m):
                    continue
                probs_novig = fair_probs(m)
                for o in m.get("outcomes", []):
                    try:
                        if outcome_key(o) == wanted_key:
                            closing_price = float(o["price"])
                            closing_novig_prob = probs_novig.get(wanted_key)
                            break
                    except Exception:
                        continue
                if closing_price is not None:
                    break
            if closing_price is not None:
                break

        if closing_price is None or closing_price <= 1.0:
            continue

        entry_price = float(row["cuota_entrada"])
        p_entry_novig = float(row["p_novig_entrada"]) if row["p_novig_entrada"] is not None else (1.0 / entry_price)
        p_close_novig = float(closing_novig_prob) if closing_novig_prob is not None else (1.0 / closing_price)
        clv_novig = p_close_novig - p_entry_novig
        clv_price = (entry_price / closing_price) - 1.0

        try:
            with DB_LOCK:
                conn = sqlite3.connect(DB_FILE, timeout=15)
                try:
                    conn.execute(
                        """
                        UPDATE signals
                        SET status = 'CLOSED',
                            cuota_cierre = ?,
                            p_cierre_novig = ?,
                            clv_novig_pct = ?,
                            clv_price_pct = ?,
                            closed_utc = ?
                        WHERE sig_id = ?
                        """,
                        (
                            round(closing_price, 4),
                            round(p_close_novig, 4),
                            round(clv_novig, 4),
                            round(clv_price, 4),
                            now_utc.isoformat(timespec="seconds"),
                            row["sig_id"],
                        ),
                    )
                    cur = conn.execute(
                        "SELECT COUNT(*), AVG(clv_novig_pct) FROM signals WHERE status = 'CLOSED' AND clv_novig_pct IS NOT NULL"
                    )
                    tot_closed, avg_all = cur.fetchone()
                    conn.commit()
                finally:
                    conn.close()

            sync_closing_to_csv(event_id, mkey, sel_name, sel_pt, closing_price, clv_price)
            STATE["clv_captured"] = int(tot_closed or 0)
            STATE["clv_avg_pct"] = round(float(avg_all or 0.0) * 100.0, 2)
        except Exception as e:
            print(f"[CLV] Error actualizando cierre: {type(e).__name__}: {e}")


def get_clv_stats_summary() -> dict:
    try:
        with DB_LOCK:
            conn = sqlite3.connect(DB_FILE, timeout=15)
            conn.row_factory = sqlite3.Row
            try:
                open_cnt = conn.execute("SELECT COUNT(*) AS c FROM signals WHERE status = 'OPEN'").fetchone()["c"]
                rows = conn.execute("""
                    SELECT profile_key,
                           COUNT(*) AS n_closed,
                           AVG(clv_novig_pct) AS avg_clv_novig,
                           AVG(clv_price_pct) AS avg_clv_price
                    FROM signals
                    WHERE status = 'CLOSED' AND clv_novig_pct IS NOT NULL
                    GROUP BY profile_key
                    ORDER BY n_closed DESC, avg_clv_novig DESC
                """).fetchall()
            finally:
                conn.close()

        profiles = []
        for r in rows:
            pkey = r["profile_key"]
            mult, _, _ = get_dynamic_kelly_multiplier(pkey)
            profiles.append({
                "profile_key": pkey,
                "closed_samples": int(r["n_closed"] or 0),
                "avg_clv_novig_pct": round(float(r["avg_clv_novig"] or 0.0) * 100.0, 2),
                "avg_clv_price_pct": round(float(r["avg_clv_price"] or 0.0) * 100.0, 2),
                "kelly_mult": mult,
            })

        return {
            "version": STATE["version"],
            "data_dir": DATA_DIR,
            "clv_enabled": CLV_ENABLED,
            "clv_min_samples": CLV_MIN_SAMPLES,
            "open_signals": int(open_cnt or 0),
            "total_closed": STATE["clv_captured"],
            "overall_clv_novig_pct": STATE["clv_avg_pct"],
            "profiles": profiles,
        }
    except Exception as e:
        return {"error": f"{type(e).__name__}: {e}"}


def send_telegram(message: str) -> bool:
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("Faltan credenciales de Telegram (TELEGRAM_BOT_TOKEN o TELEGRAM_CHAT_ID).")
        return False
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": "true",
    }).encode("utf-8")
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, data=data, method="POST")
            with urllib.request.urlopen(req, timeout=15) as r:
                resp = json.loads(r.read().decode("utf-8"))
            if resp.get("ok") is True:
                time.sleep(0.35)
                return True
            print(f"Telegram respondió ok=False: {resp}")
            return False
        except urllib.error.HTTPError as e:
            err_body = ""
            try:
                err_body = e.read().decode("utf-8", errors="replace")
            except Exception:
                pass
            if e.code == 429:
                retry_after = 5
                try:
                    body = json.loads(err_body)
                    retry_after = int(body.get("parameters", {}).get("retry_after", 5))
                except Exception:
                    pass
                time.sleep(min(30, retry_after) + 0.5)
                continue
            print(f"Error Telegram HTTP {e.code}: {err_body}")
            return False
        except Exception as e:
            if attempt == 2:
                print(f"Error Telegram ({type(e).__name__}): {e}")
                return False
            time.sleep(1.5 * (attempt + 1))
    return False


def _roll_credit_day():
    today = datetime.now(timezone.utc).date().isoformat()
    if CREDIT_DAY["day"] != today:
        CREDIT_DAY["day"] = today
        CREDIT_DAY["spent"] = 0
        STATE["daily_credits_spent"] = 0


def api_get(path: str, params: dict | None = None, expected_cost: int = 0):
    global API_BLOCK_UNTIL
    _roll_credit_day()

    if not ODDS_API_KEY:
        raise RuntimeError("ODDS_API_KEY vacía")

    if time.monotonic() < API_BLOCK_UNTIL:
        rem = int(API_BLOCK_UNTIL - time.monotonic())
        raise RuntimeError(f"API en pausa temporal ({rem}s)")

    if expected_cost > 0:
        left = STATE.get("credits_left")
        if left is not None and (left - expected_cost) < MIN_CREDITS:
            raise RuntimeError(f"Reserva mínima de créditos alcanzada ({left} < {MIN_CREDITS})")
        if DAILY_CREDIT_BUDGET > 0 and (CREDIT_DAY["spent"] + expected_cost) > DAILY_CREDIT_BUDGET:
            raise RuntimeError("Presupuesto diario de créditos alcanzado")

    query = dict(params or {}, apiKey=ODDS_API_KEY)
    url = f"{API_BASE}{path}?" + urllib.parse.urlencode(query)

    for attempt in range(3):
        req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding", "").lower() == "gzip":
                    raw = gzip.decompress(raw)
                data = json.loads(raw.decode("utf-8"))
                left = r.headers.get("x-requests-remaining")
                last = r.headers.get("x-requests-last")
                if left is not None:
                    STATE["credits_left"] = int(float(left))
                if last is not None:
                    cost = int(float(last))
                    STATE["credits_last"] = cost
                    CREDIT_DAY["spent"] += cost
                    STATE["daily_credits_spent"] = CREDIT_DAY["spent"]
                return data
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                API_BLOCK_UNTIL = time.monotonic() + 300
                raise
            if e.code == 429:
                try:
                    delay = float(e.headers.get("Retry-After", "60"))
                except (TypeError, ValueError):
                    delay = 60.0
                API_BLOCK_UNTIL = time.monotonic() + min(300.0, max(10.0, delay))
                raise
            if e.code < 500 or attempt == 2:
                raise
        except (urllib.error.URLError, TimeoutError, OSError):
            if attempt == 2:
                raise
        time.sleep((2 ** attempt) + random.random())


def get_active_sports() -> set:
    now_mono = time.monotonic()
    if ACTIVE_CACHE["keys"] and (now_mono - ACTIVE_CACHE["ts"]) < 21600:
        return ACTIVE_CACHE["keys"]
    try:
        catalog = api_get("/sports", {}, expected_cost=0)
        keys = {s["key"] for s in catalog if s.get("active")}
        if keys:
            ACTIVE_CACHE["keys"] = keys
            ACTIVE_CACHE["ts"] = now_mono
            return keys
    except Exception as e:
        print(f"Aviso catálogo /sports: {type(e).__name__}: {e}")
    return set(SPORTS)


def get_upcoming_starts(sport: str, now_utc: datetime, is_turbo: bool = False) -> list[datetime]:
    now_mono = time.monotonic()
    ttl = 210.0 if is_turbo else 900.0
    cached = EVENT_CACHE.get(sport)
    if cached and (now_mono - cached[0]) < ttl:
        agenda = cached[1]
    else:
        agenda = api_get(
            f"/sports/{sport}/events",
            {
                "commenceTimeFrom": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "commenceTimeTo": (now_utc + timedelta(hours=HOURS_AHEAD)).strftime("%Y-%m-%dT%H:%M:%SZ"),
            },
            expected_cost=0,
        )
        EVENT_CACHE[sport] = (now_mono, agenda)

    end_utc = now_utc + timedelta(hours=HOURS_AHEAD)
    starts = []
    for ev in agenda:
        dt = parse_iso(ev.get("commence_time", ""))
        if dt and now_utc < dt <= end_utc:
            starts.append(dt)
    return starts


def fetch_odds(sport: str, now_utc: datetime) -> list[dict]:
    books = list(dict.fromkeys(TARGET_BOOKS + SHARP_BOOKS + REF_BOOKS))[:10]
    markets_list = [
        m.strip()
        for m in dict.fromkeys(m.strip() for m in MARKETS.split(",") if m.strip())
        if not any(m.strip().startswith(bp) for bp in BLOCKED_MARKET_PREFIXES)
    ]
    base_params = {
        "bookmakers": ",".join(books),
        "oddsFormat": "decimal",
        "commenceTimeFrom": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commenceTimeTo": (now_utc + timedelta(hours=HOURS_AHEAD)).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    expected_cost = len(markets_list) * math.ceil(len(books) / 10)

    try:
        return api_get(
            f"/sports/{sport}/odds",
            dict(base_params, markets=",".join(markets_list)),
            expected_cost=expected_cost,
        )
    except urllib.error.HTTPError as e:
        if e.code != 422 or len(markets_list) <= 1:
            raise

        # Respaldo automático ante HTTP 422: rescata mercados válidos individualmente
        merged_by_id: dict[str, dict] = {}
        any_success = False

        for mk in markets_list:
            try:
                part_events = api_get(
                    f"/sports/{sport}/odds",
                    dict(base_params, markets=mk),
                    expected_cost=math.ceil(len(books) / 10),
                )
                any_success = True
                for ev in part_events or []:
                    eid = ev.get("id")
                    if not eid:
                        continue
                    if eid not in merged_by_id:
                        merged_by_id[eid] = dict(ev, bookmakers=[])
                    existing_bks = {b["key"]: b for b in merged_by_id[eid]["bookmakers"]}
                    for b in ev.get("bookmakers", []):
                        bkey = b.get("key")
                        if not bkey:
                            continue
                        if bkey not in existing_bks:
                            new_b = dict(b, markets=list(b.get("markets", [])))
                            merged_by_id[eid]["bookmakers"].append(new_b)
                            existing_bks[bkey] = new_b
                        else:
                            existing_mkts = {m.get("key") for m in existing_bks[bkey].get("markets", [])}
                            for m in b.get("markets", []):
                                if m.get("key") not in existing_mkts:
                                    existing_bks[bkey]["markets"].append(m)
                                    existing_mkts.add(m.get("key"))
            except urllib.error.HTTPError as sub_e:
                if sub_e.code == 422:
                    continue
                if any_success:
                    break
                raise

        if any_success:
            return list(merged_by_id.values())
        raise


def log_row(row: dict):
    aligned_row = {col: row.get(col, "") for col in CSV_COLUMNS}
    with CSV_LOCK:
        parent = os.path.dirname(os.path.abspath(LOG_FILE))
        if parent:
            os.makedirs(parent, exist_ok=True)
        if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > MAX_LOG_BYTES:
            os.replace(LOG_FILE, f"{LOG_FILE}.{int(time.time())}.bak")

        write_header = not os.path.exists(LOG_FILE) or os.path.getsize(LOG_FILE) == 0
        with open(LOG_FILE, "a", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=CSV_COLUMNS)
            if write_header:
                w.writeheader()
            w.writerow(aligned_row)


def prune_memory(now_utc: datetime):
    for sig in [k for k, v in SENT_CACHE.items() if v["commence"] and v["commence"] <= now_utc]:
        SENT_CACHE.pop(sig, None)
    for eid in [k for k, v in EVENT_ALERTS.items() if v["commence"] and v["commence"] <= now_utc]:
        EVENT_ALERTS.pop(eid, None)


def cuota_americana(dec: float) -> int:
    """Cuota decimal → americana entera (1.909 y 1.91 son las dos -110)."""
    if dec >= 2.0:
        return int(round((dec - 1.0) * 100))
    return int(round(-100.0 / (dec - 1.0)))


def mejora_real_de_cuota(dec_prev: float, dec_nueva: float) -> bool:
    """V3.9.5: mejora solo si la cuota americana sube de verdad (-110 → -105, +140 → +150).
    Las diferencias de redondeo (1.909 contra 1.91) no cuentan; -100 y +100 son el mismo precio."""
    a0, a1 = cuota_americana(dec_prev), cuota_americana(dec_nueva)
    if {a0, a1} == {-100, 100}:
        return False
    return a1 > a0


def should_alert(sig: str, odds: float, roi: float) -> bool:
    prev = SENT_CACHE.get(sig)
    if prev is None:
        return True
    if mejora_real_de_cuota(prev["odds"], odds):
        return True
    if roi >= prev["roi"] + REALERT_ROI_DELTA - 1e-9:
        return True
    if ALERT_TTL_SEC > 0 and (time.time() - prev["sent_ts"]) >= ALERT_TTL_SEC:
        return True
    return False


def same_market_conflict(event_id: str, mkey: str, name: str, point, roi: float) -> str | None:
    """V3.5.2 (idea de Sandy): devuelve el motivo de bloqueo si ya se envió otra señal
    en el mismo partido y mercado (ej. Over 150.5 y luego Under 154.5, o +28.5 y luego +27.5)."""
    if not ONE_PICK_PER_MARKET:
        return None
    rec = EVENT_ALERTS.get(event_id)
    if not rec:
        return None
    prev = rec.get("markets", {}).get(mkey)
    if not prev:
        return None
    if prev["name"] == name and prev["point"] == point:
        return None  # es la misma señal; should_alert decide si es una mejora real
    if roi >= SAME_MARKET_OVERRIDE_ROI:
        return None  # rentabilidad excepcional: se permite
    if prev["name"] == name:
        return f"mismo lado en otra línea (ya enviada {prev['name']} {prev['point']})"
    return f"lado contrario (ya enviada {prev['name']} {prev['point']})"


def remember_market_pick(event_id: str, commence, mkey: str, name: str, point, roi: float):
    rec = EVENT_ALERTS.setdefault(event_id, {"picks": [], "stake_sum": 0.0, "commence": commence})
    rec.setdefault("markets", {}).setdefault(mkey, {"name": name, "point": point, "roi": roi})


def rehydrate_memory_from_db():
    """V3.5.2: al reiniciar Render, recupera las señales ya enviadas de partidos que no han empezado,
    para no volver a mandarlas."""
    now = datetime.now(timezone.utc)
    try:
        with DB_LOCK:
            conn = sqlite3.connect(DB_FILE, timeout=15)
            conn.row_factory = sqlite3.Row
            try:
                rows = conn.execute("SELECT * FROM signals ORDER BY created_utc").fetchall()
            finally:
                conn.close()
    except Exception as e:
        print(f"[DB] Error recuperando memoria: {type(e).__name__}: {e}")
        return
    n = 0
    for r in rows:
        commence = parse_iso(r["commence_utc"])
        if commence is None or commence <= now:
            continue
        created = parse_iso(r["created_utc"])
        SENT_CACHE[r["sig_id"]] = {
            "odds": float(r["cuota_entrada"]),
            "roi": float(r["roi_entrada"]),
            "sent_ts": created.timestamp() if created else time.time(),
            "commence": commence,
        }
        rec = EVENT_ALERTS.setdefault(r["event_id"], {"picks": [], "stake_sum": 0.0, "commence": commence})
        keys = r.keys()
        if "rh_id" in keys and r["rh_id"]:
            SIG_RHID[r["sig_id"]] = r["rh_id"]
        if r["sig_id"] not in rec["picks"]:
            rec["picks"].append(r["sig_id"])
            rec["stake_sum"] += float(r["stake_pct"] or 0.0)
            if ("stake_tier_pct" in keys and r["stake_tier_pct"] and "etiqueta" in keys
                    and r["etiqueta"] == ETQ_COSECHA):   # V3.9.3: el tope cuenta solo lo invertido
                rec["tier_pct_sum"] = rec.get("tier_pct_sum", 0.0) + float(r["stake_tier_pct"])
        point = None if r["linea"] is None else round(float(r["linea"]), 4)
        if "rh_id" in keys and r["rh_id"] and not any(l.get("sig") == r["sig_id"] for l in rec.get("lados", [])):
            rec.setdefault("lados", []).append({
                "fam": r["market_fam"], "sel": r["seleccion"],
                "cosecha": "etiqueta" in keys and r["etiqueta"] == ETQ_COSECHA,
                "rh_id": r["rh_id"], "texto": _sel_txt(r["seleccion"], r["linea"], r["market_fam"]), "sig": r["sig_id"]})
        remember_market_pick(r["event_id"], commence, r["mercado"], r["seleccion"], point, float(r["roi_entrada"]))
        n += 1
    # V4.2: las entradas del 🌊 Flujo Puro con dinero real también cuentan para "una entrada por partido"
    nf = 0
    try:
        filas_f = v36_rows("SELECT * FROM flujo WHERE COALESCE(stake_usd, 0) > 0 AND resultado IS NULL")
    except Exception:
        filas_f = []
    br = bankroll_actual() if filas_f else 0.0
    for r in filas_f:
        commence = parse_iso(r["commence_utc"] or "")
        if commence is None or commence <= now:
            continue
        rec = EVENT_ALERTS.setdefault(r["event_id"], {"picks": [], "stake_sum": 0.0, "commence": commence})
        if not any(l.get("sig") == r["sig"] for l in rec.get("lados", [])):
            rh_f = "DOG" if str(r["sig"]).startswith("dog|") else "FLUJO"      # V4.3.3: Competidor B
            rec.setdefault("lados", []).append({"fam": r["fam"], "sel": r["seleccion"], "cosecha": True, "rh_id": rh_f,
                                                "texto": _sel_txt(r["seleccion"], r["linea"], r["fam"]), "sig": r["sig"]})
            if br > 0:
                rec["tier_pct_sum"] = rec.get("tier_pct_sum", 0.0) + float(r["stake_usd"]) / br
            nf += 1
    try:
        filas_e = v36_rows("SELECT * FROM sombra WHERE COALESCE(stake_usd, 0) > 0 AND resultado IS NULL")
    except Exception:
        filas_e = []
    br = br or (bankroll_actual() if filas_e else 0.0)
    for r in filas_e:                                   # V4.3: 🪞 ESPEJO con dinero real
        commence = parse_iso(r["commence_utc"] or "")
        if commence is None or commence <= now:
            continue
        rec = EVENT_ALERTS.setdefault(r["event_id"], {"picks": [], "stake_sum": 0.0, "commence": commence})
        if not any(l.get("sig") == r["sig"] for l in rec.get("lados", [])):
            rec.setdefault("lados", []).append({"fam": r["fam"], "sel": r["seleccion"], "cosecha": True, "rh_id": "ESPEJO",
                                                "texto": _sel_txt(r["seleccion"], r["linea"], r["fam"]), "sig": r["sig"]})
            if br > 0:
                rec["tier_pct_sum"] = rec.get("tier_pct_sum", 0.0) + float(r["stake_usd"]) / br
            nf += 1
    print(f"[DB] Memoria recuperada: {n} señales y {nf} entradas del Flujo Puro / ESPEJO de partidos por empezar.")


def _sharp_label(keys: list[str], method_tag: str) -> str:
    if keys == ["pinnacle"]:
        return f"Pinnacle ({method_tag})"
    return f"Multi-Sharp ({method_tag})"


def build_reference_map(sport: str, tmarket: dict, target_dt: datetime, books: dict, now_utc: datetime,
                        age_override: int | None = None, skew_override: int | None = None) -> dict:
    mkey = tmarket["key"]
    fam = market_family(mkey)
    is_period = is_period_market(mkey)
    age_limit = age_override or (PERIOD_MAX_AGE_SEC if is_period else MAX_AGE_SEC)
    skew_limit = skew_override or (PERIOD_MAX_SKEW_SEC if is_period else MAX_SKEW_SEC)

    wanted = {outcome_key(o) for o in tmarket["outcomes"]}
    wanted_names = {name for name, _ in wanted}
    target_pt_by_name = {name: pt for name, pt in wanted}

    allowed_sharp = set(SHARP_BOOKS) - set(TARGET_BOOKS)
    allowed_ref = set(REF_BOOKS) - set(TARGET_BOOKS)
    allowed_all = allowed_sharp | allowed_ref

    exact_sharp, exact_ref = {}, {}
    alt_sharp, alt_ref = {}, {}

    for bk, b in books.items():
        if bk not in allowed_all:
            continue
        best_alt_candidate = None
        for m in b.get("markets", []):
            if m.get("key") != mkey or not valid_market(m):
                continue
            r_ts = m.get("last_update") or b.get("last_update")
            fresh_r, _, r_dt = is_fresh(r_ts, now_utc, max_age_override=age_limit)
            if not fresh_r or r_dt is None:
                continue
            if abs((r_dt - target_dt).total_seconds()) > skew_limit:
                STATE["skew_rejected"] += 1
                continue

            m_keys = {outcome_key(o) for o in m["outcomes"]}
            if m_keys == wanted:
                probs = fair_probs_doble(m)
                if probs:
                    (exact_sharp if bk in allowed_sharp else exact_ref)[bk] = probs
                    best_alt_candidate = None
                    break
            elif (
                ALT_LINE_ENABLED
                and not is_period
                and fam in ("spreads", "totals")
                and {name for name, _ in m_keys} == wanted_names
            ):
                probs = fair_probs_doble(m)
                if not probs:
                    continue
                projected = {}
                deltas = []
                valid_proj = True
                for (name, pt_ref), p_ref in probs.items():
                    pt_tgt = target_pt_by_name.get(name)
                    if pt_ref is None or pt_tgt is None:
                        valid_proj = False
                        break
                    p_alt = interpolate_alt_prob(sport, fam, name, p_ref, pt_ref, pt_tgt)
                    if p_alt is None:
                        valid_proj = False
                        break
                    projected[(name, pt_tgt)] = p_alt
                    deltas.append(abs(pt_tgt - pt_ref))
                if valid_proj and len(projected) == len(wanted):
                    tot_p = math.fsum(projected.values())
                    if tot_p > 0:
                        projected = {k: v / tot_p for k, v in projected.items()}
                        avg_delta = statistics.mean(deltas)
                        if best_alt_candidate is None or avg_delta < best_alt_candidate[1]:
                            best_alt_candidate = (projected, avg_delta)

        if best_alt_candidate is not None:
            (alt_sharp if bk in allowed_sharp else alt_ref)[bk] = best_alt_candidate

    method_tag = ("Doble" if DEVIG_DOBLE_ON else ("Power" if DEVIG_METHOD != "multiplicative" else "Mult"))

    def _build_consensus(obs_dict: dict) -> tuple[dict, dict]:
        if len(obs_dict) < MIN_REF_BOOKS:
            return {}, {}
        raw_meds = {k: statistics.median(obs[k] for obs in obs_dict.values()) for k in wanted}
        tot = math.fsum(raw_meds.values())
        if tot <= 0:
            return {}, {}
        vec = {k: v / tot for k, v in raw_meds.items()}
        spreads = {}
        for k in wanted:
            vals = [obs[k] for obs in obs_dict.values()]
            spreads[k] = max(vals) - min(vals)
        return vec, spreads

    cons_vec, cons_spread = _build_consensus(exact_ref)
    alt_sharp_probs = {bk: item[0] for bk, item in alt_sharp.items()}
    alt_ref_probs = {bk: item[0] for bk, item in alt_ref.items()}
    alt_cons_vec, alt_cons_spread = _build_consensus(alt_ref_probs)

    result = {}
    for k in wanted:
        has_exact_cons = (k in cons_vec) and (cons_spread.get(k, 1.0) <= MAX_REF_SPREAD)
        if k in cons_vec and not has_exact_cons:
            STATE["dispersion_rejected"] += 1

        if exact_sharp:
            p_sharp = statistics.mean(obs[k] for obs in exact_sharp.values())
            if has_exact_cons and abs(p_sharp - cons_vec[k]) > MAX_SHARP_GAP:
                STATE["dispersion_rejected"] += 1
                continue
            label = _sharp_label(list(exact_sharp.keys()), method_tag)
            # V4.5 · ⚖️ Pinnacle y Circa discrepan → la señal queda en observación (no llega como Cosecha)
            if "pinnacle" in exact_sharp and "circasports" in exact_sharp and \
                    abs(exact_sharp["pinnacle"][k] - exact_sharp["circasports"][k]) > SHARPS_DIV_MAX:
                label += f" {SHARPS_DIV_TXT}"
                STATE["sharps_divididos"] = STATE.get("sharps_divididos", 0) + 1
            result[k] = (p_sharp, label, len(exact_sharp), 1.0, 0.0)
            continue

        if has_exact_cons:
            if alt_sharp_probs:
                p_alt_sh = statistics.mean(obs[k] for obs in alt_sharp_probs.values())
                if abs(p_alt_sh - cons_vec[k]) > MAX_SHARP_GAP:
                    STATE["dispersion_rejected"] += 1
                    continue
            result[k] = (cons_vec[k], f"Consenso ({method_tag})", len(exact_ref), CONSENSUS_KELLY, 0.0)
            continue

        has_alt_cons = (k in alt_cons_vec) and (alt_cons_spread.get(k, 1.0) <= MAX_REF_SPREAD)
        if alt_sharp_probs:
            p_alt_sh = statistics.mean(obs[k] for obs in alt_sharp_probs.values())
            if has_alt_cons and abs(p_alt_sh - alt_cons_vec[k]) > MAX_SHARP_GAP:
                STATE["dispersion_rejected"] += 1
                continue
            avg_d = statistics.mean(item[1] for item in alt_sharp.values())
            label = _sharp_label(list(alt_sharp.keys()), method_tag) + f" Alt Δ{avg_d:g}"
            result[k] = (p_alt_sh, label, len(alt_sharp_probs), ALT_LINE_KELLY, avg_d)
            continue

        if has_alt_cons:
            avg_d = statistics.mean(item[1] for item in alt_ref.values())
            label = f"Consenso ({method_tag}) Alt Δ{avg_d:g}"
            result[k] = (alt_cons_vec[k], label, len(alt_ref_probs), CONSENSUS_KELLY * ALT_LINE_KELLY, avg_d)

    return result


def scan_event(sport: str, ev: dict, now_utc: datetime, cycle_hits: list):
    update_closing_clv_for_event(ev, now_utc)

    commence = parse_iso(ev.get("commence_time", ""))
    if commence is None or commence <= now_utc + timedelta(seconds=60):
        return

    books = {b["key"]: b for b in ev.get("bookmakers", [])}
    target_key = next((k for k in TARGET_BOOKS if k in books), None)
    if not target_key:
        return

    target_book = books[target_key]
    for tmarket in target_book.get("markets", []):
        mkey = tmarket.get("key", "")
        fam = market_family(mkey)
        is_period = is_period_market(mkey)
        age_limit = PERIOD_MAX_AGE_SEC if is_period else MAX_AGE_SEC

        if not valid_market(tmarket):
            STATE["incomplete_rejected"] += 1
            continue

        t_ts = tmarket.get("last_update") or target_book.get("last_update")
        fresh_t, age_t, target_dt = is_fresh(t_ts, now_utc, max_age_override=age_limit)
        if not fresh_t or target_dt is None:
            STATE["stale_rejected"] += 1
            continue

        references = build_reference_map(sport, tmarket, target_dt, books, now_utc)
        if not references:
            continue

        market_novig = fair_probs(tmarket)

        for o in tmarket.get("outcomes", []):
            O = o.get("price")
            if isinstance(O, bool) or not isinstance(O, (int, float)) or not math.isfinite(O) or O <= 1.0:
                continue

            # Límite de cuota negativa (ej. -140 -> 1.714 decimal)
            if MIN_DEC_ODDS > 0 and O < MIN_DEC_ODDS:
                continue

            key_out = outcome_key(o)
            ref = references.get(key_out)
            if ref is None:
                continue
            p_est, source, n_refs, k_factor, alt_delta = ref
            velocidad = registrar_movimiento(ev["id"], mkey, o["name"], o.get("point"), p_est)

            q_push = estimate_push_prob(mkey, o.get("point"))
            if q_push is None:
                continue

            roi_floor_eff = required_roi_for_odds(O) + piso_offset(sport, fam)
            is_longshot = O >= LONGSHOT_ODDS
            period_factor = 0.85 if is_period else 1.0
            _, tier_code_pre = classify_tier(max(0.0, (1.0 - q_push) * ((p_est * O) - 1.0)))
            profile_key = make_profile_key(sport, fam, tier_code_pre, source)
            clv_mult, clv_samples, clv_hist_avg = get_dynamic_kelly_multiplier(profile_key)

            effective_k_factor = k_factor * period_factor * (LONGSHOT_KELLY if is_longshot else 1.0) * clv_mult
            p_imp = 1.0 / O
            p_novig_entry = float(market_novig.get(key_out, p_imp))
            roi, p_req, stake_f = calc_metrics_and_kelly(p_est, O, q_push, effective_k_factor, roi_floor=roi_floor_eff)
            # V3.9.9: 🌊 Canalizador de Flujo Puro (el precio afilado se movió y Hard Rock todavía no lo siguió)
            if (FLUJO_ON and velocidad == "mercado a favor" and roi > 0 and not source.startswith("Consenso")
                    and LAST_DP.get((ev["id"], mkey, o["name"]), 0.0) >= FLUJO_DP_MIN and not is_period):
                registrar_flujo(sport, ev, mkey, fam, o, O, p_est, roi, LAST_DP.get((ev["id"], mkey, o["name"]), 0.0),
                                source, stake_f, now_utc, alt_delta=alt_delta, edad=age_t, q_push=q_push,
                                velocidad=velocidad)
            # V4.3.3: 🐺 Competidor B (underdogs +110 a +200 con ventaja de precio, en paralelo al Ecosistema A)
            if (DOG_ON and DOG_CUOTA_MIN - 1e-9 <= O <= DOG_CUOTA_MAX + 1e-9 and roi >= DOG_ROI_MIN
                    and not is_period and alt_delta == 0):
                registrar_underdog(sport, ev, mkey, fam, o, O, p_est, roi, source, now_utc, edad=age_t,
                                   q_push=q_push, velocidad=velocidad)
            if p_req > 1.0 or roi < NEAR_MISS_ROI:
                continue

            ev_rec_existing = EVENT_ALERTS.get(ev["id"])
            # V3.9.3: el tope del partido cuenta solo lo realmente invertido (💵), no las 🔍
            used_event_pct = ev_rec_existing.get("tier_pct_sum", 0.0) if ev_rec_existing else 0.0
            remaining_event_pct = max(0.0, MAX_EVENT_PCT - used_event_pct)
            effective_stake_f = min(stake_f, remaining_event_pct)

            tier_label, tier_code = classify_tier(roi)
            blocked_longshot = (MAX_DEC_ODDS > 0) and (O > MAX_DEC_ODDS)

            if roi < roi_floor_eff:
                STATE["near_misses"] += 1
                if alt_delta == 0:
                    registrar_sombra(sport, ev, mkey, fam, o, O, p_est, roi, roi_floor_eff, now_utc)
                log_row({
                    "hora_utc": now_utc.isoformat(timespec="seconds"),
                    "event_id": ev["id"],
                    "deporte": sport,
                    "juego": f"{ev['away_team']} @ {ev['home_team']}",
                    "inicio": ev["commence_time"],
                    "mercado": mkey,
                    "seleccion": o["name"],
                    "linea": o.get("point"),
                    "alt_delta": round(alt_delta, 2),
                    "casa": target_key,
                    "cuota_dec": round(O, 4),
                    "p_imp": round(p_imp, 4),
                    "p_ref": round(p_est, 4),
                    "q_push": round(q_push, 4),
                    "p_req_min": round(p_req, 4),
                    "roi": round(roi, 4),
                    "nivel": tier_code,
                    "fuente": source,
                    "n_casas": n_refs,
                    "edad_seg": age_t,
                    "stake_pct": round(effective_stake_f, 4),
                    "alertada": False,
                    "resultado": "",
                    "clv_cuota": "",
                })
                continue

            if blocked_longshot:
                STATE["longshot_blocked"] += 1
                continue

            # V3.5.2: una sola señal por partido y mercado (antes de gastar en la auditoría)
            motivo_conflicto = same_market_conflict(ev["id"], mkey, o["name"], key_out[1], roi)
            if motivo_conflicto:
                STATE["same_market_blocked"] += 1
                print(f"[MISMO MERCADO] {ev['away_team']} @ {ev['home_team']} | {mkey.upper()} {o['name']} {o.get('point')} -> {motivo_conflicto}")
                continue

            # V3.5.2.1: primero la regla de no repetir (idea de Sandy). Si la señal ya se envió y no
            # mejoró, no se vuelve a consultar la biblioteca (ahorra saldo de OpenAI) ni se re-registra.
            sig = f"{ev['id']}|{mkey}|{o['name']}|{key_out[1]}|{target_key}"
            if not should_alert(sig, O, roi):
                continue
            envio_previo = dict(SENT_CACHE[sig]) if sig in SENT_CACHE else None

            if o.get("point") is not None:
                linea_str = f" {o['point']:g}" if fam == "totals" else f" {o['point']:+g}"
            else:
                linea_str = ""
            cuota_am = f"+{round((O - 1) * 100)}" if O >= 2.0 else f"{round(-100 / (O - 1))}"
            juego_str = f"{ev['away_team']} @ {ev['home_team']}"

            # V3.9.5: Capa A y calibración se calculan ANTES de la biblioteca, para que lea los números reales
            es_actualizacion = sig in SENT_CACHE
            categoria = make_categoria(sport, fam, tier_code)
            factor_nucleo = effective_k_factor
            p_cal, roi_cal, kelly_cal, n_cal, mult_inc = kelly_calibrado(sport, fam, p_est, O, q_push, factor_nucleo)
            capa_a = contexto_capa_a(sport, ev, fam, o["name"], o.get("point"), velocidad)
            noticias = noticias_previas(sport, ev)          # V4.1 · Capa N antes de la biblioteca

            auditoria = auditar_con_biblioteca({
                "deporte": sport,
                "mercado": f"{mkey.upper()} -> {o['name']}{linea_str}",
                "cuota_hrb": cuota_am,
                "cuota_dec": round(O, 2),
                "p_imp_hrb": round(p_imp * 100, 1),
                "p_ref": round(p_est * 100, 1),
                "fuente": source,
                "n_casas": n_refs,
                "roi_pct": round(roi * 100, 1),
                "nivel": tier_code,
                "delta_pts": round(alt_delta, 2),
                "kelly_pct": round(effective_stake_f * 100, 2),
                "piso_exigido_pct": round(roi_floor_eff * 100, 1),
                "roi_calibrado_pct": round(roi_cal * 100, 1),
                "p_calibrada": round(p_cal * 100, 1),
                "capa_a": texto_capa_a(capa_a) or "sin datos",
                "noticias": noticias or "sin reportes",
                "edad_cuota_seg": age_t, "edad_max_seg": age_limit,           # V4.3.3: datos duros (cuota vieja)
                "roi_sospechoso_pct": round(SUSPECT_ROI * 100, 1),            # V4.3.3: datos duros (línea rota)
            })

            aprobada_rag = bool(auditoria.get("aprobada", False))

            log_row({
                "hora_utc": now_utc.isoformat(timespec="seconds"),
                "event_id": ev["id"],
                "deporte": sport,
                "juego": juego_str,
                "inicio": ev["commence_time"],
                "mercado": mkey,
                "seleccion": o["name"],
                "linea": o.get("point"),
                "alt_delta": round(alt_delta, 2),
                "casa": target_key,
                "cuota_dec": round(O, 4),
                "p_imp": round(p_imp, 4),
                "p_ref": round(p_est, 4),
                "q_push": round(q_push, 4),
                "p_req_min": round(p_req, 4),
                "roi": round(roi, 4),
                "nivel": tier_code,
                "fuente": source,
                "n_casas": n_refs,
                "edad_seg": age_t,
                "stake_pct": round(effective_stake_f, 4),
                "alertada": True,
                "resultado": "",
                "clv_cuota": "",
            })

            biblioteca_no = None
            if not aprobada_rag:
                # V3.9.5: el NO de la biblioteca ya no borra la señal; la manda a 🔍 LABORATORIO con su motivo
                STATE["rag_blocked"] += 1
                biblioteca_no = (auditoria.get("motivo_no") or auditoria.get("resumen") or "sin respaldo").strip()
                print(f"[BIBLIOTECA NO] {juego_str} | {mkey.upper()} {o['name']}{linea_str} @ {cuota_am} (ROI {roi:+.1%}) -> {biblioteca_no}")

            if roi > STATE["max_roi_seen"]:
                STATE["max_roi_seen"] = round(roi, 4)

            ventaja_sobre_piso = roi - roi_floor_eff
            notas = []
            if roi_floor_eff > MIN_ROI:
                notas.append(f"⚖️ Cuota cargada: piso exigido ajustado a {roi_floor_eff:+.1%}.")
            if is_period:
                notas.append(f"⏱️ Tramo corto (mitad/cuarto): frescura estricta ({age_limit}s) y Kelly 0.85x.")
            if alt_delta > 0:
                notas.append(
                    f"📐 Alt-Line Pricing (Δ{alt_delta:g} pts): Hard Rock rezagado frente a la línea real "
                    f"(Kelly ajustado a {ALT_LINE_KELLY:.2f}x)."
                )
            if source.startswith("Consenso"):
                notas.append("ℹ️ Sin Sharp directo: Kelly ajustado a 0.5x por menor certeza.")
            if is_longshot:
                notas.append("⚡ Cuota larga (alta varianza): Kelly ajustado a 0.5x.")
            if clv_samples >= CLV_MIN_SAMPLES:
                notas.append(
                    f"📈 Kelly CLV Dinámico: {clv_mult:.2f}x (CLV hist. {clv_hist_avg:+.2%} en {clv_samples} cierres)."
                )
            if q_push > 0:
                notas.append(f"ℹ️ Línea entera: ROI real ajustado por push estimado ({q_push:.1%}).")
            if roi >= SUSPECT_ROI:
                notas.append("⚠️ ROI extremo: confirma precio vivo en Hard Rock antes de ejecutar.")

            resumen_lib = str(auditoria.get("resumen", "") or "").strip()
            if len(resumen_lib) > 300:
                resumen_lib = resumen_lib[:297].rstrip() + "…"
            nota_biblioteca = f"📚 <b>Biblioteca ({esc(liga_corta(sport))} + generales):</b> {esc(resumen_lib)}"
            if biblioteca_no:
                nota_biblioteca = (f"📚 <b>Biblioteca ({esc(liga_corta(sport))} + generales) dice NO:</b> "
                                   f"{esc(biblioteca_no[:300])}")

            # V3.6 + V3.9.3: etiqueta 💵/🔍 con las reglas del perfil, monto con tope firme por partido
            etiqueta, motivo_etq = decidir_etiqueta(mkey, fam, O, roi, source, alt_delta, categoria, sport, roi_cal, o.get("point"),
                                                    edad=age_t)
            # V4.5.5 · 🌾 el dinero lo abre el sub-patrón (lado + rango de ventaja), no la vertical completa
            sub_clave = (descubridor.clave_sub(grupo_de(sport, fam), fam, o["name"], o.get("point"), O, roi)
                         if (RENTA_ON and not is_period) else None)
            libre, motores_teo = None, set()
            tags_r = {"clima": clima_partido(sport, ev)} if (RENTA_ON and not es_actualizacion) else {}
            vert_360 = bool(sub_clave) and renta_360(sport, fam)     # el 3 de 3 del carril abre como siempre
            if sub_clave and not es_actualizacion and not biblioteca_no and (
                    etiqueta == ETQ_COSECHA or decidir_etiqueta(mkey, fam, O, roi, source, alt_delta, categoria, sport, roi_cal,
                                                                o.get("point"), edad=age_t, gate_vertical=False)[0] == ETQ_COSECHA):
                # V4.5.5: todos los motores opinan sobre la señal que pasa tus filtros, tengan dinero o no
                libre, motores_teo = abrir_por_motores(sport, fam, o, O, juego_str, ev["commence_time"], source, alt_delta,
                                                       {**capa_a, **tags_r}, sub_clave, vert_360)
            if sub_clave and etiqueta == ETQ_COSECHA and not es_actualizacion and not vert_360 \
                    and renta_estado(sub_clave) != "COSECHA":
                if not libre:
                    etiqueta, motivo_etq = ETQ_CALIB, f"vertical {grupo_de(sport, fam)} · {renta_motivo(sub_clave)}"
                else:
                    motivo_etq = f"🔭 {motor_txt(libre)}: {titulo_patron(libre)}"
            # V3.9.5 (mejora 2): una sola entrada 💵 por partido; 🔀 GIRO y 📌 CORRELACIÓN
            conflicto_tipo, conflicto_txt = None, None
            if not es_actualizacion:
                conflicto_tipo, conflicto_txt, fuerza_lab, motivo_conf = conflicto_en_partido(ev["id"], fam, o["name"])
                if fuerza_lab and etiqueta == ETQ_COSECHA:
                    etiqueta, motivo_etq = ETQ_CALIB, motivo_conf
                elif fuerza_lab:
                    motivo_etq = f"{motivo_etq} · {motivo_conf}"
            # V3.9.5 (mejora 1): la biblioteca dijo NO → 🔍 con el motivo exacto
            regla_bibno = False
            if biblioteca_no and not es_actualizacion:
                if etiqueta == ETQ_COSECHA and bibno_en_cosecha():
                    # V4.3: el bloque "NO de la biblioteca" está en 💵 por la Regla Maestra 360°
                    regla_bibno = True
                    motivo_etq = (f"📚 bloque NO de la biblioteca graduado por muestra sólida (ROI y CLV positivos)"
                                  if BIBNO_MUESTRA_ON else f"📚 bloque NO de la biblioteca graduado (Regla Maestra 360°: {RM_TXT})")
                    notas.append(f"📚 La biblioteca dijo NO, pero su bloque está en 💵: {bibno_texto()}")
                elif etiqueta == ETQ_COSECHA:
                    regla_bibno = True                      # V4.2: se mide aparte como bloque "NO de la biblioteca"
                    etiqueta, motivo_etq = ETQ_CALIB, f"{BIBNO_PREFIJO}: {biblioteca_no}"
                else:
                    motivo_etq = f"{motivo_etq} · la biblioteca también dice NO"
            regla = "spread20" if motivo_etq == MOTIVO_SPREAD20 else ("bibno" if regla_bibno else None)
            # V4.3.7 · 🧭 Capa E 360°: elegible si pasa toda la alineación de la Cosecha y solo la frena la vertical en 🔍
            capae_elegible = False
            if (RM360_ON and CAPA_E_ON and not es_actualizacion and etiqueta != ETQ_COSECHA and not fuerza_lab
                    and not biblioteca_no and not is_period):
                try:
                    capae_elegible = decidir_etiqueta(mkey, fam, O, roi, source, alt_delta, categoria, sport, roi_cal,
                                                      o.get("point"), edad=age_t, gate_vertical=False)[0] == ETQ_COSECHA
                except Exception as e:
                    print(f"[CAPA E 360] elegible: {type(e).__name__}: {e}")
            # V4.5 · 🔭 Descubridor: un patrón confirmado en partidos nuevos abre la Cosecha a la señal que solo frenaba
            # la vertical en Invernal (pasa toda la alineación: filtros, biblioteca, una entrada por partido).
            desc_patron = None
            if (V45_ON and DESC_ON and descubridor and not RENTA_ON and not es_actualizacion and etiqueta != ETQ_COSECHA
                    and not fuerza_lab and not biblioteca_no and not is_period):
                try:
                    if capae_elegible or decidir_etiqueta(mkey, fam, O, roi, source, alt_delta, categoria, sport, roi_cal,
                                                          o.get("point"), edad=age_t, gate_vertical=False)[0] == ETQ_COSECHA:
                        hallado = descubridor.coincide(sport, fam, o["name"], o.get("point"), O, juego_str,
                                                       ev["commence_time"])
                        if hallado:
                            desc_patron = "DESC|" + hallado[0]
                            etiqueta = ETQ_COSECHA
                            motivo_etq = f"🔭 patrón descubierto y confirmado en partidos nuevos: {hallado[1]}"
                            capae_elegible = False
                except Exception as e:
                    print(f"[DESCUBRIDOR] coincide: {type(e).__name__}: {e}")
            used_tier = (ev_rec_existing or {}).get("tier_pct_sum", 0.0) if ev_rec_existing else 0.0
            tier_monto = tier_code
            alt_tope = False
            if etiqueta == ETQ_COSECHA and alt_delta > 0 and compuerta_alt_abierta():
                # V3.9.9.2: compuerta abierta → sin tope Micro; el monto lo pone el Kelly del núcleo
                notas.append(f"📐 Compuerta Alt-Line abierta (Regla Maestra 360°: {RM_TXT}): "
                             f"sin tope Micro, monto con el Kelly del núcleo.")
            elif etiqueta == ETQ_COSECHA and alt_delta > 0 and not alt_confirmada(fam)[0]:
                tier_monto, alt_tope = "micro", True
                notas.append(f"📐 Alternativa en 💵 con tope Micro hasta que la Capa D la confirme en vivo "
                             f"({alt_confirmada(fam)[1]}/{ALT_CONFIRMA_N}).")
            # V3.9.2 (mejoras 1 y 2): Kelly guía mientras el grupo se calibra en vivo; luego mezcla por confianza
            kelly_monto, modo_kelly, conf_cal, n_vivo_cal = kelly_para_monto(sport, fam, effective_stake_f, kelly_cal)
            original = None
            if es_actualizacion:
                try:
                    f0 = v36_rows("SELECT rh_id, etiqueta, stake_usd, stake_tier_pct, tg_msg_id, roi_entrada, nivel, "
                                  "motivo_observacion FROM signals WHERE sig_id = ?", (sig,))
                    original = f0[0] if f0 else None
                except Exception:
                    original = None
            subio_alt = False
            monto_plano = False
            nivel_esc = None
            if original is not None and original["etiqueta"]:
                # Una actualización conserva la etiqueta y el monto de la señal original: no se invierte dos veces
                etiqueta = original["etiqueta"]
                if etiqueta != ETQ_COSECHA and original["motivo_observacion"]:
                    motivo_etq = original["motivo_observacion"]
                # V3.9.5 (mejora 5): ⬆️ SUBIÓ POR ALT — la señal sube de nivel al moverse la línea alternativa
                roi_ori = float(original["roi_entrada"] or 0.0)
                if alt_delta > 0 and RANGO_NIVEL.get(tier_code, 0) > RANGO_NIVEL.get(original["nivel"] or "", 0):
                    subio_alt = True
                    notas.append(f"⬆️ <b>SUBIÓ POR ALT</b>: de {roi_ori:+.1%} a {roi:+.1%} al mover la línea alternativa "
                                 f"(Δ{alt_delta:g} pts) · se mide aparte para calibrar ese submercado.")
                stake_usd = float(original["stake_usd"] or 0.0)
                stake_tier_pct = float(original["stake_tier_pct"] or 0.0)
            elif ESCALERA_ON and etiqueta == ETQ_COSECHA:
                # V4.0 ÉLITE · 🪜 Escalera Firme: el Régimen Bayesiano sigue decidiendo si la vertical está en 💵,
                # pero el monto lo pone la escalera (piso firme, ningún Kelly lo recorta). Sale en Nivel 1 (o Escudo)
                # y la Llave 2 la sube a Nivel 2 / Nivel 3 en el mismo mensaje.
                motivo_motor = None
                if MOTOR_V4 and not RM360_ON:
                    _, _, motivo_motor = v4_fraccion(sport, fam, p_est, p_cal, O, q_push)
                if not motivo_motor:
                    # V4.3: el patrón que la habilitó decide el escalón (Escudo hasta su primer acierto, luego Nivel 1)
                    patron = "MOD|BIBNO" if regla_bibno else f"VERT|{grupo_de(sport, fam)}"
                    if desc_patron:
                        patron = desc_patron            # V4.5: escalón del patrón descubierto (entra en Escudo)
                    # V4.4: ⚡ Doble Alineación del carril + ventaja de entrada de esta señal deciden el escalón
                    stake_usd, stake_tier_pct, nivel_esc, motivo_motor = motor_escalera_v44(
                        used_tier, patron, roi, cuota=O, sub=None if (regla_bibno or vert_360) else (libre or sub_clave))
                if motivo_motor:
                    etiqueta, motivo_etq = ETQ_CALIB, motivo_motor
                    stake_usd, stake_tier_pct, nivel_esc = 0.0, 0.0, None
                else:
                    alt_tope = False
                    notas[:] = [n for n in notas if not n.startswith("📐 Alternativa en 💵 con tope Micro")]
                    notas.append(texto_escalera(nivel_esc, stake_usd))
                    if linea_doble(patron):
                        notas.append(linea_doble(patron))
            else:
                f_v4 = txt_v4 = motivo_v4 = None
                if MOTOR_V4 and etiqueta == ETQ_COSECHA:
                    f_v4, txt_v4, motivo_v4 = v4_fraccion(sport, fam, p_est, p_cal, O, q_push)
                stake_usd, stake_tier_pct, monto_plano, motivo_motor = motor_capital(
                    tier_monto, used_tier, kelly_monto, O, cosecha=(etiqueta == ETQ_COSECHA), f_v4=f_v4, motivo_v4=motivo_v4)
                if txt_v4:
                    notas.append(txt_v4)
                if etiqueta == ETQ_COSECHA and motivo_motor:
                    # V3.9.9: el Kelly del núcleo no llega al piso de entrada → se mide en 🔍
                    etiqueta, motivo_etq = ETQ_CALIB, motivo_motor
                elif etiqueta == ETQ_COSECHA and MOTOR_V4:
                    notas.append(f"💰 Entrada ${stake_usd:,.2f} (escalones de ${MONTO_ESCALON_USD:,.2f}, piso ${PISO_PLANO_USD:,.2f}, "
                                 f"techo {V4_TECHO_POS:.0%}) · en juego ${exposicion_abierta_usd():,.2f} de "
                                 f"${bankroll_actual() * EXPOSICION_MAX_PCT:,.2f} ({EXPOSICION_MAX_PCT:.0%})")
                elif etiqueta == ETQ_COSECHA and monto_plano:
                    notas.append(f"💰 Piso plano: Kelly del núcleo ${bankroll_actual() * kelly_monto * factor_cuota(O):,.2f} "
                                 f"(≥ ${PISO_PLANO_KELLY_USD:,.2f}) → entrada de ${PISO_PLANO_USD:,.2f} como MICRO · "
                                 f"{texto_escudo()}")
                elif etiqueta == ETQ_COSECHA and STAKE_FIJO_ON:
                    notas.append(f"🌱 Rotación Estacional: stake fijo {STAKE_FIJO_PCT:.1%} del bankroll → ${stake_usd:,.2f} · "
                                 f"en juego ${exposicion_abierta_usd():,.2f} de ${bankroll_actual() * EXPOSICION_MAX_PCT:,.2f} "
                                 f"({EXPOSICION_MAX_PCT:.0%})")
                elif etiqueta == ETQ_COSECHA and KELLY_PROPORCIONAL and bankroll_actual() < PISO_PLANO_HASTA:
                    notas.append(f"💰 Kelly del núcleo ${bankroll_actual() * kelly_monto * factor_cuota(O):,.2f} → entrada de "
                                 f"${stake_usd:,.2f} (escalones de ${MONTO_ESCALON_USD:,.2f}, piso ${PISO_PLANO_USD:,.2f}) · "
                                 f"{texto_escudo()}")
                elif etiqueta == ETQ_COSECHA:
                    notas.append(f"💰 Motor de Capital: Kelly del núcleo × cuota {factor_cuota(O):.2f} · {texto_escudo()}")
                if etiqueta == ETQ_COSECHA and stake_usd < MIN_INVERSION_USD:
                    # V3.9.3: tope firme del partido. Si ya no cabe el mínimo jugable, la señal pasa a observación
                    etiqueta = ETQ_CALIB
                    motivo_etq = (f"tope del {MAX_EVENT_PCT:.0%} del partido alcanzado "
                                  f"(ya invertido {used_tier:.2%} del bankroll)")
            if ev_rec_existing and sig not in ev_rec_existing["picks"] and used_tier > 0:
                notas.append(f"🔗 Correlación: este partido ya tiene {used_tier:.2%} invertido; tope firme {MAX_EVENT_PCT:.0%}.")
            usar_b = (not es_actualizacion) and capa_b_cupo(etiqueta == ETQ_COSECHA)
            rh_id = (SIG_RHID.get(sig) or (original["rh_id"] if original is not None else None)) if es_actualizacion else None
            id_nuevo = not rh_id
            if id_nuevo:
                rh_id = tomar_rh_id()
            hora_miami = hora_inicio_miami(commence)

            # V3.9.3 (regla de Sandy): 5%+ → el otro lado del mercado se mide en sombra
            contrario = None
            if roi >= ROI_TRAMPA_MIN and not es_actualizacion:
                contrario = registrar_contrario(sport, ev, tmarket, mkey, fam, key_out, references, now_utc, rh_id)
                if contrario:
                    otro, O2, roi2 = contrario
                    if otro.get("point") is not None:
                        l2 = f" {otro['point']:g}" if fam == "totals" else f" {otro['point']:+g}"
                    else:
                        l2 = " (ML)"
                    espejo_ok = (etiqueta != ETQ_COSECHA and espejo_en_cosecha(sport, fam)
                                 and alertar_espejo(sport, ev, mkey, fam, otro, O2, roi2, rh_id))
                    if espejo_ok:
                        notas.append(f"🪞 ESPEJO en 💵: {esc(otro['name'])}{esc(l2)} @ {dec_a_am(O2)} salió como Cosecha "
                                     f"(el lado contrario de {esc(grupo_de(sport, fam))} validó la Regla Maestra 360°).")
                    else:
                        notas.append(f"🔄 Lado contrario en sombra: {esc(otro['name'])}{esc(l2)} @ {dec_a_am(O2)} "
                                     f"(ROI estimado {roi2:+.1%}) · se mide sin invertir.")

            # ---------- V3.9.6: alerta en texto normal, en el orden aprobado por Sandy (1 al 10) ----------
            seleccion_txt = f"{o['name']}{linea_str}" if fam != "h2h" else f"{o['name']} (ML)"
            cambios_txt = ""
            if es_actualizacion:
                partes_c = []
                if envio_previo:
                    am_prev = dec_a_am(float(envio_previo["odds"]))
                    if am_prev != cuota_am:
                        partes_c.append(f"cuota {am_prev} → {cuota_am}")
                    if abs(roi - float(envio_previo["roi"])) >= 0.0005:
                        partes_c.append(f"ROI {float(envio_previo['roi']):+.1%} → {roi:+.1%}")
                if subio_alt and original is not None:
                    partes_c.append(f"nivel {str(original['nivel'] or '').upper()} → {tier_code.upper()}")
                cambios_txt = " · ".join(partes_c) or "mejoró la señal"
            estado_original = "💵 COSECHA" if etiqueta == ETQ_COSECHA else "❄️ INVERNAL"
            # 1. Nivel · ID · rango
            tier_vista = "micro" if (etiqueta == ETQ_COSECHA and not es_actualizacion and (monto_plano or alt_tope)) else tier_code
            rango_vista = (f"ROI {roi:+.1%} · monto MICRO" if tier_vista != tier_code else RANGO_TXT.get(tier_code, ''))
            linea_nivel = (f"<b>{NIVEL_CORTO.get(tier_vista, tier_label)} · ID {id_visible(rh_id)} · "
                           f"{rango_vista}</b>").replace(" · </b>", "</b>")
            # 2. Estado  ·  6. Monto a invertir · estado
            if es_actualizacion:
                linea_estado = (f"🔁 <b>ACTUALIZACIÓN DE {id_visible(rh_id)} · YA REGISTRADA</b> "
                                f"(señal original en {estado_original})")
                linea_inv = "💵 <b>Invertir: $0 · NO SUMES OTRA ENTRADA</b>"
            elif etiqueta == ETQ_COSECHA:
                linea_estado = "💵 <b>COSECHA · INVERSIÓN VALIDADA</b>"
                linea_inv = f"💵 <b>Invertir: {txt_monto(stake_usd, stake_tier_pct)}</b> · COSECHA ACTIVA"
            else:
                linea_estado = "❄️ <b>INVERNAL · EN OBSERVACIÓN</b>"
                linea_inv = "💵 Invertir: $0.00 · SOLO OBSERVACIÓN"
            # V3.9.7: línea 5 con el mercado en mayúsculas al inicio (SPREAD · TOTALS · MONEYLINE)
            etiqueta_mercado = {"spreads": "SPREAD", "totals": "TOTALS", "h2h": "MONEYLINE"}.get(fam, mkey.upper())
            if is_period:
                etiqueta_mercado = mkey.upper()
            seleccion_linea5 = o["name"] if fam == "h2h" else seleccion_txt
            bloque_1_6 = [
                linea_nivel,                                                              # 1
                linea_estado,                                                             # 2
                f"🕒 <b>{hora_miami}</b>",                                                # 3
                f"{icono_deporte(sport)} <b>{esc(liga_corta(sport))} · {esc(juego_str)}</b>",  # 4
                f"🎯 <b>{etiqueta_mercado} · {esc(seleccion_linea5)} @ {cuota_am}</b> en Hard Rock",  # 5
                linea_inv,                                                                # 6
            ]
            # 7. Ejecución, probabilidades, ROI real, stake guía, stake calibrado y motivo
            ajustes_k = [f"{ALT_LINE_KELLY:.2f}x Alt-Line"] if alt_delta > 0 else []
            if source.startswith("Consenso"):
                ajustes_k.append("0.5x consenso")
            if es_actualizacion:
                motivo_txt = (f"la entrada quedó registrada en la señal original {id_visible(rh_id)} (Cosecha); "
                              f"este mensaje solo informa el cambio" if etiqueta == ETQ_COSECHA else
                              f"{motivo_etq} · actualización de la señal original {id_visible(rh_id)}")
            elif etiqueta == ETQ_COSECHA:
                motivo_txt = f"{motivo_etq} · vertical {grupo_de(sport, fam)} en Cosecha"
            else:
                motivo_txt = motivo_etq
            bloque_7 = []
            # V4.3.8 · 🌱 patrón que habilitó esta 💵 (para su línea de CLV y su vida en Telegram)
            patron_vida = ((desc_patron or ("MOD|BIBNO" if regla_bibno else (None if vert_360 else (libre or sub_clave)) or f"VERT|{grupo_de(sport, fam)}"))
                           if (etiqueta == ETQ_COSECHA and not es_actualizacion) else None)
            linea_vida = vida_linea(patron_vida)
            if es_actualizacion:
                bloque_7.append(f"• <b>Qué cambió:</b> {esc(cambios_txt)}")
            bloque_7 += [
                f"• <b>Ejecución:</b> {esc(target_key)} · dec {O:.2f} · cuota vista hace {age_t}s",
                f"• <b>Probabilidades:</b> p_imp HRB {p_imp:.1%} | p_ref {p_est:.1%} ({esc(source)}, {n_refs}) | "
                f"p_req({roi_floor_eff:+.1%}) {p_req:.1%}",
                f"• <b>ROI real estimado:</b> {roi:+.1%} ({ventaja_sobre_piso:+.1%} sobre el piso)",
            ]
            if linea_vida:
                bloque_7.append(f"• <b>{esc(linea_vida)}</b>")
            bloque_7 += [
                f"• <b>Stake del núcleo:</b> {effective_stake_f:.2%} (0.25x Kelly"
                + (", ya ajustado: " + ", ".join(ajustes_k) if ajustes_k else "") + ")",
                f"• <b>Stake calibrado:</b> {kelly_cal:.2%} · monto con {modo_kelly} · "
                f"{texto_confianza(conf_cal, n_vivo_cal)}" + (" · 🛑 freno activo (½)" if freno_factor() < 1 else ""),
            ]
            if motivo_txt:
                bloque_7.append(f"• <b>Motivo:</b> {esc(motivo_txt)}")
            # 8. Alt-Line, Biblioteca, Capa A y lado contrario en sombra (las demás notas técnicas van con el Alt-Line)
            notas_alt = [n for n in notas if n.startswith("📐")]
            notas_sombra = [n for n in notas if n.startswith("🔄")]
            notas_insignia = [n for n in notas if n.startswith("⬆️") or n.startswith("🔗")]
            notas_otras = [n for n in notas if n not in notas_alt and n not in notas_sombra and n not in notas_insignia]
            bloque_8 = notas_alt + notas_otras + [nota_biblioteca]
            if texto_capa_a(capa_a):
                bloque_8.append(esc(texto_capa_a(capa_a)))
            if noticias:
                bloque_8.append(f"📰 Capa N (leída antes de la biblioteca): {esc(noticias[:350])}")
            bloque_8 += notas_sombra
            # 9. Llave 2 y el submercado a vigilar
            if usar_b:
                bloque_9 = ["🔑 Llave 2: analizando…"]
            elif es_actualizacion:
                bloque_9 = texto_llave2_guardada(sig)
            else:
                bloque_9 = ["🔑 <b>Llave 2:</b> no se consultó en esta señal (cupo diario de la Llave 2)."]
            # 10. Insignias: Correlación, Giro, Subió por Alt
            bloque_10 = []
            if conflicto_txt:
                bloque_10.append(esc(conflicto_txt))
            bloque_10 += notas_insignia
            if bloque_10:
                bloque_10 = ["🏅 <b>Insignias activas</b>"] + bloque_10
            msg = armar_mensaje_texto([bloque_1_6, bloque_7, bloque_8, bloque_9, bloque_10])

            responder_a = original["tg_msg_id"] if (original is not None and "tg_msg_id" in original.keys()) else None
            # V3.9.8 (regla 1): el 🔍 se guarda y se mide en el disco sin llegar a Telegram
            silencio = lab_silencioso() and etiqueta != ETQ_COSECHA
            # V4.3.4: en cada 💵 nueva, primero la burbuja de disparo rápido; luego la tarjeta 1-10 de siempre
            if not silencio and etiqueta == ETQ_COSECHA and not es_actualizacion:
                enviar_disparo_hrb(linea_disparo_hrb(sport, fam, ev["away_team"], ev["home_team"], o["name"],
                                                     o.get("point"), O, commence))
            message_id = None if silencio else send_telegram_id(msg, reply_to=responder_a)
            if not message_id and id_nuevo and not silencio:
                devolver_rh_id(rh_id)
            if message_id or silencio:
                SENT_CACHE[sig] = {"odds": O, "roi": roi, "sent_ts": time.time(), "commence": commence}
                ev_rec = EVENT_ALERTS.setdefault(ev["id"], {"picks": [], "stake_sum": 0.0, "commence": commence})
                remember_market_pick(ev["id"], commence, mkey, o["name"], key_out[1], roi)
                if not es_actualizacion:
                    ev_rec.setdefault("lados", []).append({"fam": fam, "sel": o["name"], "cosecha": etiqueta == ETQ_COSECHA,
                                                           "rh_id": rh_id, "texto": seleccion_txt, "sig": sig})
                if sig not in ev_rec["picks"]:
                    ev_rec["picks"].append(sig)
                    ev_rec["stake_sum"] += effective_stake_f
                    if etiqueta == ETQ_COSECHA:
                        ev_rec["tier_pct_sum"] = ev_rec.get("tier_pct_sum", 0.0) + stake_tier_pct
                SIG_RHID[sig] = rh_id
                STATE["alerts_sent"] += 1
                if message_id and libre and patron_vida == libre and etiqueta == ETQ_COSECHA:
                    abrir_registro_libre(libre)
                if message_id and patron_vida:
                    vida_entrada(sig, patron_vida, "signals", cuota_am, roi, stake_usd, liga_corta(sport))
                if alt_delta > 0:
                    STATE["alt_line_alerts"] += 1

                register_open_signal({
                    "sig_id": sig,
                    "created_utc": now_utc.isoformat(timespec="seconds"),
                    "event_id": ev["id"],
                    "deporte": sport,
                    "juego": juego_str,
                    "commence_utc": ev["commence_time"],
                    "mercado": mkey,
                    "market_fam": fam,
                    "seleccion": o["name"],
                    "linea": o.get("point"),
                    "casa": target_key,
                    "cuota_entrada": round(O, 4),
                    "p_imp_entrada": round(p_imp, 4),
                    "p_novig_entrada": round(p_novig_entry, 4),
                    "p_ref_entrada": round(p_est, 4),
                    "roi_entrada": round(roi, 4),
                    "nivel": tier_code,
                    "fuente": source,
                    "n_casas": n_refs,
                    "stake_pct": round(effective_stake_f, 4),
                    "kelly_clv_mult": clv_mult,
                    "profile_key": profile_key,
                })
                if not es_actualizacion:
                    try:
                        v36_exec(
                            "UPDATE signals SET rh_id = ?, etiqueta = ?, categoria = ?, alt_delta = ?, "
                            "stake_tier_pct = ?, stake_usd = ?, regla = ?, tg_msg_id = ?, modo = ?, motivo_observacion = ?, "
                            "conflicto_partido = ?, roi_original = ? WHERE sig_id = ? AND rh_id IS NULL",
                            (rh_id, etiqueta, categoria, round(alt_delta, 2),
                             stake_tier_pct if etiqueta == ETQ_COSECHA else 0.0,
                             stake_usd if etiqueta == ETQ_COSECHA else 0.0, regla, message_id,
                             modo_de(etiqueta), None if etiqueta == ETQ_COSECHA else motivo_etq,
                             conflicto_tipo, round(roi, 4), sig),
                        )
                    except Exception as e:
                        print(f"[V3.6] registro: {type(e).__name__}: {e}")
                    agendar_cita("s", sig, sport, ev["id"], ev["commence_time"], mkey, fam, o["name"], o.get("point"), O)
                    guardar_etiquetas(sig, "A", capa_a)
                    if motores_teo and not fuerza_lab:
                        v36_exec("UPDATE signals SET motores_teo = ? WHERE sig_id = ?", (",".join(sorted(motores_teo)), sig))
                    if tags_r.get("clima"):
                        guardar_etiquetas(sig, "R", tags_r)
                    if alt_tope:
                        try:
                            v36_exec("UPDATE signals SET alt_tope_micro = 1 WHERE sig_id = ?", (sig,))
                        except Exception:
                            pass
                if es_actualizacion and subio_alt:
                    try:
                        v36_exec("UPDATE signals SET subio_por_alt = 1, roi_original = COALESCE(roi_original, roi_entrada) "
                                 "WHERE sig_id = ?", (sig,))
                    except Exception as e:
                        print(f"[V3.9.5] subió por alt: {type(e).__name__}: {e}")
                if usar_b:
                    encolar_capa_b({"sig": sig, "rh_id": rh_id, "message_id": message_id, "msg": msg, "silencio": silencio,
                                    "linea_inv": linea_inv, "linea_estado": linea_estado, "p_ref": round(p_est, 4), "stake_tier_pct": stake_tier_pct if etiqueta == ETQ_COSECHA else 0.0,
                                    "stake_usd": stake_usd if etiqueta == ETQ_COSECHA else 0.0,
                                    "roi_cal": round(roi_cal, 4), "nivel_esc": nivel_esc if etiqueta == ETQ_COSECHA else None,
                                    "validada": etiqueta == ETQ_COSECHA, "ritmo": capa_a.get("ritmo"),
                                    "juego": juego_str, "deporte": sport, "hora": hora_miami,
                                    "mercado": mkey.upper(), "seleccion": f"{o['name']}{linea_str}", "cuota": cuota_am,
                                    "roi": f"{roi:+.1%}", "capa_a": texto_capa_a(capa_a) or "sin datos",
                                    "evento": {"id": ev["id"], "sport_key": sport, "home_team": ev["home_team"],
                                               "away_team": ev["away_team"], "commence_time": ev["commence_time"]},
                                    "capa_a_tags": dict(capa_a), "velocidad": velocidad,
                                    # V4.3.7 · 🧭 Capa E 360°
                                    "capae_elegible": capae_elegible, "fam": fam, "mkey": mkey, "sel_name": o["name"],
                                    "point": o.get("point"), "O": O, "ts_creada": time.time()})

                cycle_hits.append({
                    "juego": juego_str,
                    "sport": sport,
                    "pick": f"{mkey.upper()} → {o['name']}{linea_str}",
                    "cuota_am": cuota_am,
                    "p_ref": p_est,
                    "roi": roi,
                    "tier_code": tier_code,
                    "is_alt": alt_delta > 0,
                    "cosecha": etiqueta == ETQ_COSECHA and not es_actualizacion,
                    "actualizacion": es_actualizacion,
                    "silencio": silencio,
                })



# =====================================================================
# V3.6 ÉLITE — BANKROLL USD · 💵 COSECHA / 🔍 CALIBRACIÓN · LIQUIDACIÓN · FILTRO ADAPTATIVO
#              REPORTE 9:00 AM · /reporte · /export
# =====================================================================

BANKROLL_USD = float(os.getenv("BANKROLL_USD", "1000"))
TIER_STAKE_PCT = {
    "micro": float(os.getenv("STAKE_MICRO_PCT", "0.010")),
    "base": float(os.getenv("STAKE_BASE_PCT", "0.015")),
    "alto": float(os.getenv("STAKE_ALTO_PCT", "0.020")),
    "elite": float(os.getenv("STAKE_ELITE_PCT", "0.020")),
}
COSECHA_ROI_MIN = float(os.getenv("COSECHA_ROI_MIN", "0.025"))
# V3.8.1: toda 💵 sale con un monto que la casa acepte (Kelly calibrado arriba de este piso)
MIN_INVERSION_USD = float(os.getenv("MIN_INVERSION_USD") or os.getenv("MIN_APUESTA_USD") or "1.00")
MIN_APUESTA_USD = MIN_INVERSION_USD  # compatibilidad con la variable anterior en Render
COSECHA_ROI_MAX = float(os.getenv("COSECHA_ROI_MAX", "0.05"))
COSECHA_H2H_MIN_DEC = float(os.getenv("COSECHA_H2H_MIN_DEC", "1.909"))  # h2h: -110 o mejor
CAT_MIN_CLOSED = int(os.getenv("CAT_MIN_CLOSED", "20"))
SETTLE_EVERY_H = float(os.getenv("SETTLE_EVERY_H", "4"))
SETTLE_AFTER_H = float(os.getenv("SETTLE_AFTER_H", "2.5"))
SCORES_DAYS = int(os.getenv("SCORES_DAYS", "3"))
REPORT_HOUR_ET = int(os.getenv("REPORT_HOUR_ET", "9"))
TG_COMMANDS = os.getenv("TG_COMMANDS", "true").lower() == "true"

ETQ_COSECHA = "⭐ JUGADA DE COSECHA (RENTABILIDAD VERIFICADA)"
ETQ_CALIB = "🔍 EN CALIBRACIÓN (SOLO OBSERVACIÓN)"
# V3.8.1: nombres visibles en Telegram (la base de datos conserva los valores de arriba)
VER_VALIDADA = "💵 COSECHA"
VER_MONITOREO = "❄️ INVERNAL"
SEPARADOR = "───────────────"

SPORT_SHORT = {
    "basketball_nba": "NBA", "basketball_ncaab": "NCAAB", "basketball_ncaaw": "NCAAW",
    "americanfootball_nfl": "NFL", "americanfootball_ncaaf": "NCAAF", "icehockey_nhl": "NHL",
    "soccer_epl": "EPL", "soccer_spain_la_liga": "LALIGA", "soccer_italy_serie_a": "SERIEA",
    "soccer_uefa_champs_league": "UCL",
}

V36_COLUMNS = {
    "rh_id": "TEXT",
    "etiqueta": "TEXT",
    "categoria": "TEXT",
    "alt_delta": "REAL",
    "stake_tier_pct": "REAL",
    "stake_usd": "REAL",
    "resultado": "TEXT",
    "marcador": "TEXT",
    "neto_usd": "REAL",
    "neto_u": "REAL",
    "settled_utc": "TEXT",
    "regla": "TEXT",
}

V36_STATE = {"last_settle": 0.0, "last_bg": 0.0, "cat_cache_ts": 0.0, "cat_cache": {}}
SETTLE_LOCK = threading.Lock()


def liga_corta(sport: str) -> str:
    return SPORT_SHORT.get(sport, sport.upper())


def make_categoria(sport: str, fam: str, tier_code: str) -> str:
    return f"{liga_corta(sport)}|{fam.upper()}|{tier_code.upper()}"


def _db():
    conn = sqlite3.connect(DB_FILE, timeout=30)
    conn.row_factory = sqlite3.Row
    return conn


_TX = threading.local()


@contextlib.contextmanager
def transaccion():
    """V4.5.5: todo lo que este hilo lea o escriba adentro con v36_rows / v36_exec va en una sola transacción."""
    with DB_LOCK:
        conn = _db()
        try:
            conn.execute("BEGIN IMMEDIATE")
            _TX.conn = conn
            yield
            conn.commit()
        except BaseException:
            conn.rollback()
            raise
        finally:
            _TX.conn = None
            conn.close()


def respaldar_disco(nombre: str) -> str:
    """V4.5.5: copia completa y consistente de la base en DATA_DIR/respaldos. Devuelve el texto del resultado."""
    if not os.path.exists(DB_FILE):
        return "disco nuevo: todavía no hay historial que respaldar"
    carpeta = os.path.join(DATA_DIR, "respaldos")
    os.makedirs(carpeta, exist_ok=True)
    destino = os.path.join(carpeta, nombre)
    if os.path.exists(destino):
        return f"respaldo {nombre} ya existe"
    peso = os.path.getsize(DB_FILE) + (os.path.getsize(DB_FILE + "-wal") if os.path.exists(DB_FILE + "-wal") else 0)
    if shutil.disk_usage(carpeta).free < peso * 1.5 + 20_000_000:
        return "⚠️ respaldo en espera: hace falta más espacio libre en el disco"
    tmp = destino + ".tmp"
    a, b = sqlite3.connect(DB_FILE, timeout=30), sqlite3.connect(tmp)
    try:
        a.backup(b)
        ok = b.execute("PRAGMA quick_check").fetchone()[0] == "ok"
    finally:
        b.close()
        a.close()
    if not ok:
        os.remove(tmp)
        return "⚠️ el respaldo no pasó la verificación y se descartó"
    os.replace(tmp, destino)
    registros = destino[:-3] + "_registros"                    # la vida y los carriles viven en archivos aparte
    os.makedirs(registros, exist_ok=True)
    for x in os.listdir(DATA_DIR):
        if x.startswith(("vida_", "giros", "carriles", "doble_")) and x.endswith((".json", ".csv")):
            shutil.copy2(os.path.join(DATA_DIR, x), os.path.join(registros, x))
    diarios = sorted(x for x in os.listdir(carpeta) if x.startswith("diario_") and x.endswith(".db"))
    for x in diarios[:-max(1, RESPALDOS_MAX)]:
        os.remove(os.path.join(carpeta, x))
        shutil.rmtree(os.path.join(carpeta, x[:-3] + "_registros"), ignore_errors=True)
    return f"respaldo {nombre} guardado y verificado ({peso / 1e6:.1f} MB)"


def v36_rows(sql: str, params=()):
    tx = getattr(_TX, "conn", None)
    if tx is not None:
        return tx.execute(sql, params).fetchall()
    with DB_LOCK:
        conn = _db()
        try:
            return conn.execute(sql, params).fetchall()
        finally:
            conn.close()


def v36_exec(sql: str, params=()):
    tx = getattr(_TX, "conn", None)
    if tx is not None:
        return tx.execute(sql, params).rowcount
    with DB_LOCK:
        conn = _db()
        try:
            cur = conn.execute(sql, params)
            conn.commit()
            return cur.rowcount
        finally:
            conn.close()


def meta_get(key: str, default=None):
    try:
        r = v36_rows("SELECT v FROM meta WHERE k = ?", (key,))
        return r[0]["v"] if r else default
    except Exception:
        return default


def meta_set(key: str, value):
    try:
        v36_exec("INSERT INTO meta (k, v) VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v", (key, str(value)))
    except Exception as e:
        print(f"[META] {key}: {type(e).__name__}: {e}")


def v36_migrate():
    """Agrega las columnas y tablas de la V3.6 sin tocar los datos que ya existen en /var/data/v2."""
    with DB_LOCK:
        conn = _db()
        try:
            cols = {r[1] for r in conn.execute("PRAGMA table_info(signals)").fetchall()}
            for col, typ in V36_COLUMNS.items():
                if col not in cols:
                    conn.execute(f"ALTER TABLE signals ADD COLUMN {col} {typ}")
            conn.execute("CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT)")
            conn.execute("""
                CREATE TABLE IF NOT EXISTS categorias (
                    categoria TEXT PRIMARY KEY,
                    estado TEXT NOT NULL DEFAULT 'cosecha',
                    n_cerradas INTEGER,
                    clv_prom REAL,
                    neto_u REAL,
                    actualizado_utc TEXT
                )
            """)
            conn.commit()
        finally:
            conn.close()


def next_rh_id(now_utc: datetime) -> str:
    day = now_utc.astimezone(ET_TZ).strftime("%Y%m%d")
    try:
        n = int(v36_rows("SELECT COUNT(*) AS c FROM signals WHERE rh_id LIKE ?", (f"RH-{day}-%",))[0]["c"] or 0)
    except Exception:
        n = random.randint(500, 899)
    return f"RH-{day}-{n + 1:03d}"


def categoria_estado(categoria: str) -> str:
    """'cosecha' (activa) o 'calibracion'. Sin historial suficiente, la categoría está activa."""
    now = time.monotonic()
    if now - V36_STATE["cat_cache_ts"] > 300:
        try:
            V36_STATE["cat_cache"] = {r["categoria"]: r["estado"] for r in v36_rows("SELECT categoria, estado FROM categorias")}
            V36_STATE["cat_cache_ts"] = now
        except Exception:
            pass
    return V36_STATE["cat_cache"].get(categoria, "cosecha")




# ---------------- Liquidación de resultados (/scores) ----------------

def es_linea_cuarto(point) -> bool:
    """Líneas como -0.25, +0.75 o 2.25: la inversión se divide en dos mitades."""
    try:
        x = float(point) * 4
    except (TypeError, ValueError):
        return False
    return abs(x - round(x)) < 1e-9 and int(round(x)) % 2 != 0


def grade_pick(sport: str, mkey: str, sel: str, point, home: str, away: str, scores: dict):
    """V3.8: las líneas de cuarto se califican como dos mitades (MEDIA GANADA / MEDIA PERDIDA)."""
    fam = market_family(mkey)
    if fam in ("spreads", "totals") and point is not None and es_linea_cuarto(point):
        a = grade_una(sport, mkey, sel, float(point) - 0.25, home, away, scores)
        b = grade_una(sport, mkey, sel, float(point) + 0.25, home, away, scores)
        if a is None or b is None:
            return None
        par = {a, b}
        if par == {"GANADA"}:
            return "GANADA"
        if par == {"PERDIDA"}:
            return "PERDIDA"
        if par == {"GANADA", "PUSH"}:
            return "MEDIA GANADA"
        if par == {"PERDIDA", "PUSH"}:
            return "MEDIA PERDIDA"
        return "PUSH"
    return grade_una(sport, mkey, sel, point, home, away, scores)


def grade_una(sport: str, mkey: str, sel: str, point, home: str, away: str, scores: dict):
    if home not in scores or away not in scores:
        return None
    hs, as_ = scores[home], scores[away]
    fam = market_family(mkey)
    if sel == home:
        mine, other = hs, as_
    elif sel == away:
        mine, other = as_, hs
    else:
        mine = other = None
    if fam == "h2h":
        if sel == "Draw":
            return "GANADA" if hs == as_ else "PERDIDA"
        if mine is None:
            return None
        if mine > other:
            return "GANADA"
        if mine < other:
            return "PERDIDA"
        return "PERDIDA" if sport.startswith("soccer") else "PUSH"
    if fam == "spreads" and point is not None and mine is not None:
        diff = mine + float(point) - other
        return "GANADA" if diff > 0 else ("PERDIDA" if diff < 0 else "PUSH")
    if fam == "totals" and point is not None:
        tot = hs + as_
        if math.isclose(tot, float(point)):
            return "PUSH"
        if sel == "Over":
            return "GANADA" if tot > float(point) else "PERDIDA"
        if sel == "Under":
            return "GANADA" if tot < float(point) else "PERDIDA"
    return None



# ---------------- Filtro adaptativo por categoría ----------------

def evaluar_categorias():
    """V3.9.3: decide con dinero real.
    · Categoría activa (💵) → pasa a 🔍 si el CLV es negativo y las jugadas CON INVERSIÓN pierden dinero.
    · Categoría en 🔍 (sin dinero) → vuelve a 💵 si el CLV es positivo y sus señales ganan a 1 unidad.
    Los montos de referencia de las 🔍 nunca cuentan como dinero."""
    try:
        rows = v36_rows("""
            SELECT categoria, etiqueta, stake_usd, neto_usd, cuota_entrada, resultado,
                   COALESCE(clv_pct, clv_novig_pct) AS clv
            FROM signals
            WHERE categoria IS NOT NULL AND resultado IN ('GANADA','PERDIDA','PUSH')
        """)
        actuales = {r["categoria"]: r["estado"] for r in v36_rows("SELECT categoria, estado FROM categorias")}
    except Exception as e:
        print(f"[CATEGORÍAS] {type(e).__name__}: {e}")
        return
    grupos = {}
    for r in rows:
        grupos.setdefault(r["categoria"], []).append(r)
    unidad = BANKROLL_USD * 0.01 or 1.0
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for cat, filas in grupos.items():
        if "|".join(cat.split("|")[:2]).upper() in (PILARES | NUCLEO_GRUPOS):
            continue                         # V3.9.9 / V3.9.9.4: los grupos del núcleo no se pausan por categoría
        n = len(filas)
        clvs = [float(r["clv"]) for r in filas if r["clv"] is not None]
        clv = statistics.mean(clvs) if clvs else None
        inv = [r for r in filas if con_inversion(r)]
        neto_real_u = math.fsum(float(r["neto_usd"] or 0.0) for r in inv) / unidad     # dinero real, en unidades
        plano_u = math.fsum(_k(r["resultado"], float(r["cuota_entrada"])) for r in filas if not con_inversion(r))
        estado = actuales.get(cat, "cosecha")
        nuevo = estado
        medida = neto_real_u if estado == "cosecha" else plano_u
        if n >= CAT_MIN_CLOSED and clv is not None:
            if estado == "cosecha" and len(inv) >= CAT_MIN_CLOSED and clv < 0 and neto_real_u < 0:
                nuevo = "calibracion"
            elif estado == "calibracion" and clv > 0 and plano_u > 0:
                nuevo = "cosecha"
        neto = round(medida, 3)
        v36_exec(
            """INSERT INTO categorias (categoria, estado, n_cerradas, clv_prom, neto_u, actualizado_utc)
               VALUES (?, ?, ?, ?, ?, ?)
               ON CONFLICT(categoria) DO UPDATE SET estado = excluded.estado, n_cerradas = excluded.n_cerradas,
               clv_prom = excluded.clv_prom, neto_u = excluded.neto_u, actualizado_utc = excluded.actualizado_utc""",
            (cat, nuevo, n, clv, neto, now),
        )
        if nuevo != estado:
            clv_txt = f"{clv * 100:+.2f}%" if clv is not None else "sin dato"
            try:
                v36_exec("INSERT INTO eventos_cat (ts, categoria, accion, n, clv, neto) VALUES (?, ?, ?, ?, ?, ?)",
                         (now, cat, "pausa" if nuevo == "calibracion" else "reactiva", n, clv, neto))
            except Exception as e:
                print(f"[CATEGORÍAS] evento: {type(e).__name__}: {e}")
            if nuevo == "calibracion" and AVISOS_A_VOZ:
                v45_a_voz(f"🔍 Categoría {esc(cat)} a invernal · {len(inv)} jugadas con inversión · CLV {clv_txt}")
            elif AVISOS_A_VOZ:
                v45_a_voz(f"💵 Categoría {esc(cat)} restaurada a Cosecha · {n} señales cerradas · CLV {clv_txt}")
            elif nuevo == "calibracion":
                send_telegram(f"🔍 <b>Categoría a ❄️ invernal:</b> {esc(cat)}\n• {len(inv)} jugadas con inversión · "
                              f"CLV {clv_txt} · dinero real {neto_real_u * unidad:+,.2f} USD\n"
                              f"• Sus próximas señales llegarán como 🔍 solo observación.")
            else:
                send_telegram(f"💵 <b>Categoría restaurada a 💵 Cosecha:</b> {esc(cat)}\n"
                              f"• {n} señales cerradas · CLV {clv_txt} · en observación {plano_u:+.2f} u a 1 unidad")
    V36_STATE["cat_cache_ts"] = 0.0


# ---------------- Reporte ejecutivo ----------------

CERRADAS = ("GANADA", "PERDIDA", "PUSH")


def con_inversion(r) -> bool:
    """V3.9.2: una jugada cuenta como inversión solo si fue 💵 y llevó monto real (> $0).
    Las 🔍 guardan un monto de referencia que nunca se invirtió: no entra en dinero ni en ROI."""
    try:
        return r["etiqueta"] == ETQ_COSECHA and float(r["stake_usd"] or 0.0) > 0.0
    except (KeyError, IndexError, TypeError, ValueError):
        return False


def _resumen(rows) -> dict:
    """V3.9.2 (mejora 3): dinero y ROI solo sobre jugadas con inversión.
    ROI real = ganancia neta ÷ monto invertido en las jugadas cerradas."""
    inv = [r for r in rows if con_inversion(r)]
    g = sum(1 for r in inv if r["resultado"] == "GANADA")
    p = sum(1 for r in inv if r["resultado"] == "PERDIDA")
    pu = sum(1 for r in inv if r["resultado"] == "PUSH")
    pend = sum(1 for r in inv if r["resultado"] is None)
    cerradas = [r for r in inv if r["resultado"] in CERRADAS]
    invertido = math.fsum(float(r["stake_usd"] or 0.0) for r in cerradas)
    neto = math.fsum(float(r["neto_usd"] or 0.0) for r in cerradas)
    neto_u = math.fsum(float(r["neto_u"] or 0.0) for r in cerradas)
    clvs = [c for c in (clv_de(r) for r in inv) if c is not None]
    return {
        "n": len(inv), "g": g, "p": p, "pu": pu, "pend": pend,
        "wr": (g / (g + p)) if (g + p) else None,
        "invertido": invertido, "neto": neto, "neto_u": neto_u,
        "roi": (neto / invertido) if invertido else None,
        "clv": (statistics.mean(clvs) if clvs else None), "clv_n": len(clvs),
    }


def _resumen_observacion(rows) -> dict:
    """Señales sin inversión (🔍 y anteriores a V3.6): se miden a 1 unidad fija, sin dólares."""
    obs = [r for r in rows if not con_inversion(r)]
    cerradas = [r for r in obs if r["resultado"] in CERRADAS]
    g = sum(1 for r in cerradas if r["resultado"] == "GANADA")
    p = sum(1 for r in cerradas if r["resultado"] == "PERDIDA")
    pu = sum(1 for r in cerradas if r["resultado"] == "PUSH")
    u = math.fsum(_k(r["resultado"], float(r["cuota_entrada"])) for r in cerradas)
    clvs = [c for c in (clv_de(r) for r in obs) if c is not None]
    return {
        "n": len(obs), "g": g, "p": p, "pu": pu, "pend": sum(1 for r in obs if r["resultado"] is None),
        "wr": (g / (g + p)) if (g + p) else None, "u": u,
        "roi": (u / len(cerradas)) if cerradas else None,
        "clv": (statistics.mean(clvs) if clvs else None), "clv_n": len(clvs),
    }


def _txt_clv(s: dict) -> str:
    return f"{s['clv'] * 100:+.2f}% ({s['clv_n']})" if s["clv"] is not None else "sin dato"


def _linea_resumen(nombre: str, s: dict) -> list[str]:
    wr = f"{s['wr']:.1%}" if s["wr"] is not None else "—"
    roi = f"{s['roi']:+.1%}" if s["roi"] is not None else "—"
    return [
        f"<b>{nombre}</b>: {s['n']} con inversión · {s['g']}-{s['p']}-{s['pu']} · pendientes {s['pend']} · acierto {wr}",
        f"   Invertido ${s['invertido']:,.2f} · ganancia {s['neto']:+,.2f} USD ({s['neto_u']:+.2f} u) · ROI real {roi} · CLV {_txt_clv(s)}",
    ]


def _linea_observacion(nombre: str, s: dict) -> list[str]:
    wr = f"{s['wr']:.1%}" if s["wr"] is not None else "—"
    roi = f"{s['roi']:+.1%}" if s["roi"] is not None else "—"
    return [
        f"<b>{nombre}</b>: {s['n']} señales · {s['g']}-{s['p']}-{s['pu']} · pendientes {s['pend']} · acierto {wr}",
        f"   Sin dinero: a 1 u por señal {s['u']:+.2f} u · {roi} por señal · CLV {_txt_clv(s)}",
    ]


def construir_reporte(titulo: str = "REPORTE MATUTINO") -> str:
    now = datetime.now(timezone.utc)
    try:
        # V3.9.2: el acumulado lee TODO el historial del disco (también las señales anteriores a la V3.6)
        todas = v36_rows("SELECT * FROM signals ORDER BY created_utc")
    except Exception as e:
        return f"No pude leer /var/data/v2 ({type(e).__name__})."
    hace24 = now - timedelta(hours=24)

    def en_24h(r):
        c = parse_iso(r["created_utc"] or "")
        s = parse_iso(r["settled_utc"] or "")
        return (c and c >= hace24) or (s and s >= hace24)

    dia = [r for r in todas if en_24h(r)]
    cos = lambda rows: [r for r in rows if r["etiqueta"] == ETQ_COSECHA]
    cal = lambda rows: [r for r in rows if r["etiqueta"] == ETQ_CALIB]
    previas = lambda rows: [r for r in rows if not r["etiqueta"]]

    br, pico, dd = curva_bankroll()
    var = br - BANKROLL_USD
    L = [f"🌅 <b>{titulo} · Real Harvest V3.9.9 ÉLITE</b>",
         f"{now.astimezone(ET_TZ).strftime('%d/%m/%Y %I:%M %p')} ET",
         f"💵 Bankroll actual <b>${br:,.2f}</b> (inicio ${BANKROLL_USD:,.2f} · {var:+,.2f} USD · {var / BANKROLL_USD if BANKROLL_USD else 0:+.2%})",
         f"   Punto más alto ${pico:,.2f} · caída desde el pico {dd:.1%} · 1 u = ${BANKROLL_USD * 0.01:,.2f}", ""]
    L.append("<b>Últimas 24 horas</b>")
    L.append(f"• Enviadas: {len(dia)} (💵 {len(cos(dia))} · 🔍 {len(cal(dia))})")
    L += ["• " + x for x in _linea_resumen("💵 Cosecha", _resumen(dia))]
    L += ["• " + x for x in _linea_observacion("❄️ Invernal", _resumen_observacion(cal(dia)))]
    L.append("")
    L.append("<b>Acumulado histórico (todo el disco)</b>")
    n_prev = len(previas(todas))
    L.append(f"• Registradas: {len(todas)} (💵 {len(cos(todas))} · 🔍 {len(cal(todas))}"
             + (f" · anteriores a la V3.6: {n_prev}" if n_prev else "") + ")")
    L += ["• " + x for x in _linea_resumen("💵 Cosecha (rentabilidad real)", _resumen(todas))]
    L += ["• " + x for x in _linea_observacion("❄️ Invernal", _resumen_observacion(cal(todas)))]
    if n_prev:
        L += ["• " + x for x in _linea_observacion("Señales anteriores a la V3.6", _resumen_observacion(previas(todas)))]

    # Diagnóstico por categoría: solo jugadas con inversión
    grupos = {}
    for r in todas:
        if r["categoria"] and con_inversion(r):
            grupos.setdefault(r["categoria"], []).append(r)
    stats = []
    for cat, rows in grupos.items():
        s = _resumen(rows)
        cerr = s["g"] + s["p"] + s["pu"]
        if cerr:
            stats.append((cat, s, cerr))
    L.append("")
    L.append("<b>Diagnóstico operativo</b> (solo jugadas con inversión)")
    # V3.9.9: primero la muestra validada (NCAAB adelante), luego la ganancia
    top = sorted([x for x in stats if x[1]["neto"] > 0], key=lambda x: (-x[2], -x[1]["neto"]))[:3]
    if top:
        L.append("💰 Dónde enfocar capital (por muestra validada):")
        for cat, s, cerr in top:
            muestra = "" if cerr >= CAT_MIN_CLOSED else f" · muestra chica ({cerr})"
            L.append(f"   • {esc(cat)}: {s['g']}-{s['p']}-{s['pu']} · {s['neto']:+,.2f} USD sobre ${s['invertido']:,.2f} · ROI real {s['roi']:+.1%}{muestra}")
    else:
        L.append("💰 Todavía no hay categorías con inversión y ganancia cerrada.")
    # Calibración en vivo: el mismo número de confianza que ve cada alerta
    vivo = calibracion_vivo()
    if vivo:
        L.append("🎚️ Calibración en vivo (misma confianza que ves en las alertas):")
        for g, d in sorted(vivo.items(), key=lambda x: -x[1]["n"])[:8]:
            n_g = int(round(d["n"]))
            modo = ("Kelly del núcleo" if KELLY_NUCLEO else
                    ("Kelly guía" if (n_g < CAL_VIVO_MIN or not KELLY_CALIBRADO) else "mezcla guía + calibrado"))
            L.append(f"   • {esc(g)}: {texto_confianza(n_g / (n_g + CAL_PRIOR_N), n_g)} · monto con {modo}")
    try:
        calib = v36_rows("SELECT * FROM categorias WHERE estado = 'calibracion'")
    except Exception:
        calib = []
    bajos = [x for x in stats if x[1]["clv"] is not None and x[1]["clv"] < 0]
    if calib or bajos:
        L.append("🔧 En qué trabajar y optimizar:")
        for r in calib:
            L.append(f"   • {esc(r['categoria'])} en monitoreo ({r['n_cerradas']} cerradas, {float(r['neto_u'] or 0):+.2f} u)")
        for cat, s, cerr in sorted(bajos, key=lambda x: x[1]["clv"])[:3]:
            L.append(f"   • {esc(cat)}: CLV bajo ({s['clv'] * 100:+.2f}%) en {s['clv_n']} cierres")
    else:
        L.append("🔧 Sin categorías en monitoreo ni con CLV negativo por ahora.")
    contra_txt = lineas_lado_contrario()
    if contra_txt:
        L.append("🔄 Regla del lado contrario (señales de 5%+, a 1 unidad):")
        L += [f"   • {x}" for x in contra_txt]
    L.append(texto_escudo())
    L.append("")
    L.append(f"Créditos The Odds API: {STATE.get('credits_left')} · gastados hoy: {STATE.get('daily_credits_spent')}"
             f" · Llave 2: {capa_b_usadas_hoy()}/{CAPA_B_MAX_DIA}")
    return "\n".join(L)


def enviar_largo(texto: str):
    bloque, tam = [], 0
    for linea in texto.split("\n"):
        if tam + len(linea) + 1 > 3800 and bloque:
            send_telegram("\n".join(bloque))
            bloque, tam = [], 0
        bloque.append(linea)
        tam += len(linea) + 1
    if bloque:
        send_telegram("\n".join(bloque))


# ---------------- Exportación CSV ----------------

EXPORT_COLS = ["Fecha_Miami", "ID", "Liga", "Partido", "Mercado", "Seleccion", "Cuota_HRB", "Etiqueta",
               "ROI_Estimado", "CLV", "Gana_al_cierre", "Inversion_USD", "Resultado", "Neto_USD",
               "Linea_Cierre", "Cuota_Cierre_HRB", "Fuente_Cierre", "Doble_Llave", "Llave2", "Senal_origen", "Etiquetas",
               "Modo", "Motivo_Invernal", "Conflicto_Partido", "Subio_por_Alt", "ROI_Original",
               "Marcador"]                                     # V4.2: marcador final al final (no mueve columnas)
EXPORT_NOCHE = os.getenv("EXPORT_NOCHE", "true").lower() == "true"


def dec_a_am(dec: float) -> str:
    if not dec or dec <= 1.0:
        return ""
    return f"+{round((dec - 1) * 100)}" if dec >= 2.0 else f"{round(-100 / (dec - 1))}"


def _sel_txt(sel, linea, fam) -> str:
    if linea is None:
        return sel or ""
    return f"{sel} {float(linea):g}" if fam == "totals" else f"{sel} {float(linea):+g}"


def _clv_limpio(r):
    """V3.9.3: solo el CLV real (precio de entrada contra la probabilidad justa al cierre). El dato viejo en
    puntos de probabilidad no se mezcla en la misma columna."""
    try:
        v = r["clv_pct"]
        return float(v) if v is not None else None
    except (KeyError, IndexError):
        return None


def exportar_csv() -> bytes:
    """CSV listo para Google Sheets: señales enviadas + sombras del lado contrario, con CLV limpio."""
    import io
    rows = v36_rows("SELECT * FROM signals ORDER BY created_utc")
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(EXPORT_COLS)
    for r in rows:
        keys = r.keys()
        com = parse_iso(r["commence_utc"] or "")
        fecha = com.astimezone(ET_TZ).strftime("%Y-%m-%d %H:%M") if com else ""
        etq = r["etiqueta"] if "etiqueta" in keys and r["etiqueta"] else ""
        etq_corta = "COSECHA" if etq == ETQ_COSECHA else ("LABORATORIO" if etq == ETQ_CALIB else "ANTERIOR")
        clv = _clv_limpio(r)
        invertido = float(r["stake_usd"] or 0.0) if con_inversion(r) else 0.0
        w.writerow([
            fecha, r["rh_id"] or "", liga_corta(r["deporte"]), r["juego"], (r["mercado"] or "").upper(),
            _sel_txt(r["seleccion"], r["linea"], r["market_fam"]),
            dec_a_am(float(r["cuota_entrada"])), etq_corta,
            f"{float(r['roi_entrada']) * 100:.2f}%",
            f"{clv * 100:+.2f}%" if clv is not None else "",
            ("SÍ" if clv > 0 else "NO") if clv is not None else "",
            f"{invertido:.2f}",
            r["resultado"] or "PENDIENTE",
            f"{float(r['neto_usd']):.2f}" if (r["neto_usd"] is not None and invertido > 0) else ("0.00" if r["resultado"] in CERRADAS else ""),
            (f"{float(r['linea_cierre']):g}" if "linea_cierre" in keys and r["linea_cierre"] is not None else ""),
            (dec_a_am(float(r["cuota_cierre"])) if r["cuota_cierre"] else ""),
            (r["fuente_cierre"] or "") if "fuente_cierre" in keys else "",
            ("sí" if "doble_llave" in keys and r["doble_llave"] == 1 else ""),
            (r["llave2"] or "") if "llave2" in keys else "",
            "",
            etiquetas_texto(r["sig_id"]),
            (r["modo"] or "") if "modo" in keys else "",
            (r["motivo_observacion"] or "") if "motivo_observacion" in keys else "",
            (r["conflicto_partido"] or "") if "conflicto_partido" in keys else "",
            ("sí" if "subio_por_alt" in keys and r["subio_por_alt"] == 1 else ""),
            (f"{float(r['roi_original']) * 100:.2f}%" if "roi_original" in keys and r["roi_original"] is not None else ""),
            (r["marcador"] or "") if "marcador" in keys else "",
        ])
    try:
        sombras = v36_rows("SELECT * FROM sombra WHERE COALESCE(origen, '') <> '' ORDER BY created_utc")
    except Exception:
        sombras = []
    for r in sombras:
        com = parse_iso(r["commence_utc"] or "")
        clv = _clv_limpio(r)
        st_e = float(r["stake_usd"] or 0.0) if "stake_usd" in r.keys() else 0.0   # V4.3: 🪞 ESPEJO con dinero real
        w.writerow([
            com.astimezone(ET_TZ).strftime("%Y-%m-%d %H:%M") if com else "", "", liga_corta(r["deporte"]), r["juego"],
            (r["mercado"] or "").upper(), _sel_txt(r["seleccion"], r["linea"], r["fam"]),
            dec_a_am(float(r["cuota"])), ("ESPEJO 💵" if st_e > 0 else "CONTRARIO (sombra)"), f"{float(r['roi'] or 0) * 100:.2f}%",
            f"{clv * 100:+.2f}%" if clv is not None else "", ("SÍ" if clv > 0 else "NO") if clv is not None else "",
            f"{st_e:.2f}", r["resultado"] or "PENDIENTE",
            (f"{float(r['neto_usd'] or 0):.2f}" if st_e > 0 and r["resultado"] in CERRADAS else
             ("0.00" if r["resultado"] in CERRADAS else "")),
            (f"{float(r['linea_cierre']):g}" if r["linea_cierre"] is not None else ""),
            (dec_a_am(float(r["cuota_cierre"])) if r["cuota_cierre"] else ""),
            r["fuente_cierre"] or "", "", "", id_visible(r["origen"]), "",
            ("COSECHA" if st_e > 0 else "LABORATORIO"),
            ("🪞 ESPEJO en Cosecha (Regla Maestra 360°)" if st_e > 0 else "lado contrario medido en sombra"), "", "", "",
            (r["marcador"] or "") if "marcador" in r.keys() else "",
        ])
    # V4.2: las entradas del 🌊 Flujo Puro también llegan al CSV (con o sin dinero real)
    try:
        flujo = v36_rows("SELECT * FROM flujo ORDER BY created_utc")
    except Exception:
        flujo = []
    for r in flujo:
        keys = r.keys()
        com = parse_iso(r["commence_utc"] or "")
        clv = _clv_limpio(r)
        st = float(r["stake_usd"] or 0.0)
        motivo = (r["motivo"] or "") if "motivo" in keys else ""
        es_dog = str(r["sig"]).startswith("dog|")                         # V4.3.3: 🐺 Competidor B
        if es_dog:
            etq_csv = "COMPETIDOR B" if st > 0 else "COMPETIDOR B (silencio)"
            nota_csv = f"underdog +110 a +200 · ROI {float(r['roi'] or 0) * 100:+.1f}%"
        else:
            etq_csv = "FLUJO PURO" if st > 0 else "FLUJO (silencio)"
            nota_csv = f"movimiento afilado {float(r['dp'] or 0) * 100:+.1f} pts"
        w.writerow([
            com.astimezone(ET_TZ).strftime("%Y-%m-%d %H:%M") if com else "", "", liga_corta(r["deporte"]), r["juego"],
            (r["mercado"] or "").upper(), _sel_txt(r["seleccion"], r["linea"], r["fam"]),
            dec_a_am(float(r["cuota"])), etq_csv, f"{float(r['roi'] or 0) * 100:.2f}%",
            f"{clv * 100:+.2f}%" if clv is not None else "", ("SÍ" if clv > 0 else "NO") if clv is not None else "",
            f"{st:.2f}", r["resultado"] or "PENDIENTE",
            f"{float(r['neto_usd']):.2f}" if (r["neto_usd"] is not None and st > 0) else ("0.00" if r["resultado"] in CERRADAS else ""),
            (f"{float(r['linea_cierre']):g}" if r["linea_cierre"] is not None else ""),
            (dec_a_am(float(r["cuota_cierre"])) if r["cuota_cierre"] else ""),
            r["fuente_cierre"] or "", "", "", "", nota_csv,
            "COSECHA" if st > 0 else "LABORATORIO", motivo, "", "", "",
            (r["marcador"] or "") if "marcador" in keys else "",
        ])
    return buf.getvalue().encode("utf-8")


def enviar_export(caption: str) -> bool:
    dia = datetime.now(ET_TZ).strftime("%Y%m%d")
    ok = send_document(f"real_harvest_{dia}.csv", exportar_csv(), caption)
    try:
        enviar_vida_export()              # V4.3.8: vida_patrones.csv y giros.csv
    except Exception as e:
        print(f"[VIDA] export: {type(e).__name__}: {e}")
    try:
        enviar_carriles_export()          # V4.4: carriles.csv y doble_alineacion.csv
    except Exception as e:
        print(f"[CARRILES] export: {type(e).__name__}: {e}")
    return ok


def send_document(nombre: str, contenido: bytes, caption: str = "") -> bool:
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        return False
    boundary = f"----rh{random.randint(10 ** 9, 10 ** 10)}"
    partes = []
    for k, v in (("chat_id", TELEGRAM_CHAT_ID), ("caption", caption)):
        partes.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode("utf-8"))
    partes.append(
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"document\"; filename=\"{nombre}\"\r\n"
        f"Content-Type: text/csv\r\n\r\n".encode("utf-8") + contenido + b"\r\n"
    )
    partes.append(f"--{boundary}--\r\n".encode("utf-8"))
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendDocument",
        data=b"".join(partes), method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode("utf-8")).get("ok") is True
    except Exception as e:
        print(f"[EXPORT] {type(e).__name__}: {e}")
        return False


# ---------------- Comandos de Telegram ----------------


def bucle_comandos():
    if not (TG_COMMANDS and TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID):
        return
    offset = None
    espera = 2.0
    while not STOP.is_set():
        try:
            params = {"timeout": "25", "allowed_updates": json.dumps(["message"])}
            if offset is not None:
                params["offset"] = str(offset)
            url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getUpdates"
            req = urllib.request.Request(url, data=urllib.parse.urlencode(params).encode("utf-8"), method="POST")
            with urllib.request.urlopen(req, timeout=45) as r:   # V3.9.9: siempre por encima del long polling (25 s)
                resp = json.loads(r.read().decode("utf-8"))
            espera = 2.0
            for upd in resp.get("result", []):
                offset = upd["update_id"] + 1
                msg = upd.get("message") or {}
                if str(msg.get("chat", {}).get("id")) != TELEGRAM_CHAT_ID:
                    continue
                doc = msg.get("document")
                cap = (msg.get("caption") or "").strip().lower()
                if doc and cap.startswith("/importar"):
                    try:
                        datos = descargar_archivo_telegram(doc["file_id"]).decode("utf-8-sig")
                        send_telegram(importar_historial_csv(datos))
                    except Exception as e:
                        print(f"[IMPORTAR] {type(e).__name__}: {e}")
                        send_telegram("No pude leer el archivo. Verifica que sea el CSV de tus jugadas (jugadas_rh.csv).")
                    continue
                txt = msg.get("text") or ""
                if txt.startswith("/"):
                    try:
                        manejar_comando(txt)
                    except Exception as e:
                        print(f"[COMANDO] {type(e).__name__}: {e}")
                        send_telegram("No pude completar el comando; queda registrado en los logs.")
        except (ConnectionResetError, ConnectionAbortedError, TimeoutError, urllib.error.URLError, OSError) as e:
            # V3.9.9: Errno 104 y cortes de red → reconexión silenciosa con espera progresiva (2 s … 60 s)
            if espera >= 30:
                print(f"[COMANDOS] reconectando ({type(e).__name__}), próximo intento en {espera:.0f}s")
            STOP.wait(espera)
            espera = min(60.0, espera * 2)
        except Exception as e:
            print(f"[COMANDOS] {type(e).__name__}: {e}")
            STOP.wait(10)


# ---------------- Tareas de fondo ----------------



# =====================================================================
# V3.7 ÉLITE — LA VOZ DEL RADAR (idea de Sandy): el sistema se revisa a sí mismo,
#   dice qué salió bien, qué ajusta, qué necesita tiempo y qué pide.
#   · Cierre del día 4:00 AM ET · Voz + reporte 9:00 AM ET
#   · Kelly calibrado con incertidumbre (Baker y McHale, 2013)
#   · Señales sombra (casi-alertas) para saber si conviene bajar o subir el piso
#   · Freno del 10% y propuestas de piso con /aprobar
# =====================================================================

CIERRE_HOUR_ET = int(os.getenv("CIERRE_HOUR_ET", "4"))
CAL_PRIOR_N = float(os.getenv("CAL_PRIOR_N", "40"))         # fuerza de la estimación del mercado
CAL_SIGMA0 = float(os.getenv("CAL_SIGMA0", "0.03"))         # duda inicial sobre la probabilidad
CAL_SIGMA_MIN = float(os.getenv("CAL_SIGMA_MIN", "0.012"))
FRENO_DD = float(os.getenv("FRENO_DD", "0.10"))
FRENO_FACTOR = float(os.getenv("FRENO_FACTOR", "0.5"))
VOZ_IA = os.getenv("VOZ_IA", "true").lower() == "true"
KELLY_CALIBRADO = os.getenv("KELLY_CALIBRADO", "true").lower() == "true"
VOZ_MIN_N = int(os.getenv("VOZ_MIN_N", "20"))
# V3.9.2: señales en vivo cerradas por deporte|mercado antes de que el Kelly calibrado toque el monto
CAL_VIVO_MIN = int(os.getenv("CAL_VIVO_MIN", str(VOZ_MIN_N)))
RAG_SCORES = {}          # deporte -> lista de puntajes de similitud de la biblioteca
CAL_CACHE = {"ts": -1e9, "grupos": {}}
PISOS_DIA = {}


def v37_migrate():
    with DB_LOCK:
        conn = _db()
        try:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS sombra (
                    sig TEXT PRIMARY KEY, created_utc TEXT, event_id TEXT, deporte TEXT, juego TEXT,
                    commence_utc TEXT, mercado TEXT, fam TEXT, seleccion TEXT, linea REAL, cuota REAL,
                    p_ref REAL, roi REAL, piso REAL, resultado TEXT, neto_u REAL, settled_utc TEXT
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS ajustes (
                    clave TEXT PRIMARY KEY, valor REAL, estado TEXT, motivo TEXT, actualizado_utc TEXT
                )
            """)
            conn.commit()
        finally:
            conn.close()


def grupo_de(sport: str, fam: str) -> str:
    return f"{liga_corta(sport)}|{fam.upper()}"


# ---------------- Piso por grupo (propuestas aprobadas) ----------------

def piso_grupo(sport: str, fam: str):
    try:
        r = v36_rows("SELECT valor FROM ajustes WHERE clave = ? AND estado = 'aplicado'", (f"piso|{grupo_de(sport, fam)}",))
        return float(r[0]["valor"]) if r else None
    except Exception:
        return None


PISO_CACHE = {"ts": -1e9, "map": {}}


def piso_offset(sport: str, fam: str) -> float:
    if time.monotonic() - PISO_CACHE["ts"] > 300:
        try:
            PISO_CACHE["map"] = {r["clave"]: float(r["valor"]) for r in v36_rows("SELECT clave, valor FROM ajustes WHERE estado = 'aplicado' AND clave LIKE 'piso|%'")}
        except Exception:
            PISO_CACHE["map"] = {}
        PISO_CACHE["ts"] = time.monotonic()
    v = PISO_CACHE["map"].get(f"piso|{grupo_de(sport, fam)}")
    return (v - MIN_ROI) if v is not None else 0.0


# ---------------- Señales sombra ----------------

def registrar_sombra(sport, ev, mkey, fam, o, O, p_est, roi, piso, now_utc):
    if is_period_market(mkey) or fam not in ("spreads", "totals", "h2h"):
        return
    try:
        sig = f"{ev['id']}|{mkey}|{o['name']}|{o.get('point')}"
        v36_exec(
            "INSERT OR IGNORE INTO sombra (sig, created_utc, event_id, deporte, juego, commence_utc, mercado, fam, "
            "seleccion, linea, cuota, p_ref, roi, piso) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (sig, now_utc.isoformat(timespec="seconds"), ev["id"], sport, f"{ev['away_team']} @ {ev['home_team']}",
             ev["commence_time"], mkey, fam, o["name"], o.get("point"), round(O, 4), round(p_est, 4), round(roi, 4), round(piso, 4)),
        )
        agendar_cita("h", sig, sport, ev["id"], ev["commence_time"], mkey, fam, o["name"], o.get("point"), O)
    except Exception as e:
        print(f"[SOMBRA] {type(e).__name__}: {e}")


# ---------------- Kelly calibrado con incertidumbre ----------------

def calibracion_grupos(force: bool = False) -> dict:
    """Por deporte|mercado: compara la probabilidad que el radar estimó con lo que de verdad pasó."""
    if not force and time.monotonic() - CAL_CACHE["ts"] < 600:
        return CAL_CACHE["grupos"]
    grupos = {}
    try:
        rows = v36_rows("""SELECT deporte, market_fam, p_ref_entrada, resultado FROM signals
                           WHERE resultado IN ('GANADA','PERDIDA') AND p_ref_entrada IS NOT NULL""")
        rows_s = v36_rows("""SELECT deporte, fam AS market_fam, p_ref AS p_ref_entrada, resultado FROM sombra
                             WHERE resultado IN ('GANADA','PERDIDA') AND COALESCE(origen, '') = ''""")
    except Exception:
        return CAL_CACHE["grupos"]
    try:
        rows_h = v36_rows("""SELECT deporte, fam AS market_fam, p_ref AS p_ref_entrada, resultado FROM historial
                             WHERE resultado IN ('GANADA','PERDIDA')""")
    except Exception:
        rows_h = []
    def armar(filas_pesadas):
        out = {}
        for r, peso_r in filas_pesadas:
            g = grupo_de(r["deporte"], r["market_fam"] or "")
            d = out.setdefault(g, {"n": 0.0, "w": 0.0, "p": 0.0})
            d["n"] += peso_r
            d["w"] += peso_r if r["resultado"] == "GANADA" else 0.0
            d["p"] += peso_r * float(r["p_ref_entrada"])
        for g, d in out.items():
            n = d["n"]
            d["wr"] = d["w"] / n
            d["p_media"] = d["p"] / n
            peso = n / (n + CAL_PRIOR_N)
            d["ajuste"] = peso * (d["wr"] - d["p_media"])     # corrección de probabilidad (encogida)
            d["sigma"] = max(CAL_SIGMA_MIN, CAL_SIGMA0 * math.sqrt(CAL_PRIOR_N / (n + CAL_PRIOR_N)))
        return out
    vivas = [(x, 1.0) for x in list(rows) + list(rows_s)]
    grupos = armar(vivas + [(x, HIST_PESO) for x in rows_h])   # diagnóstico de la voz (con experiencia previa)
    vivo = armar(vivas)                                         # dinero: solo señales del sistema actual
    CAL_CACHE.update(ts=time.monotonic(), grupos=grupos, vivo=vivo)
    return grupos


def calibracion_vivo() -> dict:
    """V3.8: el monto y la etiqueta solo se corrigen con señales en vivo; la experiencia previa
    alimenta el diagnóstico, los pisos y los patrones, pero no mueve dinero hasta confirmarse."""
    calibracion_grupos()
    return CAL_CACHE.get("vivo", {})


def kelly_calibrado(sport, fam, p_est, O, q_push, factor_nucleo):
    """Devuelve (p_cal, roi_cal, stake_pct, n_evidencia, mult_incertidumbre)."""
    g = calibracion_vivo().get(grupo_de(sport, fam), {})
    n = g.get("n", 0)
    p_cal = min(0.97, max(0.03, p_est + g.get("ajuste", 0.0)))
    sigma = g.get("sigma", CAL_SIGMA0)
    roi_cal = (1.0 - q_push) * (p_cal * O - 1.0)
    b = O - 1.0
    if roi_cal <= 0 or b <= 0:
        return p_cal, roi_cal, 0.0, n, 0.0
    edge = p_cal * O - 1.0
    sigma_e = O * sigma
    mult = (edge ** 2) / (edge ** 2 + sigma_e ** 2)           # Baker y McHale: encoger según la duda
    f_full = edge / b
    stake = max(0.0, min(f_full * mult * factor_nucleo, MAX_STAKE_PCT))
    return p_cal, roi_cal, stake, n, mult


# ---------------- V3.9.2: confianza única por muestra y Kelly guía mientras se calibra ----------------

def confianza_calibracion(sport: str, fam: str) -> tuple[float, int]:
    """V3.9.2: un solo número de confianza (0 a 1) según cuántas señales en vivo cerró el grupo
    deporte|mercado. Es el mismo peso con el que la calibración corrige la probabilidad:
    n / (n + CAL_PRIOR_N). Con 0 señales vale 0; con 20 vale 33%; con 40 vale 50%; con 120, 75%.
    Se muestra igual en la alerta, en la voz y en el reporte."""
    n = float(calibracion_vivo().get(grupo_de(sport, fam), {}).get("n", 0) or 0)
    return n / (n + CAL_PRIOR_N), int(round(n))


def kelly_para_monto(sport: str, fam: str, kelly_guia: float, kelly_cal: float):
    """V3.9.2 (mejora 1): mientras el grupo no completa CAL_VIVO_MIN confirmaciones en vivo, el monto sale
    del Kelly guía (0.25x con todos sus ajustes). Después, mezcla guía y calibrado según la confianza:
    cuanto más muestra, más pesa el calibrado. Devuelve (pct, modo, confianza, n_vivo)."""
    conf, n = confianza_calibracion(sport, fam)
    if KELLY_NUCLEO:
        return kelly_guia, "Kelly del núcleo", conf, n          # V3.9.9: el núcleo manda en dinero real
    if not KELLY_CALIBRADO or n < CAL_VIVO_MIN:
        return kelly_guia, "Kelly guía", conf, n
    return (1.0 - conf) * kelly_guia + conf * kelly_cal, "mezcla guía + calibrado", conf, n


def texto_confianza(conf: float, n: int) -> str:
    """Mismo texto en alertas, voz y reporte."""
    estado = "en calibración" if n < CAL_VIVO_MIN else "calibrado activo"
    return f"confianza {conf:.0%} ({n}/{CAL_VIVO_MIN} en vivo · {estado})"


# ---------------- Bankroll real y freno del 10% ----------------

def curva_bankroll():
    # V3.9.9: incluye las combinadas y el flujo que llegaron a invertirse
    br = pico = BANKROLL_USD
    for _, _, neto, _ in _historial_dinero():
        br += neto
        pico = max(pico, br)
    dd = (pico - br) / pico if pico > 0 else 0.0
    return br, pico, dd


def bankroll_actual() -> float:
    return max(0.0, curva_bankroll()[0])


def freno_factor() -> float:
    return FRENO_FACTOR if meta_get("freno") == "on" else 1.0


def revisar_freno():
    br, pico, dd = curva_bankroll()
    estado = meta_get("freno", "off")
    base = float(meta_get("freno_dd_aprobado", "0") or 0)
    if estado != "on" and dd >= base + FRENO_DD:
        meta_set("freno", "on")
        send_telegram(
            f"🛑 <b>Freno del radar activado</b>\n• Bankroll ${br:,.2f} · punto más alto ${pico:,.2f} · caída {dd:.1%}\n"
            f"• Los montos sugeridos bajan a la mitad. Para volver al ritmo normal responde /aprobar."
        )
    if dd == 0 and base > 0:
        meta_set("freno_dd_aprobado", "0")


# ---------------- Etiqueta (con piso por grupo y calibración) ----------------

# ---------------- V3.9.3: reglas del perfil de inversión (análisis del Registro, 7 dic) ----------------
ROI_TRAMPA_MIN = float(os.getenv("ROI_TRAMPA_MIN", "0.05"))        # 5%+: zona de error de medición (10-28 en vivo)
H2H_MAX_DEC = float(os.getenv("H2H_MAX_DEC", "2.5"))                # moneyline con inversión estrictamente < +150
SPREAD_DOG_COSECHA = os.getenv("SPREAD_DOG_COSECHA", "false").lower() == "true"
SPREAD_MAX_COSECHA = float(os.getenv("SPREAD_MAX_COSECHA", "10"))   # spreads de 10+ puntos → observación
MOTIVO_TRAMPA = "ventaja de 5%+ (zona de error de medición: va 10-28 en vivo) · se mide el lado contrario en sombra"


def bloqueo_perfil(fam: str, O: float, roi: float, linea, sin_trampa: bool = False) -> str | None:
    """V3.9.3: reglas fijas que mandan una señal a 🔍 aunque tenga ventaja. Devuelve el motivo o None.
    V3.9.9: sin_trampa=True deja pasar el 5%+ (NCAAB|H2H con precio afilado y fresco)."""
    if roi >= ROI_TRAMPA_MIN and not sin_trampa:
        return MOTIVO_TRAMPA
    if fam == "h2h" and O >= H2H_MAX_DEC - 1e-9:
        return "moneyline de +150 o más (va 7-17 en vivo): solo observación"
    if fam == "spreads" and linea is not None:
        try:
            pt = float(linea)
        except (TypeError, ValueError):
            pt = None
        if pt is not None and pt > 0 and not SPREAD_DOG_COSECHA:
            return "spread underdog (+) (va 23-29 en vivo): observación hasta que el CLV lo confirme"
        if pt is not None and abs(pt) >= SPREAD_MAX_COSECHA:
            return f"spread de {SPREAD_MAX_COSECHA:g}+ puntos (va 10-16 en vivo): observación hasta que el CLV lo confirme"
    return None


def es_nucleo(sport: str, fam: str) -> bool:
    """V3.9.9.4: NCAAB|TOTALS y NCAAB|H2H conservan sus reglas de entrada aunque ya no sean Pilares Base."""
    return bool(sport) and grupo_de(sport, fam).upper() in (PILARES | NUCLEO_GRUPOS)


def es_pilar(sport: str, fam: str) -> bool:
    """V3.9.9: NCAAB|TOTALS y NCAAB|H2H son Pilares Base: nunca bajan a 🔍 por varianza corta."""
    return bool(sport) and grupo_de(sport, fam).upper() in PILARES


def es_h2h_libre(sport, fam, O, roi, source, alt_delta, edad) -> bool:
    """V3.9.9 (idea de Sandy): NCAAB|H2H se evalúa en todo su rango por calidad de precio: fuente afilada directa
    (Pinnacle o Multi-Sharp, no consenso ni línea proyectada) y cuota de Hard Rock fresca."""
    return (H2H_LIBRE_ON and sport == "basketball_ncaab" and fam == "h2h" and (alt_delta or 0) == 0
            and (str(source).startswith("Pinnacle") or str(source).startswith("Multi-Sharp"))
            and edad is not None and edad <= H2H_FRESCURA_SEG and roi < H2H_LIBRE_ROI_MAX)


def decidir_etiqueta(mkey, fam, O, roi, source, alt_delta, categoria, sport="", roi_cal=None, linea=None, edad=None,
                     gate_vertical=True):
    if is_period_market(mkey) or fam not in ("spreads", "totals", "h2h"):
        return ETQ_CALIB, "mercado de periodo"
    if SHARPS_DIV_TXT in str(source):
        return ETQ_CALIB, f"{SHARPS_DIV_TXT}: Pinnacle y Circa discrepan más de {SHARPS_DIV_MAX:.0%} (V4.5)"
    h2h_libre = es_h2h_libre(sport, fam, O, roi, source, alt_delta, edad)
    motivo_perfil = bloqueo_perfil(fam, O, roi, linea, sin_trampa=h2h_libre)
    if motivo_perfil:
        return ETQ_CALIB, motivo_perfil
    # V3.9.9.2: con la 📐 Compuerta Alt-Line abierta, el tope de Δ sube a ALT_MAX_COMPUERTA (2.5 pts)
    alt_max = ALT_MAX_COMPUERTA if compuerta_alt_abierta() else ALT_MAX_COSECHA
    if alt_delta > 0 and not (ALT_COSECHA_ON and sport == "basketball_ncaab" and fam in ("totals", "spreads")
                              and alt_delta <= alt_max):
        return ETQ_CALIB, "línea alternativa (proyectada)"
    if es_spread_grande(fam, linea, source):
        return ETQ_CALIB, MOTIVO_SPREAD20
    if fam == "h2h" and O < COSECHA_H2H_MIN_DEC:
        return ETQ_CALIB, "moneyline más cargado que -110"
    piso = COSECHA_ROI_MIN + (piso_offset(sport, fam) if sport else 0.0)
    # V3.9.3: el 5%+ ya no entra ni con Pinnacle exacta (bloqueo_perfil lo manda a 🔍)
    techo_roi = H2H_LIBRE_ROI_MAX if h2h_libre else min(COSECHA_ROI_MAX, ROI_TRAMPA_MIN)
    if not (piso <= roi < techo_roi):
        return ETQ_CALIB, f"ventaja fuera del rango {piso:.1%}–{techo_roi - 0.001:.1%}"
    # V3.9.9: en los Pilares manda el ROI del núcleo (estiman casi exacto); la calibración no recorta la entrada
    if roi_cal is not None and roi_cal < piso and not (NUCLEO_MANDA_ENTRADA and es_nucleo(sport, fam)):
        return ETQ_CALIB, f"la calibración baja la ventaja a {roi_cal:+.1%}"
    if categoria_estado(categoria) == "calibracion" and not es_nucleo(sport, fam):
        return ETQ_CALIB, f"categoría {categoria} en invernal"
    if sport and RM360_ON:
        if meta_get(f"madurez|{grupo_de(sport, fam)}") == "LABORATORIO":
            return ETQ_CALIB, f"vertical {grupo_de(sport, fam)} en 🔍 por decisión de Sandy (/laboratorio)"
        if gate_vertical and madurez_de(sport, fam) != "COSECHA":
            return ETQ_CALIB, (f"vertical {grupo_de(sport, fam)} en 🔍 · Regla Maestra 360°: "
                               f"{rm360_progreso_txt('VERT|' + grupo_de(sport, fam))}")
    elif sport and MOTOR_V4:
        if meta_get(f"madurez|{grupo_de(sport, fam)}") == "LABORATORIO":
            return ETQ_CALIB, f"vertical {grupo_de(sport, fam)} en 🔍 por decisión de Sandy (/laboratorio)"
    elif sport and madurez_de(sport, fam) != "COSECHA":
        return ETQ_CALIB, f"vertical {grupo_de(sport, fam)} en ❄️ invernal (mapa de madurez)"
    if alt_delta > 0:
        return ETQ_COSECHA, (MOTIVO_ALT_COMPUERTA if compuerta_alt_abierta() else MOTIVO_ALT39)
    if h2h_libre and roi >= ROI_TRAMPA_MIN:
        return ETQ_COSECHA, "NCAAB|H2H 5%+ con precio afilado y fresco (V3.9.9)"
    return ETQ_COSECHA, "cumple todas las condiciones"


def stake_usd_calibrado(tier_code, used_tier_pct, kelly_pct, cosecha: bool = False):
    techo = TIER_STAKE_PCT.get(tier_code, 0.01)
    br = bankroll_actual()
    libre = max(0.0, MAX_EVENT_PCT - used_tier_pct)
    pct = max(0.0, min(techo, kelly_pct * freno_factor(), libre))
    if cosecha and br > 0:
        # V3.8.1: una 💵 siempre se puede jugar. El Kelly manda cuando pide más;
        # si pide menos que el mínimo de la casa, se juega el mínimo (dentro del tope del partido).
        pct_min = MIN_INVERSION_USD / br
        if pct < pct_min and libre >= pct_min - 1e-12:
            pct = pct_min
    if br <= 0:
        return 0.0, 0.0
    # V3.9.3: tope firme. Se redondea hacia abajo al centavo para no pasar nunca el 3% del partido
    usd = math.floor(br * pct * 100 + 1e-6) / 100
    return usd, usd / br


# ---------------- V3.9.9: Motor de Capital · Escudo de Ganancias (ideas de Sandy) ----------------

def factor_cuota(O: float) -> float:
    """Más fracción en cuotas de alta probabilidad; menos en underdogs, donde el pago ya multiplica."""
    if O < 2.0:
        return 1.0
    return 0.85 if O < 2.5 else 0.70


ESCUDO_CACHE = {"ts": -1e9, "v": (0, ESCUDO_TECHOS[0], "inicio")}


def _historial_dinero():
    """Todas las entradas con dinero real ya cerradas (señales, combinadas y flujo), en orden de liquidación."""
    filas = []
    try:
        for r in v36_rows("""SELECT settled_utc, created_utc, resultado, neto_usd, COALESCE(clv_pct, clv_novig_pct) AS clv
                             FROM signals WHERE etiqueta = ? AND COALESCE(stake_usd, 0) > 0
                             AND resultado IN ('GANADA','PERDIDA','PUSH')""", (ETQ_COSECHA,)):
            filas.append((r["settled_utc"] or r["created_utc"] or "", r["resultado"], float(r["neto_usd"] or 0), r["clv"]))
    except Exception:
        pass
    for tabla in ("combinadas", "flujo", "sombra"):  # (V4.5: CAPITAL_REAL_DESDE filtra al final)          # V4.3: el 🪞 ESPEJO con dinero real vive en sombra
        try:
            for r in v36_rows(f"""SELECT settled_utc, created_utc, resultado, neto_usd, clv_pct AS clv FROM {tabla}
                                  WHERE COALESCE(stake_usd, 0) > 0 AND resultado IN ('GANADA','PERDIDA','PUSH')"""):
                filas.append((r["settled_utc"] or r["created_utc"] or "", r["resultado"], float(r["neto_usd"] or 0), r["clv"]))
        except Exception:
            pass
    if CAPITAL_REAL_DESDE:
        filas = [f for f in filas if str(f[0]) >= CAPITAL_REAL_DESDE]   # V4.5: solo el dinero real
    return sorted(filas, key=lambda x: x[0])


def escudo_estado(force: bool = False):
    """Escudo de Ganancias con pico máximo (High-Water Mark). Se recalcula desde el disco, sin estado aparte:
    · Expansión: 2 aciertos seguidos con CLV positivo, o 5 de las últimas 7 → sube un escalón (1% → 2.5% → 5%).
    · Contracción: 1 fallo baja un escalón; 2 fallos seguidos o 5% bajo el pico → piso protegido.
    Devuelve (escalón, techo, motivo)."""
    if not force and time.monotonic() - ESCUDO_CACHE["ts"] < 120:
        return ESCUDO_CACHE["v"]
    nivel, motivo = 0, "inicio"
    br = pico = BANKROLL_USD
    fallos = aciertos_clv = 0
    ultimas = []
    for _, res, neto, clv in _historial_dinero():
        br += neto
        pico = max(pico, br)
        if res == "PUSH":
            continue
        ultimas = (ultimas + [res == "GANADA"])[-7:]
        if res == "PERDIDA":
            fallos += 1
            aciertos_clv = 0
            if fallos >= 2:
                nivel, motivo = 0, "2 fallos seguidos → piso protegido"
            else:
                nivel, motivo = max(0, nivel - 1), "1 fallo → baja un escalón"
        else:
            fallos = 0
            aciertos_clv = aciertos_clv + 1 if (clv is not None and float(clv) > 0) else 0
            if aciertos_clv >= 2 or (len(ultimas) == 7 and sum(ultimas) >= 5):
                if nivel < len(ESCUDO_TECHOS) - 1:
                    nivel, motivo = nivel + 1, "tracción confirmada → sube un escalón"
                aciertos_clv = 0
        if pico > 0 and (pico - br) / pico >= ESCUDO_RETROCESO:
            nivel, motivo = 0, f"retroceso de {(pico - br) / pico:.1%} desde el pico ${pico:,.2f} → piso protegido"
    v = (nivel, ESCUDO_TECHOS[min(nivel, len(ESCUDO_TECHOS) - 1)], motivo)
    ESCUDO_CACHE.update(ts=time.monotonic(), v=v)
    return v


def texto_escudo() -> str:
    n, techo, motivo = escudo_estado()
    return f"🛡️ Escudo: techo {techo:.1%} (escalón {n + 1}/{len(ESCUDO_TECHOS)} · {motivo})"


def motor_capital(tier_code, used_tier_pct, kelly_pct, O, cosecha: bool = False, f_v4=None, motivo_v4=None):
    """V3.9.9: devuelve (usd, pct, entrada_plana, motivo_para_laboratorio).
    · El Kelly del núcleo, ajustado por cuota, propone el monto; el Escudo pone el techo; el tope del partido manda.
    · Mientras el bankroll es chico (< PISO_PLANO_HASTA): Kelly ≥ $0.50 → $1.00 plano (MICRO); por debajo → 🔍."""
    if not ESCUDO_ON:
        usd, pct = stake_usd_calibrado(tier_code, used_tier_pct, kelly_pct, cosecha=cosecha)
        return usd, pct, False, None
    br = bankroll_actual()
    if br <= 0:
        return 0.0, 0.0, False, None
    libre = max(0.0, MAX_EVENT_PCT - used_tier_pct)
    k = max(0.0, kelly_pct) * factor_cuota(O) * freno_factor()
    if cosecha and MOTOR_V4:
        # V4.0: Medio Kelly Dinámico sobre el bankroll vivo. Sin f_v4 (combinadas, flujo): medio Kelly desde su 0.25x
        if f_v4 is None:
            f_v4 = max(0.0, kelly_pct) * (V4_FRACCION_KELLY / 0.25) * freno_factor()
        f = min(V4_TECHO_POS, max(0.0, f_v4))
        if bajo_el_pico():
            f = min(f, ESCUDO_PISO_PCT)        # V4.2: debajo del pico el tamaño obedece al Escudo
        if f <= 0:
            return 0.0, 0.0, False, (motivo_v4 or "🧮 Motor V4: sin ventaja para invertir")
        if br * f < PISO_PLANO_KELLY_USD - 1e-9:
            return 0.0, 0.0, False, (f"🧮 Motor V4: medio Kelly ${br * f:,.2f} por debajo del piso de entrada "
                                     f"${PISO_PLANO_KELLY_USD:,.2f}")
        paso = MONTO_ESCALON_USD if MONTO_ESCALON_USD > 0 else 0.01
        usd = max(PISO_PLANO_USD, math.floor(br * f / paso + 1e-9) * paso)
        usd_libre = math.floor(br * libre * 100 + 1e-6) / 100
        if usd > usd_libre + 1e-9:
            usd = math.floor(usd_libre / paso + 1e-9) * paso
            if usd < PISO_PLANO_USD - 1e-9:
                return 0.0, 0.0, False, (f"tope del {MAX_EVENT_PCT:.0%} del partido alcanzado "
                                         f"(ya invertido {used_tier_pct:.2%} del bankroll)")
        expuesto = exposicion_abierta_usd()
        if expuesto + usd > br * EXPOSICION_MAX_PCT + 1e-9:
            return 0.0, 0.0, False, (f"tope de exposición simultánea del {EXPOSICION_MAX_PCT:.0%} alcanzado "
                                     f"(${expuesto:,.2f} ya en juego de ${br * EXPOSICION_MAX_PCT:,.2f})")
        usd = round(usd, 2)
        return usd, usd / br, usd <= PISO_PLANO_USD + 1e-9, None
    if cosecha and STAKE_FIJO_ON:
        # V3.9.9.3: 🌱 Rotación Estacional · stake fijo del 5% · Kelly ≥ $0.50 sigue siendo la puerta de entrada
        if br * k < PISO_PLANO_KELLY_USD - 1e-9:
            return 0.0, 0.0, False, (f"Kelly del núcleo ${br * k:,.2f} por debajo del piso de entrada "
                                     f"${PISO_PLANO_KELLY_USD:,.2f}")
        usd = monto_stake_fijo(br, libre)
        if usd <= 0:
            return 0.0, 0.0, False, (f"tope del {MAX_EVENT_PCT:.0%} del partido alcanzado "
                                     f"(ya invertido {used_tier_pct:.2%} del bankroll)")
        expuesto = exposicion_abierta_usd()
        if expuesto + usd > br * EXPOSICION_MAX_PCT + 1e-9:
            return 0.0, 0.0, False, (f"tope de exposición simultánea del {EXPOSICION_MAX_PCT:.0%} alcanzado "
                                     f"(${expuesto:,.2f} ya en juego de ${br * EXPOSICION_MAX_PCT:,.2f})")
        return usd, usd / br, False, None
    if cosecha and br < PISO_PLANO_HASTA:
        if br * k < PISO_PLANO_KELLY_USD - 1e-9:
            return 0.0, 0.0, False, (f"Kelly del núcleo ${br * k:,.2f} por debajo del piso de entrada "
                                     f"${PISO_PLANO_KELLY_USD:,.2f}")
        if KELLY_PROPORCIONAL:
            # V3.9.9.2: Kelly del núcleo como motor oficial · techo del Escudo · tope del partido ·
            # escalones de $0.25 · piso coherente de $1.00 (todas las 💵 entran con peso proporcional real)
            usd = monto_kelly_nucleo(br, k, libre)
            if usd <= 0:
                return 0.0, 0.0, False, (f"tope del {MAX_EVENT_PCT:.0%} del partido alcanzado "
                                         f"(ya invertido {used_tier_pct:.2%} del bankroll)")
            return usd, usd / br, usd <= PISO_PLANO_USD + 1e-9, None
        pct = PISO_PLANO_USD / br
        if pct > libre + 1e-12:
            return 0.0, 0.0, False, (f"tope del {MAX_EVENT_PCT:.0%} del partido alcanzado "
                                     f"(ya invertido {used_tier_pct:.2%} del bankroll)")
        return PISO_PLANO_USD, pct, True, None
    techo = escudo_estado()[1]
    pct = max(0.0, min(techo, k, libre))
    if cosecha:
        pct_min = MIN_INVERSION_USD / br
        if pct < pct_min and libre >= pct_min - 1e-12:
            pct = pct_min
    usd = math.floor(br * pct * 100 + 1e-6) / 100
    return usd, usd / br, False, None


# ---------------- V4.0 · 🧮 Motor de crecimiento compuesto (ideas de Sandy) ----------------

def _v4_betacf(a: float, b: float, x: float) -> float:
    """Fracción continua de la beta incompleta (Numerical Recipes), sin librerías externas."""
    fpmin = 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > fpmin else fpmin)
    h = d
    for m in range(1, 300):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > fpmin else fpmin)
        c = 1.0 + aa / c
        c = c if abs(c) > fpmin else fpmin
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > fpmin else fpmin)
        c = 1.0 + aa / c
        c = c if abs(c) > fpmin else fpmin
        de = d * c
        h *= de
        if abs(de - 1.0) < 3e-12:
            break
    return h


def _v4_ibeta(a: float, b: float, x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _v4_betacf(a, b, x) / a
    return 1.0 - bt * _v4_betacf(b, a, 1.0 - x) / b


def beta_cuantil(a: float, b: float, q: float) -> float:
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2.0
        if _v4_ibeta(a, b, mid) < q:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


V4_CACHE = {"ts": -1e9, "reg": {}}


def v4_regimenes(force: bool = False) -> dict:
    """V4.0: por vertical (liga|mercado) → (a, b, n, percentil, clv_medio). Beta con olvido exponencial γ:
    la cerrada más reciente pesa 1, la anterior γ, la siguiente γ², … Cuenta 💵 y 🔍 (todo lo medido en el disco)."""
    if not force and time.monotonic() - V4_CACHE["ts"] < 300:
        return V4_CACHE["reg"]
    reg = {}
    try:
        filas = v36_rows("SELECT deporte, market_fam, resultado, COALESCE(clv_pct, clv_novig_pct) AS clv FROM signals "
                         "WHERE resultado IN ('GANADA','PERDIDA') ORDER BY commence_utc")
    except Exception as e:
        print(f"[V4] {type(e).__name__}: {e}")
        filas = []
    grupos = {}
    for r in filas:
        if r["market_fam"] in ("spreads", "totals", "h2h"):
            grupos.setdefault(grupo_de(r["deporte"], r["market_fam"]), []).append(r)
    for g, fs in grupos.items():
        n = len(fs)
        a, b = V4_PRIOR_A, V4_PRIOR_B
        for i, r in enumerate(fs):
            w = V4_GAMMA ** (n - 1 - i)
            if r["resultado"] == "GANADA":
                a += w
            else:
                b += w
        clvs = [float(r["clv"]) for r in fs if r["clv"] is not None]
        reg[g] = (a, b, n, beta_cuantil(a, b, V4_PERCENTIL), statistics.mean(clvs) if clvs else None)
    V4_CACHE.update(ts=time.monotonic(), reg=reg)
    return reg


def v4_regimen(sport: str, fam: str):
    g = grupo_de(sport, fam)
    return g, v4_regimenes().get(g, (V4_PRIOR_A, V4_PRIOR_B, 0, beta_cuantil(V4_PRIOR_A, V4_PRIOR_B, V4_PERCENTIL), None))


def v4_s_v(sport: str, fam: str, O: float) -> tuple[float, str]:
    """s_v ∈ [0, 1]: 0 si el percentil de la vertical no supera el equilibrio de esta posición (1 / cuota)."""
    g, (a, b, n, pq, _) = v4_regimen(sport, fam)
    equilibrio = 1.0 / O
    margen = pq - equilibrio
    if margen <= 0:
        return 0.0, (f"🧮 Régimen Bayesiano: {g} hiberna · percentil {V4_PERCENTIL:.0%} {pq:.1%} ≤ equilibrio "
                     f"{equilibrio:.1%} (n={n}, γ={V4_GAMMA:g})")
    sv = min(1.0, margen / V4_SV_ESCALA) if V4_SV_ESCALA > 0 else 1.0
    return sv, f"🧮 Régimen Bayesiano: {g} en primavera · percentil {V4_PERCENTIL:.0%} {pq:.1%} > equilibrio {equilibrio:.1%} · s_v {sv:.2f}"


def v4_fraccion(sport: str, fam: str, p_sharp_now: float, p_modelo: float, O: float, q_push: float):
    """f_i = min(0.05, 0.50 · s_v · f_kelly) con p anclada a la referencia afilada del momento.
    Devuelve (f, texto_para_la_alerta, motivo_si_es_cero)."""
    g, (a, b, n, pq, clv_v) = v4_regimen(sport, fam)
    tope_clv = min(V4_CLV_CAP_MAX, max(0.0, clv_v or 0.0) * p_sharp_now)
    ajuste = min(max(V4_LAMBDA * (p_modelo - p_sharp_now), 0.0), tope_clv)
    p = min(0.99, p_sharp_now + ajuste)
    bpay = O - 1.0
    edge = (1.0 - q_push) * (p * O - 1.0)
    f_kelly = max(0.0, edge / bpay) if bpay > 0 else 0.0
    sv, txt_sv = v4_s_v(sport, fam, O)
    f = min(V4_TECHO_POS, V4_FRACCION_KELLY * sv * f_kelly * freno_factor())
    texto = (f"🧮 Motor V4: p afilada {p_sharp_now:.1%} + ajuste {ajuste * 100:+.2f} pts (tope CLV {tope_clv * 100:.2f}) "
             f"= {p:.1%} · Kelly completo {f_kelly:.2%} · s_v {sv:.2f} · ½ Kelly → {f:.2%} del bankroll vivo")
    motivo = None
    if f <= 0:
        motivo = txt_sv if sv <= 0 else "🧮 Motor V4: sin ventaja con la probabilidad anclada al precio afilado"
    return f, texto, motivo


def v4_revisar_verticales() -> list:
    """V4.0: anota en /var/data/v2 qué verticales están en primavera o hibernando (referencia: cuota -110)."""
    cambios = []
    O_ref = 1.0 + 100.0 / 110.0
    for g, (a, b, n, pq, _) in sorted(v4_regimenes(force=True).items()):
        nuevo = "COSECHA" if pq > 1.0 / O_ref else "HIBERNA"
        viejo = meta_get(f"v4_estado|{g}")
        if viejo != nuevo:
            meta_set(f"v4_estado|{g}", nuevo)
            if viejo:
                cambios.append(f"🌾 <b>{esc(g)}</b> vuelve a su primavera (percentil {V4_PERCENTIL:.0%} {pq:.1%})" if nuevo == "COSECHA"
                               else f"🔍 <b>{esc(g)}</b> hiberna en el disco (percentil {V4_PERCENTIL:.0%} {pq:.1%} ≤ "
                                    f"equilibrio {1.0 / O_ref:.1%})")
    return cambios


def v4_lineas() -> list:
    L = []
    for g, (a, b, n, pq, clv) in sorted(v4_regimenes().items(), key=lambda x: -x[1][2]):
        media = a / (a + b)
        icono = "💵" if pq > 1.0 / (1.0 + 100.0 / 110.0) else "🔍"
        L.append(f"{icono} <b>{esc(g)}</b> · n {n} · acierto estimado {media:.1%} · percentil {V4_PERCENTIL:.0%} {pq:.1%} "
                 f"vs equilibrio -110 52.4%" + (f" · CLV {clv * 100:+.2f}%" if clv is not None else ""))
    return L


def monto_stake_fijo(br: float, libre: float) -> float:
    """V3.9.9.3: 5% del bankroll actual en escalones de $0.25 (piso $1.00), dentro del tope del partido.
    El freno del radar (caída de 10%) sigue bajando el monto a la mitad hasta que Sandy responda /aprobar."""
    paso = MONTO_ESCALON_USD if MONTO_ESCALON_USD > 0 else 0.01
    pct = min(STAKE_FIJO_PCT * freno_factor(), escudo_estado()[1])
    usd = max(PISO_PLANO_USD, math.floor(br * pct / paso + 1e-9) * paso)
    usd_libre = math.floor(br * libre * 100 + 1e-6) / 100
    if usd > usd_libre + 1e-9:
        usd = math.floor(usd_libre / paso + 1e-9) * paso
        if usd < PISO_PLANO_USD - 1e-9:
            return 0.0
    return round(usd, 2)


def exposicion_abierta_usd() -> float:
    """V3.9.9.3: dinero real en jugadas 💵 todavía abiertas (señales, combinadas y flujo)."""
    total = 0.0
    try:
        r = v36_rows("SELECT COALESCE(SUM(stake_usd), 0) AS t FROM signals WHERE etiqueta = ? AND resultado IS NULL "
                     "AND COALESCE(stake_usd, 0) > 0", (ETQ_COSECHA,))
        total += float(r[0]["t"] or 0) if r else 0.0
    except Exception as e:
        print(f"[EXPOSICIÓN] {type(e).__name__}: {e}")
    for tabla in ("combinadas", "flujo", "sombra"):
        try:
            r = v36_rows(f"SELECT COALESCE(SUM(stake_usd), 0) AS t FROM {tabla} WHERE resultado IS NULL "
                         "AND COALESCE(stake_usd, 0) > 0")
            total += float(r[0]["t"] or 0) if r else 0.0
        except Exception:
            pass
    return total


def monto_kelly_nucleo(br: float, k: float, libre: float) -> float:
    """V3.9.9.2 (decisión de Sandy): monto en dólares = Kelly del núcleo dentro del techo del Escudo,
    redondeado hacia abajo en escalones de MONTO_ESCALON_USD, nunca por debajo del piso de $1.00
    y nunca por encima del tope del partido. Devuelve 0.0 si ni el piso cabe en el tope del partido."""
    techo = escudo_estado()[1]
    usd_kelly = br * max(0.0, min(k, techo))
    paso = MONTO_ESCALON_USD if MONTO_ESCALON_USD > 0 else 0.01
    usd = math.floor(usd_kelly / paso + 1e-9) * paso
    usd = max(PISO_PLANO_USD, usd)
    usd_libre = math.floor(br * libre * 100 + 1e-6) / 100
    if usd > usd_libre + 1e-9:
        usd = math.floor(usd_libre / paso + 1e-9) * paso
        if usd < PISO_PLANO_USD - 1e-9:
            return 0.0
    return round(usd, 2)


# ---------------- V4.0 ÉLITE · 🪜 Escalera Firme de Cosecha Validada (decisión de Sandy, 12 dic) ----------------

def escalera_monto(nivel: str) -> float:
    """Monto del escalón, proporcional a ESCALERA_BANKROLL / 1000 ($1,000 → 50/75/100 · escudo 25).
    V4.5 (decisión de Sandy, 19 dic): arranca con $1,000 → $25 · $50 · $75 · $100 (2.5% · 5% · 7.5% · 10% del bankroll
    vivo), en dólares enteros y nunca menos de $25. El escalón lo decide el propio ecosistema: Escudo $25 hasta el
    primer acierto en vivo del patrón, $50 después, y $75 / $100 con ⚡ Doble Alineación según el margen de CLV de
    cierre del carril y la ventaja de la señal (techo TECHO_DA solo para $75 y $100). Crece sola con el bankroll."""
    if UNIDAD_V45_ON:
        pct = dict(zip(("escudo", "n1", "n2", "n3"), UNIDAD_PCTS)).get(nivel, UNIDAD_PCTS[0])
        return float(max(UNIDAD_MIN_USD, math.floor(bankroll_actual() * pct + 1e-9)))
    return round(ESCALERA_USD[nivel] * ESCALERA_BANKROLL / ESCALERA_BASE, 2)


def bajo_el_pico() -> bool:
    """V4.2 (jerarquía del Escudo): True mientras el bankroll esté debajo de su pico máximo."""
    try:
        return curva_bankroll()[2] > ESCUDO_TOLERANCIA + 1e-9
    except Exception:
        return False


def monto_tope_escudo(br: float) -> float:
    """Tope protegido en escalones de MONTO_ESCALON_USD: ESCUDO_PISO_PCT del bankroll vivo."""
    paso = MONTO_ESCALON_USD if MONTO_ESCALON_USD > 0 else 0.01
    return round(math.floor(br * ESCUDO_PISO_PCT / paso + 1e-9) * paso, 2)


def escalera_escudo() -> tuple[bool, int]:
    """2 fallos seguidos en 💵 Cosecha con dinero real → Escudo; 1 acierto lo levanta. Se lee del disco (sin estado aparte)."""
    seguidos = 0
    try:
        filas = v36_rows("SELECT resultado FROM signals WHERE etiqueta = ? AND COALESCE(stake_usd, 0) > 0 "
                         "AND resultado IN ('GANADA','PERDIDA') AND COALESCE(settled_utc, created_utc) >= ? "
                         "ORDER BY COALESCE(settled_utc, created_utc)", (ETQ_COSECHA, CAPITAL_REAL_DESDE))
        for r in filas:
            seguidos = seguidos + 1 if r["resultado"] == "PERDIDA" else 0
    except Exception as e:
        print(f"[ESCALERA] escudo: {type(e).__name__}: {e}")
    return seguidos >= ESCALERA_FALLOS, seguidos


def escalera_nivel(roi_cal, llave_ok: bool = False, llave_alta: bool = False, colchon: bool = False) -> str:
    """Nivel 3: ROI calibrado 4.2%–4.9% + Doble Llave alta + colchón de Capa A.
    Nivel 2: ROI calibrado 3.5%+ + Doble Llave media o alta. Todo lo demás de Cosecha Validada: Nivel 1."""
    rc = float(roi_cal or 0.0)
    if ESCALERA_ROI_N3 <= rc < ESCALERA_ROI_TECHO and llave_alta and colchon:
        return "n3"
    if rc >= ESCALERA_ROI_N2 and llave_ok:
        return "n2"
    return "n1"


def motor_escalera(used_tier_pct: float, nivel: str = "n1", ya_invertido_usd: float = 0.0, da: bool = False):
    """Devuelve (usd, pct, nivel_final, motivo_para_laboratorio). Piso firme: ningún Kelly recorta el monto.
    Respeta el tope por partido (MAX_EVENT_PCT) y la exposición simultánea (EXPOSICION_MAX_PCT).
    ya_invertido_usd: lo que esta misma señal ya tiene (para la subida de la Llave 2).
    V4.4: da=True (⚡ Doble Alineación) permite escalar también bajo el pico; $75 y $100 usan el techo TECHO_DA.
    Con PISO_VALIDADA el piso de $25 manda sobre el tope del 2.5% bajo el pico."""
    br = bankroll_actual()
    if br <= 0:
        return 0.0, 0.0, nivel, "bankroll en cero"
    da_activa = bool(da and ESCALERA_V44_ON)
    if (escalera_escudo()[0] or bajo_el_pico()) and not da_activa:
        nivel = "escudo"                    # V4.2: debajo del pico, la Escalera obedece al Escudo
    usd = escalera_monto(nivel)
    if bajo_el_pico() and not PISO_VALIDADA_ON:
        usd = min(usd, monto_tope_escudo(br))
        if usd < PISO_PLANO_USD - 1e-9:
            return 0.0, 0.0, nivel, f"🛡️ Escudo: el tope protegido (${monto_tope_escudo(br):,.2f}) no llega al piso de ${PISO_PLANO_USD:,.2f}"
    tope_partido = MAX_EVENT_PCT
    if da_activa and nivel in ("n2", "n3"):
        if usd > br * TECHO_DA + 0.005:
            return 0.0, 0.0, nivel, (f"⚡ techo de Doble Alineación {TECHO_DA:.1%} (${br * TECHO_DA:,.2f}) "
                                     f"no alcanza ${usd:,.2f}")
        tope_partido = max(MAX_EVENT_PCT, TECHO_DA)
    libre_usd = br * (tope_partido - used_tier_pct) + ya_invertido_usd
    if usd > libre_usd + 0.005:
        return 0.0, 0.0, nivel, (f"tope del {MAX_EVENT_PCT:.0%} del partido alcanzado "
                                 f"(ya invertido {used_tier_pct:.2%} del bankroll)")
    expuesto = max(0.0, exposicion_abierta_usd() - ya_invertido_usd)
    if expuesto + usd > br * EXPOSICION_MAX_PCT + 0.005:
        return 0.0, 0.0, nivel, (f"tope de exposición simultánea del {EXPOSICION_MAX_PCT:.0%} alcanzado "
                                 f"(${expuesto:,.2f} ya en juego de ${br * EXPOSICION_MAX_PCT:,.2f})")
    return usd, usd / br, nivel, None


# ---------------- V4.4 ÉLITE · ⚡ Doble Alineación y escalera de capital (decisiones de Sandy, 17 dic) ----------------

def doble_alineacion(patron: str):
    """⚡ Doble Alineación (base permanente del ecosistema): las últimas RM360_N cerradas del carril con CLV medido
    tienen CLV positivo al inicio (ventaja de entrada contra el precio afilado desde que nace la alerta) y CLV
    positivo al cierre. Devuelve (sí/no, CLV de cierre promedio, ventaja de entrada promedio, filas usadas)."""
    if not patron:
        return False, None, None, []
    try:
        ult = _rm360_medidas(_rm360_filas(patron))[-RM360_N:]
    except Exception as e:
        print(f"[DOBLE] {patron}: {type(e).__name__}: {e}")
        return False, None, None, []
    if len(ult) < RM360_N:
        return False, None, None, ult
    clvs = [float(f["clv"]) for f in ult]
    rois = [f.get("roi") for f in ult]
    ok = all(c > 0 for c in clvs) and all(r is not None and float(r) > 0 for r in rois)
    if DA_SOLO_CIERRE:
        ok = all(c > 0 for c in clvs)           # V4.5: la ventaja de entrada informa, el CLV de cierre decide
    m_clv = statistics.mean(clvs)
    m_roi = statistics.mean(float(r) for r in rois) if all(r is not None for r in rois) else None
    return ok, m_clv, m_roi, ult


def escalera_v44(patron: str, ventaja=None):
    """(nivel, doble_alineacion). Sin Doble Alineación: el escalón de siempre (Escudo hasta su primer acierto en
    vivo, luego Nivel 1), con el piso de $25. Con Doble Alineación: $50 · $75 · $100 según el margen de CLV de
    cierre del carril y la ventaja de entrada de esta señal."""
    base = rm360_nivel_entrada(patron) if patron else "n1"
    if not (ESCALERA_V44_ON and patron):
        return base, False
    ok, m_clv, _, _ = doble_alineacion(patron)
    if not ok:
        return base, False
    v = float(ventaja or 0.0)
    if m_clv >= DA_CLV_N3 - 1e-12 and v >= DA_VENT_N3 - 1e-12:
        return "n3", True
    if m_clv >= DA_CLV_N2 - 1e-12 and v >= DA_VENT_N2 - 1e-12:
        return "n2", True
    return "n1", True


def motor_escalera_v44(used_tier_pct: float, patron: str, ventaja=None, ya_invertido_usd: float = 0.0,
                       cuota=None, sub=None):
    """Escalón del carril con ⚡ Doble Alineación. Si un tope no deja entrar el escalón, baja uno por uno hasta el
    piso de $25 (nunca sube por encima de lo que la regla autoriza). Devuelve (usd, pct, nivel, motivo)."""
    if RENTA_PEDIDA:
        return motor_renta(used_tier_pct, sub or patron, cuota)       # V4.5.5
    nivel, da = escalera_v44(patron, ventaja)
    orden = ["n3", "n2", "n1", "escudo"]
    ultimo = None
    for nv in orden[orden.index(nivel) if nivel in orden else 2:]:
        r = motor_escalera(used_tier_pct, nv, ya_invertido_usd, da=da)
        if not r[3] and r[0] > 0:
            return r
        ultimo = r
    return ultimo


# ---------------- V4.5.5 · 🌾 Cosecha por sub-patrón: estados, monto y cierre unificado ----------------

def renta_estado(clave: str) -> str:
    r = descubridor.fila(clave) if descubridor else None
    return "COSECHA" if (r and r["estado"] == "COSECHA") else "LABORATORIO"


def renta_360(sport: str, fam: str) -> bool:
    """¿El carril liga|mercado completo está en Cosecha por su 3 de 3 (o por /promover)?"""
    r = descubridor.fila(f"VERT|{grupo_de(sport, fam)}") if descubridor else None
    return bool(r and r["estado"] == "COSECHA" and r["motor"] == "360")


def motor_txt(patron: str) -> str:
    r = descubridor.fila(patron) if (RENTA_ON and patron) else None
    return descubridor.txt_motor(r) if r else RM_TXT


def _decidir_motores() -> list:
    """Dentro de la transacción: primero la Regla Maestra 360° de siempre, luego temprana y muestra. Una sola lectura."""
    pats, cambios, avisados, activos = patrones_360(), [], set(), set()
    for patron, fs in sorted(pats.items()):
        clave = patron.split("|", 1)[1] if patron.startswith("VERT|") else None
        origen = origen_madurez(clave) if clave else ""
        if origen in ("manual", "pilar"):
            if madurez_clave(clave) == "COSECHA":
                activos.add(patron)
            continue
        txt = _rm360_decidir(patron, titulo_patron(patron), fs)
        if txt:
            cambios.append(txt)
            avisados.add(patron)
        if rm360_base(patron) == "COSECHA":
            activos.add(patron)
    medir = set() if COMB_DINERO else {"MOD|COMB_CRUZADA", "MOD|COMB_INTERNA"}
    pausas = motores_pausados(cambios)
    return cambios + descubridor.recalcular(pats, titulo_patron, activos, avisados, medir, pausas)


def lineas_motores() -> list:
    """Resultado con dinero real de cada motor desde la V4.5.5: aquí se ve cuál rinde de verdad."""
    grupos = {}
    for tabla, (llave, cuota) in {"signals": ("sig_id", "cuota_entrada"), "sombra": ("sig", "cuota"),
                                  "flujo": ("sig", "cuota"), "combinadas": ("id", "cuota")}.items():
        for r in v36_rows(f"SELECT c.motor, t.resultado, t.stake_usd, t.neto_usd, t.{cuota} AS cuota FROM v45_cosecha c "
                          f"JOIN {tabla} t ON t.{llave} = c.id WHERE c.tabla = ? AND COALESCE(c.motor, '') <> '' "
                          "AND COALESCE(t.stake_usd, 0) > 0 AND t.resultado IN ('GANADA','PERDIDA')", (tabla,)):
            grupos.setdefault(r["motor"], []).append(r)
    con = {r["motor"]: r["c"] for r in v36_rows("SELECT motor, COUNT(*) AS c FROM renta_estados WHERE estado = 'COSECHA' "
                                                "GROUP BY motor")}
    out = ["<b>Estado</b>"]
    for clave, nombre in MOTORES_TODOS.items():
        n = sum(c for k, c in con.items() if clave in str(k or "").split(" + "))
        p = motor_pausa(clave) if clave in MOTORES_CON_FRENO else ""
        out.append(f"{'🔬' if p else '💵'} {nombre}: " + ("en medición" + (" por su propio resultado" if p == "auto" else "") if p
                   else f"con dinero · {n} {'abierto' if n == 1 else 'abiertos'} ahora"))
    out.append("<b>Con dinero real</b>")
    antes = len(out)
    for motor, fs in sorted(grupos.items(), key=lambda x: -len(x[1])):
        g, inv = sum(1 for r in fs if r["resultado"] == "GANADA"), sum(float(r["stake_usd"]) for r in fs)
        neto = sum(float(r["neto_usd"] or 0) for r in fs)
        out.append(f"{motor}: {g} ganadas y {len(fs) - g} diferentes · acierto {g / len(fs):.1%} (la cuota pide "
                   f"{statistics.mean(1 / float(r['cuota']) for r in fs):.1%}) · invertido ${inv:,.2f} · neto {neto:+,.2f} USD "
                   f"· ROI real {neto / inv:+.1%}")
    if len(out) == antes:
        out.append("la cuenta empieza con la primera entrada cerrada")
    out.append("<b>Con la misma vara</b> (señales desde la V4.5.5 que cada motor habría abierto, una por partido, a "
               f"${descubridor.RENTA['unidad']:,.0f})")
    for clave, nombre in MOTORES_TODOS.items():
        fs = medido_de_motor(clave)
        out.append(f"{nombre}: " + (descubridor.txt_renta(descubridor.evaluar(fs, 1)) if fs else "reuniendo sus primeras cerradas"))
    zona = [f for fs in descubridor.filas_zona().values() for f in fs]
    if zona:
        corte = (datetime.now(timezone.utc) - timedelta(days=14)).strftime("%Y-%m-%d")
        rec = [f for f in zona if f["commence_utc"][:10] >= corte]
        out.append("<b>Filtros puros en tu historial</b>")
        out.append(f"últimos {DESC_DIAS} días: {descubridor.txt_renta(descubridor.evaluar(zona, 1))}")
        out.append(f"últimos 14 días: {descubridor.txt_renta(descubridor.evaluar(rec, 1))}")
    return out + propuestas_motores()


def renta_motivo(clave: str) -> str:
    r = descubridor.fila(clave) if descubridor else None
    if not r:
        return f"sub-patrón nuevo: reúne {RENTA_MIN_N} cerradas en ❄️ Invernal"
    return f"{r['titulo']} en ❄️ Invernal: {descubridor.txt_renta(r)}"


def motor_renta(used_tier_pct: float, clave: str, cuota):
    """Monto de una 💵: entre el mínimo ($25 o 2.5%) y el 5%, según la muestra. (usd, pct, nivel, motivo)."""
    if not RENTA_ON:
        return 0.0, 0.0, "escudo", "falta la versión V4.5.5 de descubridor.py junto a main.py: solo medición"
    if not RENTA_DINERO:
        return 0.0, 0.0, "escudo", "RENTA_DINERO=false: el sub-patrón se mide sin dinero"
    if clave.startswith("MOD|COMB_") and not COMB_DINERO:
        return 0.0, 0.0, "escudo", "combinadas en medición"
    r = descubridor.fila(clave)
    if not r or r["estado"] != "COSECHA":
        return 0.0, 0.0, "escudo", renta_motivo(clave)
    br = bankroll_actual()
    if br <= 0:
        return 0.0, 0.0, "escudo", "bankroll en cero"
    piso = escalera_monto("escudo") if UNIDAD_V45_ON else max(UNIDAD_MIN_USD, math.floor(br * 0.025 + 1e-9))
    usd, nivel = float(piso), "minimo"
    if r["motor"] == "360" and rm360_nivel_entrada(clave) == "escudo":
        nivel = "escudo"                                    # 360°: Escudo hasta su primer acierto en vivo
    elif escalera_escudo()[0] or bajo_el_pico():
        nivel = "escudo"                                    # el Escudo manda sobre todos los motores
    elif meta_get("pulso|" + "|".join(clave.split("|")[1:3])) == "en ajuste":
        nivel = "minimo"                                    # V4.5.5: mercado en ajuste, monto mínimo
    elif r["motor"] == "360":
        # 360°: Nivel 1 (5%) desde su primer acierto; con CLV promedio negativo se queda en el mínimo
        if r["clv"] is None or float(r["clv"]) >= 0:
            propuesto = float(math.floor(br * RENTA_TOPE * freno_factor() + 1e-9))
            if propuesto > usd:
                usd, nivel = propuesto, "n1_360"
    else:
        f, _ = descubridor.fraccion(r, cuota)
        if f is not None:
            propuesto = float(math.floor(br * min(RENTA_TOPE, f * freno_factor()) + 1e-9))
            if propuesto > usd:
                usd, nivel = propuesto, "muestra"
    if usd > br * RENTA_TOPE + 0.005:
        return 0.0, 0.0, nivel, f"el mínimo de ${usd:,.0f} pasa el tope de {RENTA_TOPE:.0%} (${br * RENTA_TOPE:,.2f})"
    if usd > br * (MAX_EVENT_PCT - used_tier_pct) + 0.005:
        return 0.0, 0.0, nivel, (f"tope del {MAX_EVENT_PCT:.0%} del partido alcanzado "
                                 f"(ya invertido {used_tier_pct:.2%} del bankroll)")
    expuesto = exposicion_abierta_usd()
    if expuesto + usd > br * EXPOSICION_MAX_PCT + 0.005:
        return 0.0, 0.0, nivel, (f"tope de exposición simultánea del {EXPOSICION_MAX_PCT:.0%} alcanzado "
                                 f"(${expuesto:,.2f} ya en juego de ${br * EXPOSICION_MAX_PCT:,.2f})")
    return usd, usd / br, nivel, None


def sub_invertible(clave: str) -> bool:
    """¿Los filtros de la Cosecha dejan invertir en este sub-patrón? Lo demás se mide y se muestra como 🔬 Medición."""
    _, liga, mer, lado, rango = clave.split("|")
    sport = next((s for s, corto in SPORT_SHORT.items() if corto == liga), "")
    if mer == "SPREADS" and lado == "DOG" and not SPREAD_DOG_COSECHA:
        return False
    if rango == "menos de 2.5%":
        return COSECHA_ROI_MIN + (piso_offset(sport, mer.lower()) if sport else 0.0) < 0.025 - 1e-9
    if rango == "5% o más":
        return H2H_LIBRE_ON and sport == "basketball_ncaab" and mer == "H2H"
    return True


def zona_invertible(f: dict) -> bool:
    """¿Esta cerrada del historial estaba en la zona que tus filtros dejan invertir hoy?"""
    fam, O, roi = f["market_fam"], float(f["cuota_entrada"]), float(f["roi"] or 0)
    if fam == "h2h" and O < COSECHA_H2H_MIN_DEC:
        return False
    return COSECHA_ROI_MIN <= roi < min(COSECHA_ROI_MAX, ROI_TRAMPA_MIN) and not bloqueo_perfil(fam, O, roi, f["linea"])


MOTORES_CON_FRENO = {"LIBRE": "descubrimiento libre", "INTERMEDIA": "ventana intermedia",
                     "COMBINACIONES": "combinaciones de condiciones", "FILTROS": "filtros puros"}
MOTORES_TODOS = {"360": "3 de 3 · 360°", "3 DE 3": "3 de 3 del sub-patrón", "TEMPRANA": "detección temprana",
                 "INTERMEDIA": "ventana intermedia", "MUESTRA": "muestra", "LIBRE": "descubrimiento libre",
                 "COMBINACIONES": "combinaciones de condiciones", "FILTROS": "filtros puros"}


def motor_pausa(clave: str) -> str:
    """'' = con dinero · '1' = en medición por decisión tuya o de arranque · 'auto' = lo pausó su propio resultado."""
    v = meta_get(f"motor_pausa|{clave}")
    if v is None:
        return {"FILTROS": "" if FILTROS_DINERO else "1", "COMBINACIONES": "" if COMBINACIONES_DINERO else "1"}.get(clave, "")
    return v


def _real_de_motor(nombre: str, desde: str = "") -> tuple:
    """(n, ganadas, neto) de sus últimas MOTOR_FRENO_N entradas con dinero."""
    fs = v36_rows("SELECT s.resultado, s.neto_usd FROM v45_cosecha c JOIN signals s ON s.sig_id = c.id WHERE c.tabla = 'signals' "
                  "AND c.motor LIKE ? AND c.created_utc >= ? AND COALESCE(s.stake_usd, 0) > 0 "
                  "AND s.resultado IN ('GANADA','PERDIDA') ORDER BY s.commence_utc DESC LIMIT ?",
                  (f"%{nombre}%", desde, max(1, MOTOR_FRENO_N)))
    return len(fs), sum(1 for r in fs if r["resultado"] == "GANADA"), sum(float(r["neto_usd"] or 0) for r in fs)


def medido_de_motor(clave: str, desde: str = "", ultimas: int = 0) -> list:
    """Cerradas que este motor habría abierto (con dinero o sin él), una por partido, en orden de partido."""
    fs, vistos = [], set()
    for r in v36_rows("SELECT event_id, resultado, cuota_entrada, COALESCE(clv_pct, clv_novig_pct) AS clv, motores_teo FROM signals "
                      "WHERE COALESCE(motores_teo, '') <> '' AND created_utc >= ? AND resultado IN ('GANADA','PERDIDA') "
                      "ORDER BY commence_utc, created_utc", (desde or "",)):
        if clave in r["motores_teo"].split(",") and r["event_id"] not in vistos:
            vistos.add(r["event_id"])
            fs.append(dict(r))
    return fs[-ultimas:] if ultimas else fs


def motores_pausados(cambios: list) -> set:
    """Freno y regreso automáticos: cada motor nuevo se mide con sus propias entradas más recientes."""
    out = set()
    ahora = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for clave, nombre in MOTORES_CON_FRENO.items():
        p = motor_pausa(clave)
        if p == "auto" and MOTOR_FRENO_N > 0:
            fs = medido_de_motor(clave, meta_get(f"motor_desde|{clave}", "") or "", MOTOR_FRENO_N)
            ev = descubridor.evaluar(fs, 1)
            if len(fs) >= MOTOR_FRENO_N and ev["neto_usd"] > 0:
                meta_set(f"motor_pausa|{clave}", "")
                meta_set(f"motor_desde|{clave}", ahora)
                p = ""
                cambios.append(f"💵 El motor de {nombre} vuelve a invertir: sus últimas {len(fs)} medidas dejaron "
                               f"{ev['ganadas']} ganadas y neto {ev['neto_usd']:+,.2f} USD a unidad fija.")
        elif p == "" and MOTOR_FRENO_N > 0:
            n, g, neto = _real_de_motor(nombre, meta_get(f"motor_desde|{clave}", "") or "")
            if n >= MOTOR_FRENO_N and neto < 0:
                meta_set(f"motor_pausa|{clave}", "auto")
                meta_set(f"motor_desde|{clave}", ahora)
                p = "auto"
                cambios.append(f"🔬 El motor de {nombre} pasa a medición: {g} ganadas en sus últimas {n} con dinero, neto "
                               f"{neto:+,.2f} USD. Vuelve solo cuando sus señales medidas queden en positivo.")
        if p:
            out.add(clave)
    return out


def comando_motor(texto: str) -> str:
    p = texto.strip().upper().split()
    if len(p) != 3 or p[1] not in MOTORES_CON_FRENO or p[2] not in ("ON", "OFF"):
        return "Escribe /motor, el nombre (libre, intermedia, combinaciones o filtros) y on u off. Ejemplo: /motor filtros on"
    meta_set(f"motor_pausa|{p[1]}", "" if p[2] == "ON" else "1")
    if p[2] == "ON":
        meta_set(f"motor_desde|{p[1]}", datetime.now(timezone.utc).isoformat(timespec="seconds"))
    renta_recalcular()
    return f"Listo: el motor de {MOTORES_CON_FRENO[p[1]]} queda " + ("activo con dinero." if p[2] == "ON" else "en medición, sin dinero.")


def lineas_pulso() -> list:
    """Cómo se mueve cada mercado: últimos días contra los anteriores, dentro de tus filtros."""
    out = []
    for base, fs in sorted(descubridor.filas_zona().items(), key=lambda x: -len(x[1])):
        p = descubridor.pulso(fs)
        r, a = p["rec"], p["ant"]
        icono = {"acelerando": "🚀", "en ajuste": "🔧", "estable": "🟢"}.get(p["estado"], "🔬")
        L = f"{icono} {base.replace('|', ' ')}: {p['estado']}"
        for nombre, e in ((f"últimos {descubridor.RENTA['pulso_dias']} días", r), ("antes", a)):
            if e["n"]:
                L += (f" · {nombre} {e['ganadas']} de {e['n']} ({e['ganadas'] / e['n']:.1%}, la cuota pide {e['requerido']:.1%})"
                      + (f" CLV {e['clv'] * 100:+.2f}%" if e["clv"] is not None else ""))
        out.append(L + (" · invierte solo el mínimo" if p["estado"] == "en ajuste" else ""))
    return out or ["El pulso empieza con las primeras cerradas dentro de tus filtros"]


def propuestas_motores() -> list:
    """Lo que el ecosistema propone con sus propios números. Encender o apagar queda en tus manos."""
    out = []
    for clave, nombre in MOTORES_CON_FRENO.items():
        fs = medido_de_motor(clave)
        if len(fs) < 30:
            continue
        ev, azar, p = descubridor.evaluar(fs, 1), descubridor.prob_azar(fs), motor_pausa(clave)
        datos = f"{ev['ganadas']} de {ev['n']}, neto {ev['neto_usd']:+,.2f} USD a unidad fija"
        if p and ev["neto_usd"] > 0 and azar <= 0.10:
            out.append(f"💡 {nombre}: {datos}, y la suerte sola lo daría {azar:.0%} de las veces. Propuesta: /motor {clave.lower()} on")
        elif not p and ev["neto_usd"] < 0:
            out.append(f"💡 {nombre}: {datos}. Propuesta: /motor {clave.lower()} off y seguir midiendo")
    return out


def abrir_por_motores(sport, fam, o, O, juego, commence, fuente, alt_delta, tags, sub_clave, vert_360):
    """(clave que abre la señal o None, motores que la habrían abierto). Orden: 3 de 3 · 360°, sub-patrón, condición
    simple, combinación y filtros puros. Los que están en medición se anotan sin poner dinero."""
    base = grupo_de(sport, fam)
    sub = descubridor.fila(sub_clave)
    teo = {"FILTROS"} | ({"360"} if vert_360 else set())
    teo |= {x for x in str((sub or {}).get("teo") or "").split(" + ") if x}
    libre = None
    try:
        libre, mas = descubridor.coincide_libre(sport, fam, o["name"], o.get("point"), O, juego, commence, fuente, alt_delta, tags)
        if sub and sub["estado"] == "INVERNAL" and int(sub["n"]) >= descubridor.min_de(base):
            libre, mas = None, set()          # un sub-patrón con muestra completa y neto negativo no se abre por aquí
        teo |= mas
    except Exception as e:
        print(f"[LIBRE] {type(e).__name__}: {e}")
    if vert_360 or (sub and sub["estado"] == "COSECHA"):
        return None, teo
    if not libre and renta_estado(f"FIL|{base}") == "COSECHA":
        libre = f"FIL|{base}"
    return libre, teo


CLIMA_CACHE = {}


def clima_partido(sport: str, ev: dict) -> str:
    """Clima previsto en el estadio (fútbol americano y fútbol): sede por ESPN y pronóstico de Open-Meteo, a $0.
    Si no hay lectura devuelve vacío y la condición simplemente no participa."""
    if FUENTES is None or not sport.startswith(("americanfootball", "soccer")):
        return ""
    k = ev["id"]
    if k in CLIMA_CACHE and time.monotonic() - CLIMA_CACHE[k][0] < 3600:
        return CLIMA_CACHE[k][1]
    txt = ""
    try:
        com = parse_iso(ev["commence_time"])
        par = lambda a, b: difflib.SequenceMatcher(None, _norm_eq(a), _norm_eq(b)).ratio()
        sede = None
        for e in (FUENTES.espn_scoreboard(sport, com.astimezone(ET_TZ).strftime("%Y%m%d")) or {}).get("events", []):
            c = (e.get("competitions") or [{}])[0]
            eq = {x.get("homeAway"): (x.get("team") or {}).get("displayName", "") for x in c.get("competitors") or []}
            if par(eq.get("home", ""), ev["home_team"]) >= 0.75 and par(eq.get("away", ""), ev["away_team"]) >= 0.75:
                sede = c.get("venue") or {}
                break
        if sede and sede.get("indoor"):
            txt = "estadio techado"
        elif sede and (sede.get("address") or {}).get("city"):
            ciudad = sede["address"]["city"].split(",")[0]
            res = (FUENTES._traer("https://geocoding-api.open-meteo.com/v1/search", 30 * 86400,
                                  {"name": ciudad, "count": 10, "language": "en"}) or {}).get("results") or []
            estado = ESTADOS_US.get(str(sede["address"].get("state") or "").upper())
            if sport.startswith("americanfootball"):
                res = [x for x in res if x.get("country_code") == "US" and estado and x.get("admin1") == estado]
            if res:
                h = (FUENTES._traer("https://api.open-meteo.com/v1/forecast", 3600, {
                    "latitude": res[0]["latitude"], "longitude": res[0]["longitude"], "timezone": "UTC", "forecast_days": 7,
                    "hourly": "temperature_2m,precipitation,wind_speed_10m"}) or {}).get("hourly") or {}
                i = (h.get("time") or []).index(com.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:00"))
                txt = ("viento fuerte" if h["wind_speed_10m"][i] >= 25 else "lluvia o nieve" if h["precipitation"][i] >= 0.5 else
                       "frío intenso" if h["temperature_2m"][i] <= 2 else "tiempo tranquilo")
    except Exception as e:
        print(f"[CLIMA] {type(e).__name__}: {e}")
    if len(CLIMA_CACHE) > 400:
        CLIMA_CACHE.clear()
    CLIMA_CACHE[k] = (time.monotonic(), txt)
    return txt


ESTADOS_US = dict(x.split(":") for x in (
    "AL:Alabama,AK:Alaska,AZ:Arizona,AR:Arkansas,CA:California,CO:Colorado,CT:Connecticut,DE:Delaware,DC:District of Columbia,"
    "FL:Florida,GA:Georgia,HI:Hawaii,ID:Idaho,IL:Illinois,IN:Indiana,IA:Iowa,KS:Kansas,KY:Kentucky,LA:Louisiana,ME:Maine,"
    "MD:Maryland,MA:Massachusetts,MI:Michigan,MN:Minnesota,MS:Mississippi,MO:Missouri,MT:Montana,NE:Nebraska,NV:Nevada,"
    "NH:New Hampshire,NJ:New Jersey,NM:New Mexico,NY:New York,NC:North Carolina,ND:North Dakota,OH:Ohio,OK:Oklahoma,"
    "OR:Oregon,PA:Pennsylvania,RI:Rhode Island,SC:South Carolina,SD:South Dakota,TN:Tennessee,TX:Texas,UT:Utah,VT:Vermont,"
    "VA:Virginia,WA:Washington,WV:West Virginia,WI:Wisconsin,WY:Wyoming").split(","))

SYNC_LOCK = threading.RLock()


def rendimiento_real(patron: str, desde_iso: str = "") -> dict:
    """Resultado con dinero real de un carril o sub-patrón desde una fecha, leído de las jugadas cerradas."""
    filas = []
    if patron.startswith("VERT|"):
        g = patron.split("|", 1)[1]
        filas = [r for r in v36_rows(
            "SELECT deporte, market_fam, resultado, cuota_entrada AS cuota, stake_usd, neto_usd, roi_entrada AS roi, "
            "COALESCE(clv_pct, clv_novig_pct) AS clv FROM signals WHERE etiqueta = ? AND COALESCE(stake_usd, 0) > 0 "
            "AND resultado IN ('GANADA','PERDIDA') AND created_utc >= ?", (ETQ_COSECHA, desde_iso or ""))
            if grupo_de(r["deporte"], r["market_fam"]) == g]
    else:
        cols = {"signals": ("sig_id", "cuota_entrada", "roi_entrada", "COALESCE(t.clv_pct, t.clv_novig_pct)"),
                "sombra": ("sig", "cuota", "roi", "t.clv_pct"), "flujo": ("sig", "cuota", "roi", "t.clv_pct"),
                "combinadas": ("id", "cuota", "roi", "t.clv_pct")}
        for tabla, (llave, cuota, roi, clv) in cols.items():
            filas += v36_rows(f"SELECT t.resultado, t.{cuota} AS cuota, t.stake_usd, t.neto_usd, t.{roi} AS roi, {clv} AS clv "
                              f"FROM v45_cosecha c JOIN {tabla} t ON t.{llave} = c.id WHERE c.tabla = ? AND c.patron = ? "
                              "AND c.created_utc >= ? AND COALESCE(t.stake_usd, 0) > 0 "
                              "AND t.resultado IN ('GANADA','PERDIDA')", (tabla, patron, desde_iso or ""))
    n = len(filas)
    prom = lambda xs: statistics.mean(xs) if xs else None
    return {"n": n, "ganadas": sum(1 for r in filas if r["resultado"] == "GANADA"),
            "neto": round(sum(float(r["neto_usd"] or 0) for r in filas), 2) if n else None,
            "invertido": round(sum(float(r["stake_usd"] or 0) for r in filas), 2) if n else None,
            "roi": prom([(float(r["cuota"]) - 1.0) if r["resultado"] == "GANADA" else -1.0 for r in filas]),
            "pedido": prom([1.0 / float(r["cuota"]) for r in filas]),
            "clv": prom([float(r["clv"]) for r in filas if r["clv"] is not None]),
            "clv_entrada": prom([float(r["roi"]) for r in filas if r["roi"] is not None])}


def sincronizar_registros():
    """Lleva la decisión ya guardada a la vida de los patrones y a los carriles. Primero anota las jugadas cerradas y
    después los cambios de estado. Repetirla no duplica nada: si el radar se reinicia a mitad, aquí se pone al día."""
    with SYNC_LOCK:
        try:
            vida_cerrar_pendientes()
            subs = descubridor.filas_sub()
            estados = {r["clave"]: dict(r) for r in v36_rows("SELECT * FROM renta_estados WHERE tipo IN ('SUB','CARRIL','LIBRE','FILTRO')")}
        except Exception as e:
            print(f"[SINCRONÍA] lectura: {type(e).__name__}: {e}")
            return
        try:
            if VIDA_ON and vida:
                vivos, abiertos = set(vida.vivos()), {x.get("codigo") for x in vida.pendientes().values()}
                for clave, r in estados.items():
                    if (clave.startswith("VERT|") and r["motor"] != "360") or r["tipo"] in ("LIBRE", "FILTRO"):
                        continue                                # sin su 3 de 3, la vida se sigue por sub-patrón
                    if r["estado"] == "COSECHA" and clave not in vivos:
                        fs = subs.get(clave) if r["tipo"] == "SUB" else _rm360_cerradas(_rm360_filas(clave))
                        liga, mercado, angulo = _vida_partes(clave)
                        vida.registrar_graduacion(clave, liga, mercado, angulo,
                                                  [f["clv"] for f in (fs or []) if f["clv"] is not None],
                                                  descubridor.txt_renta(r))
                for clave in vivos:
                    r = estados.get(clave)
                    if clave.startswith("VERT|") and r and r["estado"] == "COSECHA":
                        if r["motor"] == "360" or clave in abiertos:
                            continue
                        vida.registrar_hibernacion(clave, "SIGUE POR SUB-PATRÓN", "su vida continúa en cada sub-patrón")
                    elif (r is None or r["estado"] != "COSECHA"):
                        vida.registrar_hibernacion(clave, "RESULTADO", descubridor.txt_renta(r) if r else "sin historial reciente")
        except Exception as e:
            print(f"[SINCRONÍA] vida: {type(e).__name__}: {e}")
        try:
            if CARRILES_ON and carriles:
                activos = set(carriles.activos())
                for clave in activos | {k for k, r in estados.items() if r["estado"] == "COSECHA" and r["tipo"] not in ("LIBRE", "FILTRO")}:
                    r = estados.get(clave)
                    en_cosecha = bool(r and r["estado"] == "COSECHA")
                    det = descubridor.txt_renta(r) if r else "sin historial reciente"
                    if en_cosecha and clave not in activos:
                        carriles.alta(clave, titulo_patron(clave), det, doble_alineacion(clave)[0], motor_txt(clave))
                    x = rendimiento_real(clave, carriles.desde(clave) or "")
                    if x["n"]:
                        carriles.actualizar(clave, x["n"], x["ganadas"], x["n"] - x["ganadas"], x["roi"], x["clv"],
                                            x["clv_entrada"], x["neto"], x["invertido"], x["pedido"])
                    if not en_cosecha:
                        carriles.baja(clave, det)               # después de contar la entrada que lo cerró
        except Exception as e:
            print(f"[SINCRONÍA] carriles: {type(e).__name__}: {e}")


def abrir_registro_libre(clave: str):
    """Una condición libre entra a la vida de patrones y a los carriles cuando manda su primera señal con dinero."""
    r = descubridor.fila(clave)
    if not r:
        return
    try:
        if VIDA_ON and vida:
            liga, mercado, angulo = _vida_partes(clave)
            vida.registrar_graduacion(clave, liga, mercado, angulo, [r["clv"]] if r["clv"] is not None else [],
                                      descubridor.txt_renta(r))
        if CARRILES_ON and carriles:
            carriles.alta(clave, r["titulo"], descubridor.txt_renta(r), False, motor_txt(clave))
    except Exception as e:
        print(f"[LIBRE] registro: {type(e).__name__}: {e}")


def renta_recalcular() -> list:
    """Vuelve a leer todo el historial y deja carriles y sub-patrones al día, en una sola transacción; con eso guardado,
    la vida de los patrones y los registros de carriles reciben la misma decisión."""
    try:
        with transaccion():
            cambios = _decidir_motores()
    except Exception as e:
        print(f"[RENTA] recalcular: {type(e).__name__}: {e}")
        return []
    sincronizar_registros()
    return cambios


def cierre_unificado(lote: list, ahora: str):
    """Única función de cierre: resultados de las jugadas, combinadas, carriles y sub-patrones se guardan juntos.
    Si algo falla no queda nada a medias. Repetirla no duplica nada: el estado siempre sale del historial.
    Devuelve (combinadas cerradas, cambios de estado)."""
    with transaccion():
        for sql, prm in lote:
            v36_exec(sql, prm)
        n = liquidar_combinadas(ahora)
        return n, _decidir_motores()


def linea_doble(patron: str) -> str:
    """Línea de la tarjeta cuando el carril está en ⚡ Doble Alineación."""
    if not (ESCALERA_V44_ON and patron):
        return ""
    ok, m_clv, m_roi, ult = doble_alineacion(patron)
    if not ok:
        return ""
    cierre = " · ".join(f"{float(f['clv']) * 100:+.2f}%" for f in ult)
    return (f"⚡ Doble Alineación: últimas {len(ult)} con CLV positivo al inicio (ventaja promedio "
            f"{(m_roi or 0) * 100:+.2f}%) y al cierre ({cierre} · promedio {m_clv * 100:+.2f}%)")


def txt_monto(usd: float, pct: float) -> str:
    """V4.4: el monto con su % exacto sobre el bankroll vivo (precisión total, también en las entradas de Escudo)."""
    if UNIDAD_V45_ON and abs(usd - round(usd)) < 0.005:
        return f"${usd:,.0f} · {pct:.2%} de ${bankroll_actual():,.2f}"          # V4.5: dólares enteros
    return f"${usd:,.2f} · {pct:.2%} de ${bankroll_actual():,.2f}"


def texto_escalera(nivel: str, usd: float) -> str:
    br = bankroll_actual()
    if RENTA_ON and nivel in ("minimo", "muestra", "n1_360"):
        razon = ("monto mínimo: crece con más muestra y CLV a favor" if nivel == "minimo"
                 else "Nivel 1 de la Regla Maestra 360°" if nivel == "n1_360" else "monto según la muestra del sub-patrón")
        return (f"🌾 {razon} · ${usd:,.2f} · tope {RENTA_TOPE:.0%} · en juego ${exposicion_abierta_usd():,.2f} de "
                f"${br * EXPOSICION_MAX_PCT:,.2f} ({EXPOSICION_MAX_PCT:.0%})")
    if nivel == "escudo":
        if bajo_el_pico():
            _, pico, dd = curva_bankroll()
            razon = (f"bankroll {dd:.1%} debajo del pico ${pico:,.2f}: monto protegido hasta volver al pico · "
                     f"tope {ESCUDO_PISO_PCT:.1%}")
        else:
            razon = (f"${usd:,.2f} hasta 1 acierto validado" if RENTA_ON else
                     f"{ESCALERA_FALLOS} fallos seguidos: ${usd:,.2f} hasta 1 acierto validado")
        return (f"🛡️ Escalera · Escudo activo ({razon}) · ${usd:,.2f} · "
                f"en juego ${exposicion_abierta_usd():,.2f} de ${br * EXPOSICION_MAX_PCT:,.2f} ({EXPOSICION_MAX_PCT:.0%})")
    return (f"🪜 Escalera Firme · {ESCALERA_NOMBRE.get(nivel, nivel)} ${usd:,.2f} · sube a ${escalera_monto('n2'):,.2f} / "
            f"${escalera_monto('n3'):,.2f} si la Llave 2 confirma · en juego ${exposicion_abierta_usd():,.2f} de "
            f"${br * EXPOSICION_MAX_PCT:,.2f} ({EXPOSICION_MAX_PCT:.0%})")


def escalera_subir(job: dict, conf: str):
    """Doble Llave confirmada: sube la 💵 de Nivel 1 a Nivel 2 / Nivel 3 en el mismo mensaje y actualiza
    signals y rec["tier_pct_sum"]. Devuelve la nueva línea de 'Invertir' o None si se queda en Nivel 1."""
    if not ESCALERA_ON or job.get("nivel_esc") != "n1" or conf not in ("media", "alta"):
        return None
    if escalera_escudo()[0] or bajo_el_pico():
        return None                         # V4.2: debajo del pico la Llave 2 no sube la escalera
    try:
        colchon = float((job.get("capa_a_tags") or {}).get("_colchon")) >= CAPA_A_COLCHON
    except (TypeError, ValueError):
        colchon = False
    objetivo = escalera_nivel(job.get("roi_cal"), llave_ok=True, llave_alta=(conf == "alta"), colchon=colchon)
    if objetivo == "n1":
        return None
    ev_id = (job.get("evento") or {}).get("id")
    rec = EVENT_ALERTS.get(ev_id) if ev_id else None
    usado = (rec or {}).get("tier_pct_sum", 0.0)
    ya_usd = float(job.get("stake_usd") or 0.0)
    pct_viejo = float(job.get("stake_tier_pct") or 0.0)
    for nv in (["n3", "n2"] if objetivo == "n3" else ["n2"]):
        usd, pct, nv_final, motivo = motor_escalera(usado, nv, ya_usd)
        if not motivo and usd > ya_usd + 0.005:
            break
    else:
        return None
    try:
        v36_exec("UPDATE signals SET stake_usd = ?, stake_tier_pct = ? WHERE sig_id = ? AND etiqueta = ?",
                 (usd, pct, job["sig"], ETQ_COSECHA))
    except Exception as e:
        print(f"[ESCALERA] subida: {type(e).__name__}: {e}")
        return None
    if rec is not None:
        rec["tier_pct_sum"] = max(0.0, usado - pct_viejo) + pct
    job.update(stake_usd=usd, stake_tier_pct=pct, nivel_esc=nv_final)
    return f"💵 <b>Invertir: {txt_monto(usd, pct)}</b> · COSECHA ACTIVA"


# ---------------- Liquidación (señales + sombra) ----------------

def liquidar_resultados(force: bool = False) -> int:
    if not force and (time.monotonic() - V36_STATE["last_settle"]) < SETTLE_EVERY_H * 3600:
        return 0
    if not SETTLE_LOCK.acquire(blocking=force):
        return 0
    try:
        V36_STATE["last_settle"] = time.monotonic()
        now = datetime.now(timezone.utc)
        ahora = now.isoformat(timespec="seconds")
        try:
            pend = [("s", r) for r in v36_rows("SELECT * FROM signals WHERE resultado IS NULL")]
            pend += [("h", r) for r in v36_rows("SELECT * FROM sombra WHERE resultado IS NULL")]
            try:
                pend += [("f", r) for r in v36_rows("SELECT * FROM flujo WHERE resultado IS NULL")]   # V3.9.9
            except Exception:
                pass
        except Exception as e:
            print(f"[LIQUIDACIÓN] lectura: {type(e).__name__}: {e}")
            return 0
        por_liga = {}
        for tipo, r in pend:
            com = parse_iso(r["commence_utc"] or "")
            if com is None:
                continue
            horas = (now - com).total_seconds() / 3600.0
            if is_period_market(r["mercado"]) or horas > SCORES_DAYS * 24:
                tabla, llave = {"s": ("signals", "sig_id"), "h": ("sombra", "sig"), "f": ("flujo", "sig")}[tipo]
                v36_exec(f"UPDATE {tabla} SET resultado = 'SIN DATO', settled_utc = ? WHERE {llave} = ?", (ahora, r[llave]))
                continue
            if horas >= SETTLE_AFTER_H:
                por_liga.setdefault(r["deporte"], []).append((tipo, r))
        cerradas = 0
        lote = []                                 # V4.5.5: los resultados se guardan juntos en cierre_unificado()
        for sport, filas in por_liga.items():
            try:
                data = api_get(f"/sports/{sport}/scores", {"daysFrom": SCORES_DAYS}, expected_cost=2)
            except Exception as e:
                print(f"[LIQUIDACIÓN] {sport}: {type(e).__name__}: {e}")
                continue
            evs = {e.get("id"): e for e in data or []}
            for tipo, r in filas:
                ev = evs.get(r["event_id"])
                if not ev or not ev.get("completed") or not ev.get("scores"):
                    continue
                try:
                    scores = {s["name"]: float(s["score"]) for s in ev["scores"]}
                except (KeyError, TypeError, ValueError):
                    continue
                res = grade_pick(sport, r["mercado"], r["seleccion"], r["linea"], ev.get("home_team"), ev.get("away_team"), scores)
                if res is None:
                    continue
                mitad = 1.0
                if res in ("MEDIA GANADA", "MEDIA PERDIDA"):
                    res, mitad = ("GANADA" if res == "MEDIA GANADA" else "PERDIDA"), 0.5
                # V4.2: el marcador se arma para todo lo que se liquida (señales, sombras y Flujo Puro)
                marcador = f"{ev.get('away_team')} {scores.get(ev.get('away_team'), 0):g} - {scores.get(ev.get('home_team'), 0):g} {ev.get('home_team')}"
                if mitad < 1:
                    marcador += " (línea de cuarto: media)"
                if tipo == "s":
                    O = float(r["cuota_entrada"])
                    stake = float(r["stake_usd"] or 0.0) * mitad
                    neto = stake * (O - 1.0) if res == "GANADA" else (-stake if res == "PERDIDA" else 0.0)
                    unidad = BANKROLL_USD * 0.01
                    lote.append((
                        "UPDATE signals SET resultado = ?, marcador = ?, neto_usd = ?, neto_u = ?, settled_utc = ? WHERE sig_id = ?",
                        (res, marcador, round(neto, 2), round(neto / unidad, 3) if unidad else None, ahora, r["sig_id"]),
                    ))
                elif tipo == "f":
                    O = float(r["cuota"])
                    k_ = ((O - 1.0) if res == "GANADA" else (-1.0 if res == "PERDIDA" else 0.0)) * mitad
                    st_ = float(r["stake_usd"] or 0.0)
                    lote.append(("UPDATE flujo SET resultado = ?, neto_u = ?, neto_usd = ?, marcador = ?, settled_utc = ? "
                                 "WHERE sig = ?", (res, round(k_, 3), round(st_ * k_, 2), marcador, ahora, r["sig"])))
                else:
                    O = float(r["cuota"])
                    neto_u = ((O - 1.0) if res == "GANADA" else (-1.0 if res == "PERDIDA" else 0.0)) * mitad
                    st_s = float(r["stake_usd"] or 0.0) if "stake_usd" in r.keys() else 0.0   # V4.3: 🪞 ESPEJO en 💵
                    lote.append(("UPDATE sombra SET resultado = ?, neto_u = ?, neto_usd = ?, marcador = ?, settled_utc = ? "
                                 "WHERE sig = ?", (res, round(neto_u, 3), round(st_s * neto_u, 2), marcador, ahora, r["sig"])))
                cerradas += 1
            data = evs = None                 # V3.9.9.1: suelta la respuesta de /scores apenas se procesa
        cambios_renta, unificado = [], False
        if RENTA_ON:
            try:
                n_comb, cambios_renta = cierre_unificado(lote, ahora)
                cerradas += n_comb
                unificado = True
            except Exception as e:
                print(f"[CIERRE UNIFICADO] {type(e).__name__}: {e} · se guardan los resultados uno por uno")
        if not unificado:
            for sql, prm in lote:
                try:
                    v36_exec(sql, prm)
                except Exception as e:
                    print(f"[LIQUIDACIÓN] guardar: {type(e).__name__}: {e}")
        if cerradas:
            print(f"[LIQUIDACIÓN] {cerradas} señales cerradas (incluye sombra).")
            CAL_CACHE["ts"] = -1e9
            evaluar_categorias()
            revisar_freno()
        # V3.9.9: combinadas (se cierran cuando todas sus piezas tienen resultado), Escudo y Regla Maestra al instante
        try:
            if not unificado:
                cerradas += liquidar_combinadas(ahora)
        except Exception as e:
            print(f"[COMBINADAS] liquidación: {type(e).__name__}: {e}")
        ESCUDO_CACHE["ts"] = -1e9
        try:
            vida_cerrar_pendientes()          # V4.3.8: primero se anota la entrada, luego decide la Regla Maestra
        except Exception as e:
            print(f"[VIDA] cierre: {type(e).__name__}: {e}")
        try:
            avisos = cambios_renta + regla_maestra()
            if avisos:
                guardar_aprendizaje_extra(avisos)
                if AVISOS_A_VOZ:
                    for x in avisos:
                        v45_a_voz("⚖️ " + x)          # V4.5: de día solo Cosecha; el movimiento va a la Voz
                else:
                    enviar_largo("⚖️ <b>REGLA MAESTRA · el ecosistema se movió</b>\n" + "\n".join(f"• {x}" for x in avisos))
        except Exception as e:
            print(f"[REGLA MAESTRA] {type(e).__name__}: {e}")
        return cerradas
    finally:
        SETTLE_LOCK.release()


# ---------------- Propuestas de piso (idea de Sandy) ----------------

def _roi_u(rows, cuota_col):
    n = len(rows)
    if not n:
        return None
    neto = 0.0
    for r in rows:
        O = float(r[cuota_col])
        neto += (O - 1.0) if r["resultado"] == "GANADA" else (-1.0 if r["resultado"] == "PERDIDA" else 0.0)
    return neto / n


def generar_propuestas() -> list[str]:
    """Mira por deporte|mercado si el piso actual deja ganancia en la mesa o deja pasar ruido."""
    try:
        sig = v36_rows("SELECT deporte, market_fam, roi_entrada, cuota_entrada, resultado FROM signals WHERE resultado IN ('GANADA','PERDIDA','PUSH')")
        som = v36_rows("SELECT deporte, fam, roi, cuota, resultado FROM sombra WHERE resultado IN ('GANADA','PERDIDA','PUSH') AND COALESCE(origen, '') = ''")
    except Exception:
        return []
    grupos = {}
    for r in sig:
        grupos.setdefault(grupo_de(r["deporte"], r["market_fam"] or ""), {"s": [], "h": []})["s"].append(r)
    for r in som:
        grupos.setdefault(grupo_de(r["deporte"], r["fam"] or ""), {"s": [], "h": []})["h"].append(r)
    salida = []
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for g, d in grupos.items():
        clave = f"piso|{g}"
        actual = r_ = None
        try:
            r_ = v36_rows("SELECT valor, estado FROM ajustes WHERE clave = ?", (clave,))
        except Exception:
            pass
        actual = float(r_[0]["valor"]) if r_ and r_[0]["estado"] == "aplicado" else MIN_ROI
        bajo = [r for r in d["s"] if float(r["roi_entrada"]) < 0.04]
        alto = [r for r in d["s"] if float(r["roi_entrada"]) >= 0.04]
        roi_bajo, roi_alto, roi_sombra = _roi_u(bajo, "cuota_entrada"), _roi_u(alto, "cuota_entrada"), _roi_u(d["h"], "cuota")
        propuesta, motivo = None, ""
        info = PISOS_DIA.get(g)
        if info and abs(info["corte"] - actual) >= 0.005 and info["n_arriba"] >= 20:
            # paso gradual: baja como máximo 0.5 puntos por vez y sube hasta 1 punto (subir protege)
            propuesta = round(actual + max(-0.005, min(0.01, info["corte"] - actual)), 4)
            motivo = (f"desde {info['corte']:.1%} van {info['roi_arriba']:+.1%} en {info['n_arriba']:.0f}"
                      + (f" y por debajo {info['roi_abajo']:+.1%}" if info["roi_abajo"] is not None else "")
                      + f": mover el piso de {actual:.1%} a {propuesta:.1%}"
                      + (f" (paso gradual hacia {info['corte']:.1%})" if abs(propuesta - info["corte"]) > 1e-9 else ""))
        elif len(bajo) >= 15 and roi_bajo is not None and roi_bajo < -0.02 and len(alto) >= 10 and (roi_alto or 0) > 0:
            propuesta = 0.04
            motivo = (f"las señales de {actual:.1%} a 3.9% van {roi_bajo:+.1%} en {len(bajo)}, y las de 4%+ van {roi_alto:+.1%}: "
                      f"subir el piso a 4.0% quita ruido")
        elif len(d["h"]) >= 15 and roi_sombra is not None and roi_sombra >= 0.03:
            propuesta = max(0.015, actual - 0.005)
            motivo = (f"las casi-alertas que el radar dejó pasar van {roi_sombra:+.1%} en {len(d['h'])}: "
                      f"bajar el piso a {propuesta:.1%} recoge esa cosecha")
        if propuesta is not None:
            propuesta = max(PISO_DURO, propuesta)          # V3.9.8: piso duro, nunca por debajo de 2.0%
        if propuesta is not None and abs(propuesta - actual) > 1e-9:
            v36_exec("""INSERT INTO ajustes (clave, valor, estado, motivo, actualizado_utc) VALUES (?, ?, 'propuesto', ?, ?)
                        ON CONFLICT(clave) DO UPDATE SET valor = excluded.valor, estado = CASE WHEN ajustes.estado = 'aplicado'
                        AND ajustes.valor = excluded.valor THEN 'aplicado' ELSE 'propuesto' END, motivo = excluded.motivo,
                        actualizado_utc = excluded.actualizado_utc""", (clave, propuesta, motivo, now))
            salida.append(f"{g}: {motivo}.")
    return salida


def aprobar_todo() -> str:
    partes = []
    if meta_get("freno") == "on":
        meta_set("freno", "off")
        meta_set("freno_dd_aprobado", f"{curva_bankroll()[2]:.4f}")
        partes.append("Freno levantado: los montos vuelven al ritmo normal.")
    try:
        props = v36_rows("SELECT clave, valor FROM ajustes WHERE estado = 'propuesto'")
        for r in props:
            v36_exec("UPDATE ajustes SET estado = 'aplicado' WHERE clave = ?", (r["clave"],))
            partes.append(f"{r['clave'].split('|', 1)[1]}: piso aplicado en {float(r['valor']):.1%}.")
    except Exception as e:
        partes.append(f"No pude aplicar propuestas ({type(e).__name__}).")
    PISO_CACHE["ts"] = -1e9
    return "\n".join(partes) if partes else "No hay nada pendiente de aprobar."


# ---------------- La voz del radar ----------------

def _salud_rag():
    pide = []
    for sport, sc in RAG_SCORES.items():
        if len(sc) >= 10:
            prom = statistics.mean(sc[-200:])
            if prom < 0.35:
                pide.append(f"La biblioteca responde con fragmentos débiles en {liga_corta(sport)} (similitud {prom:.2f}): necesita más contenido de ese deporte.")
    return pide


def construir_voz() -> str:
    now = datetime.now(timezone.utc)
    try:
        todas = v36_rows("SELECT * FROM signals WHERE etiqueta IS NOT NULL")
    except Exception as e:
        return f"No pude leer el disco ({type(e).__name__})."
    hace24 = now - timedelta(hours=24)
    def cerr(r): return r["resultado"] in ("GANADA", "PERDIDA", "PUSH")
    ayer = [r for r in todas if cerr(r) and (parse_iso(r["settled_utc"] or "") or now - timedelta(days=9)) >= hace24]
    cos_ayer = [r for r in ayer if r["etiqueta"] == ETQ_COSECHA]
    bien, ajusta, tiempo, pide = [], [], [], []

    # Lo que salió bien
    if cos_ayer:
        s = _resumen(cos_ayer)
        if s["neto"] >= 0:
            bien.append(f"💵 Cosecha en las últimas 24 h: {s['g']}-{s['p']}-{s['pu']} · {s['neto']:+,.2f} USD ({s['neto_u']:+.2f} u).")
        else:
            ajusta.append(f"💵 Cosecha en las últimas 24 h: {s['g']}-{s['p']}-{s['pu']} · {s['neto']:+,.2f} USD. Es un día dentro de la varianza normal; el acumulado manda.")
    br, pico, dd = curva_bankroll()
    if br >= BANKROLL_USD:
        bien.append(f"Bankroll en ${br:,.2f} (empezó en ${BANKROLL_USD:,.2f}).")
    grupos = {}
    for r in todas:
        if r["categoria"] and cerr(r):
            grupos.setdefault(r["categoria"], []).append(r)
    mejores = sorted(((c, _resumen(rs)) for c, rs in grupos.items()),
                     key=lambda x: (-(x[1]["g"] + x[1]["p"] + x[1]["pu"]), -x[1]["neto_u"]))   # V3.9.9: muestra primero
    for c, s in [m for m in mejores if m[1]["neto_u"] > 0][:3]:
        if s["neto_u"] > 0:
            bien.append(f"{esc(c)}: {s['g']}-{s['p']}-{s['pu']} · {s['neto_u']:+.2f} u — aquí está la cosecha.")
    cierre_txt = lineas_cierre(todas)
    filtro_txt = lineas_filtro_categorias()

    # Calibración: lo que el radar ajusta solo
    for g, d in sorted(calibracion_grupos(force=True).items(), key=lambda x: -x[1]["n"]):
        if d["n"] < VOZ_MIN_N:
            tiempo.append(f"{g}: {d['n']:.0f} señales cerradas; el radar opinará con {VOZ_MIN_N}.")
            continue
        dif = d["wr"] - d["p_media"]
        txt = f"{g}: estimó {d['p_media']:.1%} y se ganó {d['wr']:.1%} en {d['n']:.0f}"
        n_vivo = int(round(CAL_CACHE.get("vivo", {}).get(g, {}).get("n", 0)))
        conf_g = n_vivo / (n_vivo + CAL_PRIOR_N)
        pendiente = f" ({texto_confianza(conf_g, n_vivo)})"
        if dif >= 0.01:
            bien.append(txt + f" — acierta más de lo que promete; el radar sube su probabilidad {d['ajuste'] * 100:+.1f} pts{pendiente}.")
        elif dif <= -0.01:
            ajusta.append(txt + f" — promete más de lo que da; el radar baja su probabilidad {d['ajuste'] * 100:+.1f} pts e invierte menos ahí{pendiente}.")
        else:
            bien.append(txt + " — bien calibrado.")
    try:
        for r in v36_rows("SELECT * FROM categorias WHERE estado = 'calibracion'"):
            ajusta.append(f"{esc(r['categoria'])} pasó a 🔍 ({r['n_cerradas']} cerradas, {float(r['neto_u'] or 0):+.2f} u).")
    except Exception:
        pass
    if meta_get("freno") == "on":
        ajusta.append(f"Freno activo: caída de {dd:.1%} desde ${pico:,.2f}. Montos a la mitad hasta tu /aprobar.")

    # Lo que el radar pide
    con_cierre = sum(1 for r in todas if cerr(r) and clv_de(r) is not None)
    n_cerr = sum(1 for r in todas if cerr(r))
    if n_cerr >= 10 and con_cierre / n_cerr < 0.5:
        pide.append(f"Midió el cierre en {con_cierre} de {n_cerr} señales: faltó Pinnacle o la línea al cierre en el resto.")
    pide += _salud_rag()
    left, spent = STATE.get("credits_left"), STATE.get("daily_credits_spent") or 0
    if left is not None and spent > 50:
        dias = left / spent
        if dias < 10:
            pide.append(f"Créditos de The Odds API: {left} al ritmo de {spent}/día alcanzan para ~{dias:.0f} días.")
    apagado = meta_get("apagado_txt")
    if apagado:
        pide.append(apagado)
        meta_set("apagado_txt", "")
    if STATE.get("rag_blocked"):
        pide.append(f"La biblioteca dijo NO a {STATE['rag_blocked']} señales desde el último reinicio (pasaron a 🔍 con su motivo).")

    lineas_piso, sin_piso, pisos = donde_empieza_la_cosecha()
    PISOS_DIA.clear()
    PISOS_DIA.update(pisos)
    pats = patrones()
    props = generar_propuestas()
    bien_c, sugiere = comparaciones(todas)
    bien += bien_c

    L = [f"🌾 <b>LA VOZ DEL RADAR · {datetime.now(ET_TZ).strftime('%d/%m/%Y')}</b>", ""]
    L += ["✅ <b>Lo que salió bien</b>"] + [f"• {x}" for x in (bien or ["Todavía no hay señales cerradas suficientes para celebrar; la cosecha se está sembrando."])]
    if filtro_txt:
        L += ["", "🚦 <b>Filtro por categoría (últimas 24 h)</b>"] + [f"• {x}" for x in filtro_txt]
    if cierre_txt:
        L += ["", "🎯 <b>Contra el cierre · CLV Operativo y CLV Sombras por separado</b> (vs Pinnacle sin margen)"] + [f"• {x}" for x in cierre_txt]
    contra_txt = lineas_lado_contrario()
    if contra_txt:
        L += ["", "🔄 <b>Regla del lado contrario (señales de 5%+)</b>"] + [f"• {x}" for x in contra_txt]
    capa_d_txt = lineas_capa_d()
    if capa_d_txt:
        L += ["", "🔑 <b>Doble Llave y variables (Capa D)</b>"] + [f"• {x}" for x in capa_d_txt]
    if ajusta:
        L += ["", "🔧 <b>Lo que el radar está ajustando</b>"] + [f"• {x}" for x in ajusta]
    if tiempo:
        L += ["", "⏳ <b>Lo que necesita tiempo</b>"] + [f"• {x}" for x in tiempo[:6]]
    if pide:
        L += ["", "🙋 <b>Lo que el radar pide</b>"] + [f"• {x}" for x in pide]
    h = resumen_historial()
    if h["n"]:
        L += ["", f"📦 <b>Experiencia previa</b> (medio peso): {h['n']} señales ({h['g']}-{h['p']}-{h['pu']}) · "
                  f"💵 {h['sg']}-{h['sp']} ({h['sroi']:+.1%})"]
    regla = medir_regla_spread20()
    if regla:
        L += ["", f"🧪 <b>Regla fija: spreads de más de {SPREAD_GRANDE:g} sin Pinnacle → 🔍</b>"] + [f"• {x}" for x in regla]
    if lineas_piso or sin_piso:
        L += ["", "📏 <b>Dónde empieza la cosecha</b>"] + [f"• {x}" for x in lineas_piso + sin_piso]
    if pats:
        L += ["", "🔎 <b>Patrones que el radar descubrió</b>"] + [f"• {x}" for x in pats]
    if sugiere:
        L += ["", "🧭 <b>Lo que el radar sugiere programar</b>"] + [f"• {x}" for x in sugiere]
    aprendio = lineas_aprendizaje(solo_cambios=True)      # V3.9.9: si no hubo movimientos, no se repite lo de las 4 AM
    if aprendio:
        L += ["", "🗺️ <b>Lo que el ecosistema aprendió anoche</b> (mapa vivo, Regla Maestra y pisos)"] + [f"• {x}" for x in aprendio]
    L += ["", f"⚖️ <b>Regla Maestra 360° · progreso</b> (sube con {RM_TXT}, {RM_BAJA_TXT})"]
    L += [f"• {x}" for x in lineas_progreso()]
    comb = lineas_combinadas()
    if comb:
        L += ["", "🎯 <b>Combinadas</b>"] + [f"• {x}" for x in comb]
    L += ["", f"{texto_escudo()}"]
    if props:
        cab = ("📐 <b>Pisos en camino</b> (se aplican solos en el cierre de las 4 AM, un paso por noche, piso duro "
               f"{PISO_DURO:.1%})" if PISOS_AUTO_ON else "📐 <b>Propuestas de piso</b> (responde /aprobar para aplicarlas)")
        L += ["", cab] + [f"• {x}" for x in props]
    lectura = lectura_ia(bien, ajusta, tiempo, pide + sugiere + pats, props + [re.sub("<[^>]+>", "", x) for x in lineas_piso]) if VOZ_IA else ""
    if lectura:
        L += ["", f"🧠 <b>Lectura del auditor</b>\n{esc(lectura)}"]
    return "\n".join(L)


def lectura_ia(bien, ajusta, tiempo, pide, props) -> str:
    if oai_client is None:
        return ""
    try:
        r = oai_client.chat.completions.create(
            model="gpt-4o-mini", temperature=0.2, max_tokens=220,
            messages=[
                {"role": "system", "content": "Eres el auditor de Real Harvest. Con SOLO los datos dados, escribe 2 frases en español sencillo, tono sereno, de liderazgo y plenitud, sin inventar números ni dar órdenes de invertir. Empieza por lo que funciona. Termina SIEMPRE con una línea nueva que empiece por 'Acción:' y diga UNA sola acción concreta de programación u observación para hoy, basada en los datos (por ejemplo, qué vertical vigilar o qué regla medir)."},
                {"role": "user", "content": json.dumps({"bien": bien, "ajusta": ajusta, "tiempo": tiempo[:6], "pide": pide, "propuestas": props}, ensure_ascii=False)},
            ],
        )
        return (r.choices[0].message.content or "").strip()
    except Exception as e:
        print(f"[VOZ IA] {type(e).__name__}: {e}")
        return ""



# ---------------- V3.7.1: comparaciones y sugerencias de programación (idea de Sandy) ----------------

def _flat(rows):
    """ROI a unidad fija (1 u por señal) para comparar áreas con la misma vara."""
    rows = [r for r in rows if r["resultado"] in ("GANADA", "PERDIDA", "PUSH")]
    if not rows:
        return 0, None, 0, 0
    neto, g, p = 0.0, 0, 0
    for r in rows:
        O = float(r["cuota_entrada"])
        if r["resultado"] == "GANADA":
            neto += O - 1.0; g += 1
        elif r["resultado"] == "PERDIDA":
            neto -= 1.0; p += 1
    return len(rows), neto / len(rows), g, p


def comparar_kelly(rows):
    """Núcleo (0.25x Kelly fijo) contra Kelly calibrado, sobre las mismas señales 💵 cerradas."""
    nucleo = calibrado = 0.0
    n = 0
    for r in rows:
        if r["etiqueta"] != ETQ_COSECHA or r["resultado"] not in ("GANADA", "PERDIDA", "PUSH"):
            continue
        O = float(r["cuota_entrada"])
        s_nuc = BANKROLL_USD * float(r["stake_pct"] or 0.0)
        s_cal = float(r["stake_usd"] or 0.0)
        k = (O - 1.0) if r["resultado"] == "GANADA" else (-1.0 if r["resultado"] == "PERDIDA" else 0.0)
        nucleo += s_nuc * k
        calibrado += s_cal * k
        n += 1
    return n, nucleo, calibrado


def comparaciones(todas):
    bien, sugiere = [], []
    n, nuc, cal = comparar_kelly(todas)
    if n:
        mejor = "el calibrado" if cal > nuc else ("el del núcleo" if nuc > cal else "empate")
        linea = f"Kelly en {n} señales 💵: con el del núcleo habrías ganado {nuc:+,.2f} USD; con el calibrado, {cal:+,.2f} USD. Va mejor {mejor}."
        (bien if max(nuc, cal) >= 0 else sugiere).append(linea)
        if n >= 30 and nuc > cal + 2:
            sugiere.append("El Kelly del núcleo supera al calibrado con 30+ señales: conviene volver al núcleo (variable KELLY_CALIBRADO=false en Render).")

    cerradas = [r for r in todas if r["resultado"] in ("GANADA", "PERDIDA", "PUSH")]
    # Por deporte
    por_liga = {}
    for r in cerradas:
        por_liga.setdefault(liga_corta(r["deporte"]), []).append(r)
    ligas = [(lg, *_flat(rs)) for lg, rs in por_liga.items()]
    ligas = [x for x in ligas if x[1] >= VOZ_MIN_N]
    if ligas:
        top = max(ligas, key=lambda x: x[2])
        if top[2] > 0:
            bien.append(f"El deporte que mejor rinde: {top[0]} ({top[3]}-{top[4]}, {top[2]:+.1%} por señal en {top[1]}).")
        low = min(ligas, key=lambda x: x[2])
        if low[2] < -0.03 and low[0] != top[0]:
            sugiere.append(f"{low[0]} va {low[2]:+.1%} por señal en {low[1]}: subir su piso o revisar sus fuentes afiladas.")
    # Favoritos contra underdogs
    fav = [r for r in cerradas if float(r["cuota_entrada"]) < 2.0]
    dog = [r for r in cerradas if float(r["cuota_entrada"]) >= 2.0]
    nf, rf, gf, pf = _flat(fav)
    nd, rd, gd, pd = _flat(dog)
    if nf >= VOZ_MIN_N and nd >= VOZ_MIN_N:
        lado = "cuotas negativas (favoritos)" if rf > rd else "cuotas positivas (underdogs)"
        if max(rf, rd) > 0:
            bien.append(f"Rinden más las {lado}: favoritos {gf}-{pf} ({rf:+.1%}) · underdogs {gd}-{pd} ({rd:+.1%}).")
        if min(rf, rd) < -0.03:
            peor = "underdogs" if rd < rf else "favoritos"
            sugiere.append(f"Los {peor} restan: pedir más ventaja mínima en ese lado.")
    # Lo que quedó en 🔍: ¿se está dejando cosecha?
    calib = [r for r in cerradas if r["etiqueta"] == ETQ_CALIB]
    alt = [r for r in calib if (r["alt_delta"] or 0) > 0]
    na, ra, ga, pa = _flat(alt)
    if na >= VOZ_MIN_N:
        if ra >= 0.03:
            sugiere.append(f"Las líneas alternativas en 🔍 van {ga}-{pa} ({ra:+.1%}): conviene programarlas como 💵.")
        elif ra < 0:
            bien.append(f"Bien apartadas: las líneas alternativas en 🔍 van {ra:+.1%}.")
    altas = [r for r in calib if float(r["roi_entrada"]) >= COSECHA_ROI_MAX and (r["alt_delta"] or 0) == 0]
    nh, rh_, gh, ph = _flat(altas)
    if nh >= VOZ_MIN_N:
        if rh_ >= 0.03:
            sugiere.append(f"Las ventajas de 5%+ en 🔍 van {gh}-{ph} ({rh_:+.1%}): ya merecen 💵.")
        else:
            bien.append(f"Bien apartadas: las ventajas de 5%+ en 🔍 van {rh_:+.1%}.")
    # Por mercado
    for fam in ("totals", "spreads", "h2h"):
        nm, rm, gm, pm = _flat([r for r in cerradas if r["market_fam"] == fam])
        if nm >= VOZ_MIN_N and rm is not None and rm < -0.04:
            sugiere.append(f"{fam.upper()} va {gm}-{pm} ({rm:+.1%}): revisar ese mercado antes de darle más peso.")
    return bien, sugiere



# ---------------- V3.7.2: dónde empieza la cosecha y patrones (idea de Sandy) ----------------

PISO_CORTES = [0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05]
PISO_MIN_N = int(os.getenv("PISO_MIN_N", "15"))
BANDAS_P = [(0.0, 0.45, "menos de 45%"), (0.45, 0.52, "45%–52%"), (0.52, 0.58, "52%–58%"), (0.58, 0.65, "58%–65%"), (0.65, 1.01, "65% o más")]
DIAS_ES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def _k(res, O):
    return (O - 1.0) if res == "GANADA" else (-1.0 if res == "PERDIDA" else 0.0)


def _datos_grupos():
    """(roi_estimado, p_estimada, cuota, resultado) por deporte|mercado: enviadas + sombra."""
    grupos = {}
    try:
        for r in v36_rows("SELECT deporte, market_fam, roi_entrada, p_ref_entrada, cuota_entrada, resultado FROM signals WHERE resultado IN ('GANADA','PERDIDA','PUSH')"):
            grupos.setdefault(grupo_de(r["deporte"], r["market_fam"] or ""), []).append(
                (float(r["roi_entrada"]), float(r["p_ref_entrada"] or 0), float(r["cuota_entrada"]), r["resultado"], 1.0))
        for r in v36_rows("SELECT deporte, fam, roi, p_ref, cuota, resultado FROM sombra WHERE resultado IN ('GANADA','PERDIDA','PUSH') AND COALESCE(origen, '') = ''"):
            grupos.setdefault(grupo_de(r["deporte"], r["fam"] or ""), []).append(
                (float(r["roi"]), float(r["p_ref"] or 0), float(r["cuota"]), r["resultado"], 1.0))
        for r in v36_rows("SELECT deporte, fam, roi, p_ref, cuota, resultado FROM historial WHERE resultado IN ('GANADA','PERDIDA','PUSH')"):
            grupos.setdefault(grupo_de(r["deporte"], r["fam"] or ""), []).append(
                (float(r["roi"]), float(r["p_ref"] or 0), float(r["cuota"]), r["resultado"], HIST_PESO))
    except Exception as e:
        print(f"[PISO] {type(e).__name__}: {e}")
    return grupos


def piso_rentable(filas):
    """Busca el corte de ventaja que deja más ganancia total por encima (con muestra suficiente)."""
    W = lambda f: f[4] if len(f) > 4 else 1.0          # peso: 1 en vivo, medio en experiencia previa
    mejor = None
    for c in PISO_CORTES:
        arriba = [f for f in filas if f[0] >= c]
        n_arr = sum(W(f) for f in arriba)
        if n_arr < PISO_MIN_N:
            continue
        tot = sum(W(f) * _k(f[3], f[2]) for f in arriba)
        if mejor is None or tot > mejor["total"] + 1e-9:
            abajo = [f for f in filas if f[0] < c]
            n_ab = sum(W(f) for f in abajo)
            mejor = {"corte": c, "total": tot, "n_arriba": n_arr, "roi_arriba": tot / n_arr,
                     "n_abajo": n_ab, "roi_abajo": (sum(W(f) * _k(f[3], f[2]) for f in abajo) / n_ab) if n_ab else None}
    if not mejor or mejor["total"] <= 0:
        return None
    dec = [f for f in filas if f[3] in ("GANADA", "PERDIDA") and f[1] > 0]
    if dec:
        wd = sum(W(f) for f in dec)
        mejor["p_media"] = sum(W(f) * f[1] for f in dec) / wd
        mejor["wr"] = sum(W(f) for f in dec if f[3] == "GANADA") / wd
    banda_txt = None
    mejor_b = None
    for lo, hi, txt in BANDAS_P:
        b = [f for f in filas if lo <= f[1] < hi]
        wb = sum(W(f) for f in b)
        if wb >= 10:
            r_ = sum(W(f) * _k(f[3], f[2]) for f in b) / wb
            if r_ > 0 and (mejor_b is None or r_ > mejor_b):
                mejor_b, banda_txt = r_, txt
    mejor["banda"] = banda_txt
    return mejor


def explicar_piso(g, info) -> str:
    t = f"<b>{g}: rentable desde {info['corte']:.1%}.</b> "
    if info["roi_abajo"] is not None and info["n_abajo"] >= 10:
        t += f"Por debajo van {info['roi_abajo']:+.1%} ({info['n_abajo']:.0f}); "
    t += ("d" if info["roi_abajo"] is not None and info["n_abajo"] >= 10 else "D") + f"esde {info['corte']:.1%} van {info['roi_arriba']:+.1%} por señal en {info['n_arriba']:.0f}. "
    if "p_media" in info:
        d = info["p_media"] - info["wr"]
        if d >= 0.01:
            t += (f"¿Por qué? Aquí el radar se pasa {d * 100:.1f} puntos en su estimación "
                  f"(dice {info['p_media']:.1%}, se gana {info['wr']:.1%}), así que necesita más margen para que la ventaja sea real. ")
        elif d <= -0.01:
            t += (f"¿Por qué? Aquí el radar se queda corto {abs(d) * 100:.1f} puntos (dice {info['p_media']:.1%}, se gana {info['wr']:.1%}): "
                  f"el mercado le da más de lo que calcula, y hasta una ventaja pequeña rinde. ")
        else:
            t += f"¿Por qué? Aquí el radar estima casi exacto ({info['p_media']:.1%} contra {info['wr']:.1%} real), así que una ventaja pequeña ya es verdadera. "
    if info.get("banda"):
        t += f"Rinde mejor con probabilidades de {info['banda']}."
    return t


def donde_empieza_la_cosecha():
    lineas, sin_piso, pisos = [], [], {}
    for g, filas in sorted(_datos_grupos().items(), key=lambda x: -len(x[1])):
        info = piso_rentable(filas)
        if info:
            lineas.append(explicar_piso(g, info))
            pisos[g] = info
        elif len(filas) >= PISO_MIN_N:
            sin_piso.append(f"{g}: con {len(filas)} señales todavía no aparece un corte que gane; el radar sigue observando.")
        else:
            sin_piso.append(f"{g}: {len(filas)} señales; necesita {PISO_MIN_N} por encima de un corte para opinar.")
    return lineas, sin_piso[:5], pisos


def patrones():
    """Lo que el radar descubre cada día: día de la semana, anticipación y fuente afilada."""
    try:
        rows = v36_rows("SELECT created_utc, commence_utc, fuente, cuota_entrada, resultado FROM signals WHERE resultado IN ('GANADA','PERDIDA','PUSH')")
    except Exception:
        return []
    dims = {"día": {}, "anticipación": {}, "fuente": {}}
    for r in rows:
        k = _k(r["resultado"], float(r["cuota_entrada"]))
        com, cre = parse_iso(r["commence_utc"] or ""), parse_iso(r["created_utc"] or "")
        if com:
            dims["día"].setdefault(DIAS_ES[com.astimezone(ET_TZ).weekday()], []).append(k)
        if com and cre:
            h = (com - cre).total_seconds() / 3600
            b = "menos de 3 h antes" if h < 3 else ("de 3 a 12 h antes" if h < 12 else "más de 12 h antes")
            dims["anticipación"].setdefault(b, []).append(k)
        fuente = (r["fuente"] or "").split(" (")[0] or "sin dato"
        dims["fuente"].setdefault(fuente, []).append(k)
    salida = []
    for nombre, cubos in dims.items():
        cubos = {c: v for c, v in cubos.items() if len(v) >= PISO_MIN_N}
        if len(cubos) < 2:
            continue
        stats = sorted(((c, sum(v) / len(v), len(v)) for c, v in cubos.items()), key=lambda x: -x[1])
        alto, bajo = stats[0], stats[-1]
        if alto[1] - bajo[1] >= 0.05:
            if nombre == "día":
                salida.append(f"Por día: rinde más el {alto[0]} ({alto[1]:+.1%} en {alto[2]}) y menos el {bajo[0]} ({bajo[1]:+.1%} en {bajo[2]}).")
            elif nombre == "anticipación":
                salida.append(f"Por momento de envío: rinde más {alto[0]} ({alto[1]:+.1%}) que {bajo[0]} ({bajo[1]:+.1%}). "
                              + ("Las líneas tempranas traen más valor." if "12" in alto[0] and "más" in alto[0] else "Las cuotas cercanas al partido son más confiables."))
            else:
                salida.append(f"Por fuente: {alto[0]} rinde {alto[1]:+.1%} y {bajo[0]} {bajo[1]:+.1%}: conviene dar más peso a {alto[0]}.")
    return salida



# =====================================================================
# V3.8 ÉLITE — EXPERIENCIA PREVIA (/importar) · REGLA SPREADS +20 · MEDICIÓN EN VIVO
# =====================================================================

SPREAD_GRANDE = float(os.getenv("SPREAD_GRANDE", "20"))
MOTIVO_SPREAD20 = "spread de más de 20 puntos sin Pinnacle (regla fija)"
HIST_PESO = float(os.getenv("HIST_PESO", "0.5"))     # la experiencia previa vale la mitad que una señal nueva
LIGA_IMPORT = {"NCAAB": "basketball_ncaab", "NBA": "basketball_nba", "NCAAW": "basketball_ncaaw",
               "NFL": "americanfootball_nfl", "NCAAF": "americanfootball_ncaaf", "NHL": "icehockey_nhl",
               "EPL": "soccer_epl", "LALIGA": "soccer_spain_la_liga", "SERIEA": "soccer_italy_serie_a",
               "UCL": "soccer_uefa_champs_league"}


def es_spread_grande(fam, linea, source) -> bool:
    try:
        return fam == "spreads" and linea is not None and abs(float(linea)) > SPREAD_GRANDE and not str(source).startswith("Pinnacle")
    except (TypeError, ValueError):
        return False


def v38_migrate():
    with DB_LOCK:
        conn = _db()
        try:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS historial (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, fila INTEGER, deporte TEXT, fam TEXT, evento TEXT,
                    seleccion TEXT, linea REAL, cuota REAL, roi REAL, p_ref REAL, alt_delta REAL, fuente TEXT,
                    resultado TEXT, estrella INTEGER, importado_utc TEXT
                )
            """)
            conn.commit()
        finally:
            conn.close()


def _pct(x) -> float:
    try:
        return float(str(x).replace("%", "").replace(",", ".").strip()) / 100
    except (TypeError, ValueError):
        return 0.0


def importar_historial_csv(texto: str) -> str:
    """Carga el CSV de señales cerradas (columnas de jugadas_rh.csv). Reemplaza el historial anterior."""
    import io
    filas = list(csv.DictReader(io.StringIO(texto)))
    faltan = {"Estado", "Cuota", "ROI", "Mercado", "Liga", "Seleccion"} - set(filas[0].keys() if filas else [])
    if faltan:
        return f"El archivo no tiene las columnas: {', '.join(sorted(faltan))}."
    ahora = datetime.now(timezone.utc).isoformat(timespec="seconds")
    regs = []
    for f in filas:
        est = (f.get("Estado") or "").strip().upper()
        if est not in ("GANADA", "PERDIDA", "PUSH"):
            continue
        try:
            am = int(str(f["Cuota"]).replace("+", "").strip())
        except ValueError:
            continue
        O = 1 + am / 100 if am > 0 else 1 + 100 / abs(am)
        roi = _pct(f.get("ROI"))
        nota = f.get("Nota") or ""
        m_alt = re.search(r"Alt Δ\s*([\d.]+)", nota)
        alt = float(m_alt.group(1)) if m_alt else 0.0
        sel = f.get("Seleccion") or ""
        m_l = re.search(r"([+-]?\d+(?:\.\d+)?)\s*$", sel)
        linea = float(m_l.group(1)) if m_l else None
        fam = (f.get("Mercado") or "").strip().lower()
        fuente = "Pinnacle (Power)" if "Pinnacle directo" in nota else "Multi-Sharp (Power)"
        estrella = (alt == 0 and not (fam == "h2h" and O < COSECHA_H2H_MIN_DEC)
                    and not es_spread_grande(fam, linea, fuente)
                    and bloqueo_perfil(fam, O, roi, linea) is None          # V3.9.3: mismas reglas que en vivo
                    and (COSECHA_ROI_MIN <= roi < COSECHA_ROI_MAX))
        deporte = LIGA_IMPORT.get((f.get("Liga") or "").strip().upper(), (f.get("Liga") or "").strip().lower())
        regs.append((int(f.get("Fila") or 0), deporte, fam, f.get("Evento") or "", sel, linea, round(O, 4), roi,
                     round((1 + roi) / O, 4), alt, fuente, est, int(estrella), ahora))
    if not regs:
        return "No encontré señales cerradas (GANADA/PERDIDA/PUSH) en el archivo."
    with DB_LOCK:
        conn = _db()
        try:
            conn.execute("DELETE FROM historial")
            conn.executemany(
                "INSERT INTO historial (fila, deporte, fam, evento, seleccion, linea, cuota, roi, p_ref, alt_delta, "
                "fuente, resultado, estrella, importado_utc) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)", regs)
            conn.commit()
        finally:
            conn.close()
    CAL_CACHE["ts"] = -1e9
    h = resumen_historial()
    return (f"📦 <b>Experiencia previa cargada</b>: {h['n']} señales ({h['g']}-{h['p']}-{h['pu']}).\n"
            f"• 💵 según V3.8: {h['sg']}-{h['sp']} · {h['sroi']:+.1%} por señal\n"
            f"• Cuenta con medio peso para calibración, pisos y patrones. No toca el bankroll ni el freno.")


def resumen_historial() -> dict:
    try:
        rows = v36_rows("SELECT cuota, resultado, estrella FROM historial")
    except Exception:
        rows = []
    def k(r):
        O = float(r["cuota"])
        return (O - 1) if r["resultado"] == "GANADA" else (-1.0 if r["resultado"] == "PERDIDA" else 0.0)
    est = [r for r in rows if r["estrella"]]
    return {"n": len(rows), "g": sum(r["resultado"] == "GANADA" for r in rows),
            "p": sum(r["resultado"] == "PERDIDA" for r in rows), "pu": sum(r["resultado"] == "PUSH" for r in rows),
            "sg": sum(r["resultado"] == "GANADA" for r in est), "sp": sum(r["resultado"] == "PERDIDA" for r in est),
            "sroi": (sum(k(r) for r in est) / len(est)) if est else 0.0}


def descargar_archivo_telegram(file_id: str) -> bytes:
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getFile?file_id={urllib.parse.quote(file_id)}"
    with urllib.request.urlopen(url, timeout=30) as r:
        ruta = json.loads(r.read().decode("utf-8"))["result"]["file_path"]
    with urllib.request.urlopen(f"https://api.telegram.org/file/bot{TELEGRAM_BOT_TOKEN}/{ruta}", timeout=60) as r:
        return r.read()


def medir_regla_spread20() -> list[str]:
    """Cómo rinden en vivo las señales que la regla fija mandó a 🔍 (a 1 unidad cada una)."""
    salida = []
    try:
        vivas = v36_rows("SELECT cuota_entrada, resultado FROM signals WHERE regla = 'spread20' AND resultado IN ('GANADA','PERDIDA','PUSH')")
        abiertas = v36_rows("SELECT COUNT(*) AS c FROM signals WHERE regla = 'spread20' AND resultado IS NULL")[0]["c"]
        hist = v36_rows("SELECT cuota, resultado, linea, fam, fuente FROM historial WHERE fam = 'spreads'")
    except Exception:
        return salida
    def k(O, res):
        return (O - 1) if res == "GANADA" else (-1.0 if res == "PERDIDA" else 0.0)
    if vivas:
        u = sum(k(float(r["cuota_entrada"]), r["resultado"]) for r in vivas)
        g = sum(r["resultado"] == "GANADA" for r in vivas)
        p = sum(r["resultado"] == "PERDIDA" for r in vivas)
        txt = f"En vivo: {g}-{p} ({len(vivas)} cerradas, {abiertas} abiertas) · {u / len(vivas):+.1%} por señal"
        if len(vivas) >= 15 and u / len(vivas) >= 0.03:
            txt += " — la regla está apartando cosecha: conviene revisarla."
        elif u < 0:
            txt += " — la regla está protegiendo el bankroll."
        salida.append(txt)
    else:
        salida.append(f"En vivo: todavía sin señales cerradas ({abiertas} abiertas).")
    hs = [r for r in hist if es_spread_grande("spreads", r["linea"], r["fuente"])]
    if hs:
        g = sum(r["resultado"] == "GANADA" for r in hs)
        p = sum(r["resultado"] == "PERDIDA" for r in hs)
        salida.append(f"Experiencia previa: {g}-{p} en {len(hs)} señales de este tipo.")
    return salida


# ---------------- Comandos y tareas de fondo ----------------


# =====================================================================
# V3.8.2 ÉLITE — CITAS DE CIERRE · CLV REAL (ideas de Sandy)
# =====================================================================

CITAS_ON = os.getenv("CITAS_CIERRE", "true").lower() == "true"
CITA_MIN_1 = int(os.getenv("CITA_CIERRE_MIN", "10"))     # primera cita: minutos antes del inicio
CITA_MIN_2 = int(os.getenv("CITA_CIERRE_MIN2", "3"))     # segundo intento si faltó Pinnacle o la línea
CIERRE_MAX_AGE = int(os.getenv("CIERRE_MAX_AGE_SEC", "900"))
V382_COLS = {"clv_pct": "REAL", "linea_cierre": "REAL", "fuente_cierre": "TEXT", "p_cierre_fair": "REAL"}


def _columnas(tabla: str) -> set:
    return {r["name"] for r in v36_rows(f"PRAGMA table_info({tabla})")}


def v382_migrate():
    v36_exec("""CREATE TABLE IF NOT EXISTS citas_cierre (
        sig TEXT, tipo TEXT, deporte TEXT, event_id TEXT, commence_utc TEXT, mercado TEXT, fam TEXT,
        seleccion TEXT, linea REAL, cuota REAL, intento INTEGER DEFAULT 0, estado TEXT DEFAULT 'pendiente',
        nota TEXT, hecho_utc TEXT, PRIMARY KEY (sig, tipo))""")
    v36_exec("CREATE INDEX IF NOT EXISTS idx_citas_estado ON citas_cierre(estado, commence_utc)")
    v36_exec("""CREATE TABLE IF NOT EXISTS eventos_cat (
        id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT, categoria TEXT, accion TEXT, n INTEGER, clv REAL, neto REAL)""")
    for tabla, extra in (("signals", {}), ("sombra", {"cuota_cierre": "REAL"})):
        cols = _columnas(tabla)
        for c, t in {**V382_COLS, **extra}.items():
            if c not in cols:
                v36_exec(f"ALTER TABLE {tabla} ADD COLUMN {c} {t}")
    # Señales abiertas de antes de esta versión: también reciben su cita
    ahora = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for r in v36_rows("SELECT * FROM signals WHERE resultado IS NULL AND clv_pct IS NULL AND commence_utc > ?", (ahora,)):
        agendar_cita("s", r["sig_id"], r["deporte"], r["event_id"], r["commence_utc"], r["mercado"],
                     r["market_fam"], r["seleccion"], r["linea"], r["cuota_entrada"])


def agendar_cita(tipo, sig, sport, event_id, commence_utc, mercado, fam, seleccion, linea, cuota):
    if not CITAS_ON or is_period_market(mercado):
        return
    try:
        v36_exec("""INSERT OR IGNORE INTO citas_cierre (sig, tipo, deporte, event_id, commence_utc, mercado, fam,
                    seleccion, linea, cuota) VALUES (?,?,?,?,?,?,?,?,?,?)""",
                 (sig, tipo, sport, event_id, commence_utc, mercado, fam, seleccion, linea, float(cuota)))
    except Exception as e:
        print(f"[CITAS] agendar: {type(e).__name__}: {e}")


def clv_de(r):
    """CLV real (%): la del cierre si existe; si no, el dato anterior en puntos de probabilidad."""
    keys = r.keys()
    if "clv_pct" in keys and r["clv_pct"] is not None:
        return float(r["clv_pct"])
    if "clv_novig_pct" in keys and r["clv_novig_pct"] is not None:
        return float(r["clv_novig_pct"])
    return None


def _mercado_cierre(ev: dict, mkey: str, fam: str, sel: str, linea):
    """Arma las salidas del mercado en la línea de entrada, para medir el cierre justo ahí."""
    if fam == "totals" and linea is not None:
        otro = "Under" if sel == "Over" else "Over"
        return [{"name": sel, "point": linea}, {"name": otro, "point": linea}]
    if fam == "spreads" and linea is not None:
        home, away = ev.get("home_team"), ev.get("away_team")
        otro = home if sel == away else away
        return [{"name": sel, "point": linea}, {"name": otro, "point": -float(linea)}]
    if fam == "h2h":
        for b in ev.get("bookmakers", []):
            for m in b.get("markets", []):
                if m.get("key") == mkey and m.get("outcomes"):
                    return [{"name": o["name"]} for o in m["outcomes"]]
    return None


def cierre_justo(sport: str, ev: dict, mkey: str, fam: str, sel: str, linea, now_utc: datetime):
    """Probabilidad justa al cierre en la línea de entrada (Pinnacle/afiladas/consenso sin margen).
    Si la línea se movió, la proyecta con el mismo cálculo de líneas alternativas."""
    salidas = _mercado_cierre(ev, mkey, fam, sel, linea)
    if not salidas:
        return None
    books = {b["key"]: b for b in ev.get("bookmakers", []) if b.get("key")}
    ref = build_reference_map(sport, {"key": mkey, "outcomes": salidas}, now_utc, books, now_utc,
                              age_override=CIERRE_MAX_AGE, skew_override=CIERRE_MAX_AGE)
    clave = outcome_key({"name": sel, "point": linea} if linea is not None else {"name": sel})
    if clave not in ref:
        return None
    p, fuente, _, _, delta = ref[clave]
    linea_c = None
    for bk in ["pinnacle"] + [b for b in SHARP_BOOKS if b != "pinnacle"]:
        for m in (books.get(bk) or {}).get("markets", []):
            if m.get("key") == mkey:
                for o in m.get("outcomes", []):
                    if o.get("name") == sel and o.get("point") is not None:
                        linea_c = float(o["point"])
        if linea_c is not None:
            break
    cuota_hrb = None
    for bk in TARGET_BOOKS:
        for m in (books.get(bk) or {}).get("markets", []):
            if m.get("key") == mkey:
                for o in m.get("outcomes", []):
                    try:
                        if outcome_key(o) == clave:
                            cuota_hrb = float(o["price"])
                    except Exception:
                        pass
    return {"p": p, "fuente": fuente, "linea": linea_c, "cuota_hrb": cuota_hrb, "delta": delta}


def _guardar_cierre(r, c, ahora: str):
    O = float(r["cuota"])
    clv = c["p"] * O - 1.0                       # CLV real: lo que vale la entrada al precio justo del cierre
    if r["tipo"] == "s":
        fila = v36_rows("SELECT p_novig_entrada, cuota_entrada FROM signals WHERE sig_id = ?", (r["sig"],))
        p_ent = float(fila[0]["p_novig_entrada"]) if fila and fila[0]["p_novig_entrada"] is not None else 1.0 / O
        clv_price = (O / c["cuota_hrb"] - 1.0) if c["cuota_hrb"] else None
        v36_exec("""UPDATE signals SET status = 'CLOSED', cuota_cierre = ?, p_cierre_novig = ?, clv_novig_pct = ?,
                    clv_price_pct = ?, closed_utc = ?, clv_pct = ?, linea_cierre = ?, fuente_cierre = ?, p_cierre_fair = ?
                    WHERE sig_id = ?""",
                 (c["cuota_hrb"], round(c["p"], 4), round(c["p"] - p_ent, 4),
                  round(clv_price, 4) if clv_price is not None else None, ahora, round(clv, 4),
                  c["linea"], c["fuente"], round(c["p"], 4), r["sig"]))
    else:
        tabla = "flujo" if r["tipo"] == "f" else "sombra"      # V3.9.9: el Flujo Puro mide su cierre igual
        v36_exec(f"""UPDATE {tabla} SET clv_pct = ?, linea_cierre = ?, fuente_cierre = ?, p_cierre_fair = ?, cuota_cierre = ?
                    WHERE sig = ?""", (round(clv, 4), c["linea"], c["fuente"], round(c["p"], 4), c["cuota_hrb"], r["sig"]))


def procesar_citas(now_utc: datetime | None = None) -> int:
    if not CITAS_ON:
        return 0
    now_utc = now_utc or datetime.now(timezone.utc)
    ahora = now_utc.isoformat(timespec="seconds")
    try:
        pendientes = v36_rows("SELECT * FROM citas_cierre WHERE estado = 'pendiente'")
    except Exception as e:
        print(f"[CITAS] lectura: {type(e).__name__}: {e}")
        return 0
    por_deporte = {}
    for r in pendientes:
        com = parse_iso(r["commence_utc"] or "")
        if com is None:
            continue
        mins = (com - now_utc).total_seconds() / 60.0
        if mins < -2:
            v36_exec("UPDATE citas_cierre SET estado = 'sin_cierre', nota = ?, hecho_utc = ? WHERE sig = ? AND tipo = ?",
                     ("el partido empezó antes de la cita", ahora, r["sig"], r["tipo"]))
            continue
        if mins <= (CITA_MIN_1 if (r["intento"] or 0) == 0 else CITA_MIN_2):
            por_deporte.setdefault(r["deporte"], []).append(r)
    hechas = 0
    for sport, filas in por_deporte.items():
        ids = sorted({r["event_id"] for r in filas})
        mercados = sorted({r["mercado"] for r in filas})
        books = list(dict.fromkeys(TARGET_BOOKS + SHARP_BOOKS + REF_BOOKS))[:10]
        try:
            data = api_get(f"/sports/{sport}/odds", {
                "eventIds": ",".join(ids), "markets": ",".join(mercados),
                "bookmakers": ",".join(books), "oddsFormat": "decimal"}, expected_cost=len(mercados))
        except Exception as e:
            print(f"[CITAS] {sport}: {type(e).__name__}: {e}")
            continue
        evs = {e.get("id"): e for e in data or []}
        for r in filas:
            c = None
            ev = evs.get(r["event_id"])
            if ev:
                try:
                    c = cierre_justo(sport, ev, r["mercado"], r["fam"], r["seleccion"], r["linea"], now_utc)
                except Exception as e:
                    print(f"[CITAS] cálculo: {type(e).__name__}: {e}")
            if c:
                _guardar_cierre(r, c, ahora)
                v36_exec("UPDATE citas_cierre SET estado = 'hecha', hecho_utc = ? WHERE sig = ? AND tipo = ?",
                         (ahora, r["sig"], r["tipo"]))
                hechas += 1
            elif (r["intento"] or 0) == 0:
                v36_exec("UPDATE citas_cierre SET intento = 1 WHERE sig = ? AND tipo = ?", (r["sig"], r["tipo"]))
            else:
                v36_exec("UPDATE citas_cierre SET estado = 'sin_cierre', nota = ?, hecho_utc = ? WHERE sig = ? AND tipo = ?",
                         ("sin Pinnacle ni consenso confiable al cierre", ahora, r["sig"], r["tipo"]))
        data = evs = None                     # V3.9.9.1: suelta la respuesta de las citas apenas se procesa
    if hechas:
        try:
            fila = v36_rows("SELECT COUNT(*) AS n, AVG(clv_pct) AS a FROM signals WHERE clv_pct IS NOT NULL")[0]
            STATE["clv_captured"] = int(fila["n"] or 0)
            STATE["clv_avg_pct"] = round(float(fila["a"] or 0.0) * 100.0, 2)
        except Exception:
            pass
        print(f"[CITAS] {hechas} cierres medidos.")
    return hechas


def _linea_clv(nombre: str, clvs: list) -> str:
    n = len(clvs)
    pos = sum(1 for x in clvs if x > 0)
    return f"{nombre}: le ganó al cierre en {pos} de {n} · CLV promedio {statistics.mean(clvs) * 100:+.2f}%"


def lineas_cierre(todas) -> list:
    """CLV real por tipo: últimas 24 h y acumulado."""
    L = []
    hace24 = (datetime.now(timezone.utc) - timedelta(hours=24)).isoformat(timespec="seconds")
    try:
        som = v36_rows("SELECT clv_pct, created_utc FROM sombra WHERE clv_pct IS NOT NULL AND COALESCE(origen, '') = ''")
        sin = v36_rows("SELECT COUNT(*) AS n FROM citas_cierre WHERE estado = 'sin_cierre' AND hecho_utc >= ?", (hace24,))[0]["n"]
    except Exception:
        som, sin = [], 0
    def con(rows, etq=None):
        return [r for r in rows if (etq is None or r["etiqueta"] == etq) and "clv_pct" in r.keys() and r["clv_pct"] is not None]
    for titulo, filtro in (("Últimas 24 h", lambda r: (r["closed_utc"] or "") >= hace24), ("Acumulado", lambda r: True)):
        partes = []
        val = [r for r in con(todas, ETQ_COSECHA) if filtro(r)]
        mon = [r for r in con(todas, ETQ_CALIB) if filtro(r)]
        sh = [r for r in som if titulo == "Acumulado" or (r["created_utc"] or "") >= hace24]
        if val or mon:
            partes.append(_linea_clv("CLV Operativo (💵+🔍)", [float(r["clv_pct"]) for r in val + mon]))
        if val:
            partes.append(_linea_clv("💵 Cosecha", [float(r["clv_pct"]) for r in val]))
        if mon:
            partes.append(_linea_clv("❄️ Invernal", [float(r["clv_pct"]) for r in mon]))
        if sh:
            partes.append(_linea_clv("CLV Sombras (bajo el piso, aparte)", [float(r["clv_pct"]) for r in sh]))
        if partes:
            L.append(f"<b>{titulo}</b>: " + " | ".join(partes))
    if sin:
        L.append(f"Sin cierre confiable en {sin} (faltó Pinnacle o el partido empezó antes); no se inventa el dato.")
    sh_all = [float(r["clv_pct"]) for r in som]
    if len(sh_all) >= VOZ_MIN_N and statistics.mean(sh_all) > 0:
        L.append("Las sombras le ganan al cierre en promedio: el piso podría estar dejando cosecha afuera.")
    return L


def lineas_filtro_categorias() -> list:
    hace24 = (datetime.now(timezone.utc) - timedelta(hours=24)).isoformat(timespec="seconds")
    try:
        evs = v36_rows("SELECT * FROM eventos_cat WHERE ts >= ? ORDER BY ts", (hace24,))
    except Exception:
        return []
    L = []
    for e in evs:
        clv = f"{float(e['clv']) * 100:+.2f}%" if e["clv"] is not None else "sin dato"
        datos = f"{e['n']} cerradas · CLV {clv} · balance {float(e['neto'] or 0):+.2f} u"
        if e["accion"] == "pausa":
            L.append(f"⏸️ {esc(e['categoria'])} pasó a ❄️ invernal ({datos}). Sus señales siguen llegando para observarlas.")
        else:
            L.append(f"▶️ {esc(e['categoria'])} volvió a 💵 cosecha ({datos}).")
    return L


# =====================================================================
# V3.9 ÉLITE — DOBLE LLAVE (ideas de Sandy)
#   Capa A: contexto estructural automático (ESPN, $0): ritmo, descanso, gira, altitud, TV nacional,
#           duelo de conferencia y velocidad de línea.
#   Capa B: auditor proactivo con búsqueda web (Protocolo V10.12 + variables sumadas), en segundo plano:
#           la alerta sale al instante y se actualiza con el veredicto.
#   Capa C: 💵 → 💵💵 DOBLE LLAVE cuando precio y realidad coinciden.
#   Capa D: cada etiqueta se guarda y se mide con resultado y CLV en la voz de las 9 AM.
#   Alternativas NCAAB (Δ ≤ 1.5) suben a 💵 con tope Micro hasta que la Capa D las confirme en vivo.
# =====================================================================
import queue as _queue

ALT_COSECHA_ON = os.getenv("ALT_COSECHA", "true").lower() == "true"
ALT_MAX_COSECHA = float(os.getenv("ALT_MAX_COSECHA", "1.5"))
ALT_CONFIRMA_N = int(os.getenv("ALT_CONFIRMA_N", "50"))
MOTIVO_ALT39 = "alternativa NCAAB ≤ 1.5 pts (V3.9, tope Micro hasta confirmar)"
# V3.9.9.2 · 📐 Compuerta Alt-Line (decisión de Sandy, 12 dic). Radiografía del Laboratorio:
#   alternativas 35-21 (+19.8%, CLV +3.67%) · Δ ≤ 1.5: 22-9 · Δ 1.5–2.5: 9-5 (+20.6%) · Δ > 2.5: 4-7 → sigue en 🔍.
ALT_COMPUERTA_ON = os.getenv("ALT_COMPUERTA", "true").lower() == "true"
ALT_MAX_COMPUERTA = float(os.getenv("ALT_MAX_COMPUERTA", "2.5"))
MOTIVO_ALT_COMPUERTA = "📐 Compuerta Alt-Line abierta (Regla Maestra 360°)"


def compuerta_alt_abierta() -> bool:
    """V3.9.9.2: la compuerta está abierta mientras el módulo ALT esté en 💵 por la Regla Maestra."""
    return ALT_COMPUERTA_ON and modulo_estado("ALT") == "COSECHA"

CAPA_A_ON = os.getenv("CAPA_A", "true").lower() == "true"
CAPA_A_INICIO = os.getenv("CAPA_A_INICIO", "2026-11-02")
CAPA_B_ON = os.getenv("CAPA_B", "true").lower() == "true"
CAPA_B_MODEL = os.getenv("CAPA_B_MODEL", "gpt-4o-mini")
CAPA_B_MAX_DIA = int(os.getenv("CAPA_B_MAX_DIA", "150"))   # V3.9.9: techo 150 por defecto
CAPA_B_RESERVA_VALIDADAS = int(os.getenv("CAPA_B_RESERVA", "10"))
CAPA_B_MONITOREO = os.getenv("CAPA_B_MONITOREO", "true").lower() == "true"
VOZ_ETQ_MIN = int(os.getenv("VOZ_ETIQUETA_MIN", "5"))
CAPA_B_BIBLIOTECA = os.getenv("CAPA_B_BIBLIOTECA", "true").lower() == "true"
CAPA_B_FRAGMENTOS = int(os.getenv("CAPA_B_FRAGMENTOS", "8"))
ETQ_DOBLE = "💵💵 COSECHA DOBLE LLAVE"

TV_NACIONAL = {"ESPN", "ESPN2", "ESPNU", "ESPNEWS", "ABC", "CBS", "CBSSN", "CBS SPORTS NETWORK", "FOX", "FS1", "FS2",
               "TNT", "TBS", "TRUTV", "NBC", "USA NET", "USA", "PEACOCK", "BTN", "SECN", "SEC NETWORK", "ACCN", "ACC NETWORK"}
ALTITUD = {"air force falcons", "wyoming cowboys", "colorado buffaloes", "colorado state rams", "denver pioneers",
           "northern colorado bears", "new mexico lobos", "utah utes", "byu cougars", "utah state aggies",
           "weber state wildcats", "utah valley wolverines", "montana state bobcats", "northern arizona lumberjacks",
           "idaho state bengals", "nevada wolf pack"}

V39_STATE = {"espn_ultimo": 0.0, "espn_backfill": False, "alt_cache": {}, "b_dia": None, "b_usadas": 0}
LAST_P = {}
LAST_DP = {}
CAPA_B_COLA = _queue.Queue()

VARIABLES_B = [
    ("lesiones", "bajas confirmadas, jugadores en duda, regresos recientes"),
    ("rotaciones", "cambios de rotación, restricción de minutos, impacto de la banca"),
    ("incentivos", "metas estadísticas o bonos (solo profesionales; en NCAAB normalmente no aplica)"),
    ("presion_reputacional", "presión mediática o institucional tras resultados adversos"),
    ("rivalidad", "revancha directa o clásico que eleve la intensidad"),
    ("patron_coach", "cómo maneja el coach este tramo del calendario año tras año"),
    ("memoria_jugador", "cómo responden las figuras ante este rival, escenario o semana"),
    ("espectaculo_taquilla", "horario estelar, TV nacional, estadio lleno, marcas o patrocinios"),
    ("altitud_cancha", "altura o cancha de visitante difícil"),
    ("viaje_zona_horaria", "distancia recorrida y cambio de zona horaria"),
    ("partido_trampa", "partido antes o después de un rival grande"),
    ("continuidad_plantel", "porcentaje de minutos que regresan, llegadas por transferencia"),
    ("coach_nuevo", "coach nuevo o interino que rompe patrones previos"),
    ("torneo_neutral", "torneo de cancha neutral con partidos seguidos"),
    ("arbitros", "tendencia de faltas del cuerpo arbitral asignado"),
    ("dependencia_triple", "equipos que dependen del tiro de 3 (más varianza)"),
    ("examenes", "período de exámenes finales u otra distracción académica"),
    ("movimiento_linea", "movimiento de la línea desde la apertura y dinero afilado"),
    ("otra", "cualquier otra anomalía real que detectes"),
]


def v39_migrate():
    v36_exec("""CREATE TABLE IF NOT EXISTS espn_juegos (
        game_id TEXT PRIMARY KEY, fecha TEXT, inicio_utc TEXT, home TEXT, away TEXT, hs REAL, as_ REAL,
        completado INTEGER, neutral INTEGER, conferencia INTEGER, tv TEXT)""")
    v36_exec("CREATE INDEX IF NOT EXISTS idx_espn_fecha ON espn_juegos(fecha)")
    v36_exec("""CREATE TABLE IF NOT EXISTS senal_etiquetas (
        sig TEXT, capa TEXT, variable TEXT, valor TEXT, confianza TEXT, fuente TEXT, dato TEXT, ts TEXT,
        PRIMARY KEY (sig, capa, variable))""")
    v36_exec("""CREATE TABLE IF NOT EXISTS llave2 (
        sig TEXT PRIMARY KEY, rh_id TEXT, veredicto TEXT, confianza TEXT, submercado TEXT, resumen TEXT,
        busqueda TEXT, crudo TEXT, ts TEXT)""")
    cols = _columnas("signals")
    for c, t in (("doble_llave", "INTEGER"), ("llave2", "TEXT"), ("alt_tope_micro", "INTEGER")):
        if c not in cols:
            v36_exec(f"ALTER TABLE signals ADD COLUMN {c} {t}")


# =====================================================================
# V3.9.3 — LADO CONTRARIO EN SOMBRA · IDs CONSECUTIVOS · ALERTA DE 5 LÍNEAS (ideas de Sandy)
# =====================================================================
ICONO_DEPORTE = {"basketball": "🏀", "americanfootball": "🏈", "icehockey": "🏒", "soccer": "⚽", "baseball": "⚾"}
NIVEL_CORTO = {"micro": "🌱 NIVEL MICRO", "base": "🌾 NIVEL BASE", "alto": "⚡ NIVEL ALTO", "elite": "🔥 NIVEL ÉLITE"}
TG_MAX = 4000
ID_LOCK = threading.Lock()


def v393_migrate():
    if "origen" not in _columnas("sombra"):
        v36_exec("ALTER TABLE sombra ADD COLUMN origen TEXT")
    if "tg_msg_id" not in _columnas("signals"):
        v36_exec("ALTER TABLE signals ADD COLUMN tg_msg_id INTEGER")
    if meta_get("rh_seq") is None:
        # arranca después de la última señal con ID, para que la numeración siga sin saltos
        n = int(v36_rows("SELECT COUNT(*) AS c FROM signals WHERE rh_id IS NOT NULL")[0]["c"] or 0)
        meta_set("rh_seq", n)


def tomar_rh_id() -> str:
    """ID consecutivo global (#0001, #0002…), guardado en el disco: sobrevive reinicios."""
    with ID_LOCK:
        n = int(meta_get("rh_seq", "0") or 0) + 1
        meta_set("rh_seq", n)
        return f"RH-{n:04d}"


def devolver_rh_id(rh_id: str):
    """Si Telegram no aceptó el mensaje, el número vuelve a quedar libre (no deja huecos)."""
    with ID_LOCK:
        try:
            n = int(str(rh_id).split("-")[-1])
            if int(meta_get("rh_seq", "0") or 0) == n:
                meta_set("rh_seq", n - 1)
        except ValueError:
            pass


def id_visible(rh_id: str) -> str:
    return "#" + str(rh_id).split("-")[-1] if rh_id else "#—"


def hora_inicio_miami(commence: datetime) -> str:
    """Hora en que EMPIEZA el partido, en hora de Miami (cambia sola con el horario de verano)."""
    d = commence.astimezone(ET_TZ)
    return f"{d:%d/%m} · {int(d.strftime('%I'))}:{d:%M} {d:%p} (hora Miami)"


def icono_deporte(sport: str) -> str:
    return ICONO_DEPORTE.get(sport.split("_")[0], "🎯")


RANGO_TXT = {"micro": "2.5–3.4%", "base": "3.5–7.9%", "alto": "8–17.9%", "elite": "18%+"}


def armar_mensaje_texto(bloques: list) -> str:
    """V3.9.6: bloques 1-6 · 7 · 8 · 9 · 10 separados por un renglón en blanco. Si pasa el límite de Telegram,
    quita líneas enteras del bloque 8 (técnico) — nunca toca la ejecución, la Llave 2 ni las insignias."""
    bloques = [list(b) for b in bloques]
    while True:
        msg = "\n\n".join("\n".join(b) for b in bloques if b)
        if len(msg) <= TG_MAX or len(bloques[2]) <= 1:
            return msg[:TG_MAX]
        bloques[2].pop(0 if len(bloques[2]) > 2 else -1)


def texto_llave2_guardada(sig: str) -> list:
    """V3.9.6: una actualización muestra en texto la Llave 2 que ya tenía la señal original."""
    l2 = llave2_guardada(sig)
    if not l2:
        return ["🔑 <b>Llave 2:</b> se mantiene la lectura de la señal original."]
    icono = {"CONFIRMA": "✅", "NEUTRAL": "➖", "CONTRADICE": "⛔", "SIN COBERTURA": "⬜"}.get(l2["veredicto"], "➖")
    L = [f"🔑 <b>LLAVE 2 · {icono} {esc(str(l2['veredicto']))}</b> (confianza {esc(str(l2['confianza']))}) · "
         f"se mantiene la lectura de la señal original"]
    if l2.get("resumen"):
        L.append(f"• {esc(str(l2['resumen'])[:400])}")
    L.append(f"• Variables: {l2['n_fuente']} con fuente (a favor {l2['a_favor']} · en contra {l2['en_contra']} · "
             f"neutrales {l2['neutrales']})")
    if l2.get("submercado"):
        L.append(f"• Submercado a vigilar: {esc(str(l2['submercado']))}")
    return L


def armar_mensaje(arriba: list, medio: list, abajo: list) -> str:
    """Bloques separados solo por un renglón en blanco. Si pasa el límite de Telegram, quita líneas
    enteras del final del bloque de abajo (nunca corta una etiqueta HTML ni el bloque de ejecución)."""
    abajo = list(abajo)
    while True:
        partes = ["\n".join(arriba), "\n".join(medio)] + (["\n".join(abajo)] if abajo else [])
        msg = "\n\n".join(p for p in partes if p)
        if len(msg) <= TG_MAX or not abajo:
            return msg[:TG_MAX] if len(msg) > TG_MAX else msg
        abajo.pop(-2 if len(abajo) > 1 and abajo[-1].startswith("🔑") else -1)


def registrar_contrario(sport, ev, tmarket, mkey, fam, key_out, references, now_utc, rh_id_origen):
    """V3.9.3 (regla del lado contrario de Sandy): cuando el radar ve 5%+ de ventaja, guarda el otro lado
    del mismo mercado como sombra: se liquida y se le mide el cierre, sin invertir."""
    outs = tmarket.get("outcomes", [])
    if len(outs) != 2 or is_period_market(mkey):
        return None
    try:
        otro = next(o for o in outs if outcome_key(o) != key_out)
        O2 = float(otro["price"])
        ref = references.get(outcome_key(otro))
        p2 = float(ref[0]) if ref else 1.0 - float(references[key_out][0])
        q2 = estimate_push_prob(mkey, otro.get("point")) or 0.0
        roi2 = (1.0 - q2) * (p2 * O2 - 1.0)
        sig = f"contra|{ev['id']}|{mkey}|{otro['name']}|{otro.get('point')}"
        v36_exec(
            "INSERT OR IGNORE INTO sombra (sig, created_utc, event_id, deporte, juego, commence_utc, mercado, fam, "
            "seleccion, linea, cuota, p_ref, roi, piso, origen) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (sig, now_utc.isoformat(timespec="seconds"), ev["id"], sport, f"{ev['away_team']} @ {ev['home_team']}",
             ev["commence_time"], mkey, fam, otro["name"], otro.get("point"), round(O2, 4), round(p2, 4),
             round(roi2, 4), 0.0, rh_id_origen or ""),
        )
        agendar_cita("h", sig, sport, ev["id"], ev["commence_time"], mkey, fam, otro["name"], otro.get("point"), O2)
        return otro, O2, roi2
    except Exception as e:
        print(f"[CONTRARIO] {type(e).__name__}: {e}")
        return None


def alertar_espejo(sport, ev, mkey, fam, otro, O2, roi2, rh_id_origen) -> bool:
    """V4.3 · 🪞 ESPEJO (Regla Maestra 360°): el lado contrario de esta vertical está en 💵 → sale como Cosecha,
    con una sola entrada por partido y el escalón de su patrón (Escudo hasta su primer acierto, luego Nivel 1)."""
    rec = EVENT_ALERTS.get(ev["id"]) or {}
    if rec.get("tier_pct_sum", 0.0) > 0 or any(l.get("cosecha") for l in rec.get("lados", [])):
        print(f"[ESPEJO] {ev['away_team']} @ {ev['home_team']}: una sola entrada por partido")
        return False
    sig = f"contra|{ev['id']}|{mkey}|{otro['name']}|{otro.get('point')}"
    try:
        fila = v36_rows("SELECT COALESCE(stake_usd, 0) AS st FROM sombra WHERE sig = ?", (sig,))
        if fila and float(fila[0]["st"] or 0) > 0:
            return False
    except Exception:
        return False
    patron = f"ESPEJO|{grupo_de(sport, fam)}"
    usd, pct, nivel, motivo = motor_escalera_v44(rec.get("tier_pct_sum", 0.0), patron, roi2, cuota=O2)
    if motivo or usd <= 0:
        print(f"[ESPEJO] sin entrada: {motivo}")
        return False
    linea_txt = "" if otro.get("point") is None else (f" {otro['point']:g}" if fam == "totals" else f" {otro['point']:+g}")
    etq_mercado = {"spreads": "SPREAD", "totals": "TOTALS", "h2h": "MONEYLINE"}.get(fam, mkey.upper())
    com = parse_iso(ev["commence_time"])
    msg = "\n".join([
        f"<b>🪞 ESPEJO · {'🛡️ ESCUDO' if nivel == 'escudo' else ESCALERA_NOMBRE.get(nivel, nivel).upper()} · "
        f"lado contrario de {id_visible(rh_id_origen)}</b>",
        "💵 <b>COSECHA · INVERSIÓN VALIDADA</b> (Regla Maestra 360°)",
        f"🕒 <b>{hora_inicio_miami(com) if com else ''}</b>",
        f"{icono_deporte(sport)} <b>{esc(liga_corta(sport))} · {esc(ev['away_team'])} @ {esc(ev['home_team'])}</b>",
        f"🎯 <b>{etq_mercado} · {esc(otro['name'])}{esc(linea_txt)} @ {dec_a_am(O2)}</b> en Hard Rock",
        f"💵 <b>Invertir: {txt_monto(usd, pct)}</b> · COSECHA ACTIVA",
        "",
        f"• El lado contrario de {esc(grupo_de(sport, fam))} está en 💵 por {esc(motor_txt(patron))}.",
        f"• ROI estimado del modelo en este lado {roi2:+.1%} · {texto_escalera(nivel, usd)}",
    ] + ([f"• <b>{esc(vida_linea(patron))}</b>"] if vida_linea(patron) else []))
    enviar_disparo_hrb(linea_disparo_hrb(sport, fam, ev["away_team"], ev["home_team"], otro["name"],
                                         otro.get("point"), O2, com))
    mid = send_telegram_id(msg)
    if not mid:
        return False
    v36_exec("UPDATE sombra SET stake_usd = ?, tg_msg_id = ?, estado = 'COSECHA' WHERE sig = ?", (usd, mid, sig))
    vida_entrada(sig, patron, "sombra", dec_a_am(O2), roi2, usd, liga_corta(sport))
    rec = EVENT_ALERTS.setdefault(ev["id"], {"picks": [], "stake_sum": 0.0, "commence": com})
    rec["tier_pct_sum"] = rec.get("tier_pct_sum", 0.0) + pct
    rec.setdefault("lados", []).append({"fam": fam, "sel": otro["name"], "cosecha": True, "rh_id": "ESPEJO",
                                        "texto": _sel_txt(otro["name"], otro.get("point"), fam), "sig": sig})
    return True


def lineas_lado_contrario() -> list:
    """Compara las señales de 5%+ con su lado contrario (ambas a 1 unidad, sin dinero)."""
    L = []
    try:
        contra = v36_rows("SELECT cuota, resultado, clv_pct FROM sombra WHERE COALESCE(origen, '') <> '' "
                          "AND resultado IN ('GANADA','PERDIDA','PUSH')")
        abiertas = v36_rows("SELECT COUNT(*) AS c FROM sombra WHERE COALESCE(origen, '') <> '' AND resultado IS NULL")[0]["c"]
        orig = v36_rows("SELECT cuota_entrada, resultado FROM signals WHERE roi_entrada >= ? "
                        "AND resultado IN ('GANADA','PERDIDA','PUSH')", (ROI_TRAMPA_MIN,))
    except Exception:
        return L

    def med(filas, col):
        g = sum(r["resultado"] == "GANADA" for r in filas)
        p = sum(r["resultado"] == "PERDIDA" for r in filas)
        u = sum(_k(r["resultado"], float(r[col])) for r in filas)
        return g, p, (u / len(filas) if filas else 0.0)

    if orig:
        g, p, roi = med(orig, "cuota_entrada")
        L.append(f"Señales de 5%+ (lado que marcó el radar): {g}-{p} · {roi:+.1%} por señal")
    if contra:
        g, p, roi = med(contra, "cuota")
        clvs = [float(r["clv_pct"]) for r in contra if r["clv_pct"] is not None]
        clv = f" · CLV {statistics.mean(clvs) * 100:+.2f}% ({len(clvs)})" if clvs else ""
        txt = f"Lado contrario en sombra: {g}-{p} · {roi:+.1%} por señal{clv} · abiertas {abiertas}"
        L.append(txt)
    elif abiertas:
        L.append(f"Lado contrario en sombra: {abiertas} abiertas, todavía sin resultado.")
    return L


# ---------------- Capa A: ESPN (gratis) ----------------

def _norm_eq(s: str) -> str:
    s = (s or "").lower().replace(" st ", " state ").replace(".", "").replace("'", "").strip()
    return s[:-3] + " state" if s.endswith(" st") else s


def _espn_dia(d) -> int:
    url = ("https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard"
           f"?dates={d:%Y%m%d}&groups=50&limit=500")
    try:
        if FUENTES is not None:
            # fuentes.py + Capa A comparten la misma descarga (caché en DATA_DIR)
            eventos = (FUENTES.espn_scoreboard("basketball_ncaab", f"{d:%Y%m%d}") or {}).get("events", [])
        else:
            with urllib.request.urlopen(url, timeout=20) as r:
                eventos = json.loads(r.read().decode("utf-8")).get("events", [])
    except Exception as e:
        print(f"[CAPA A] ESPN {d:%d/%m}: {type(e).__name__}")
        return 0
    n = 0
    for j in eventos:
        try:
            comp = j["competitions"][0]
            eq = {c["homeAway"]: c for c in comp["competitors"]}
            if "home" not in eq or "away" not in eq:
                continue
            tv = set()
            for b in comp.get("broadcasts", []) or []:
                for nm in b.get("names", []) or []:
                    tv.add(str(nm).upper())
            for g in comp.get("geoBroadcasts", []) or []:
                nm = ((g.get("media") or {}).get("shortName") or "")
                if nm:
                    tv.add(nm.upper())
            v36_exec("""INSERT OR REPLACE INTO espn_juegos (game_id, fecha, inicio_utc, home, away, hs, as_, completado,
                        neutral, conferencia, tv) VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                     (str(j.get("id")), d.strftime("%Y-%m-%d"), j.get("date"), _norm_eq(eq["home"]["team"]["displayName"]),
                      _norm_eq(eq["away"]["team"]["displayName"]), float(eq["home"].get("score") or 0),
                      float(eq["away"].get("score") or 0),
                      1 if comp.get("status", {}).get("type", {}).get("completed") else 0,
                      1 if comp.get("neutralSite") else 0, 1 if comp.get("conferenceCompetition") else 0,
                      ",".join(sorted(tv))))
            n += 1
        except Exception:
            continue
    return n


def refrescar_espn(force: bool = False):
    if not CAPA_A_ON:
        return
    if not force and time.monotonic() - V39_STATE["espn_ultimo"] < 3 * 3600:
        return
    V39_STATE["espn_ultimo"] = time.monotonic()
    hoy = datetime.now(ET_TZ).date()
    if not V39_STATE["espn_backfill"]:
        try:
            ya = {r["fecha"] for r in v36_rows("SELECT DISTINCT fecha FROM espn_juegos")}
        except Exception:
            ya = set()
        d = datetime.strptime(CAPA_A_INICIO, "%Y-%m-%d").date()
        while d < hoy - timedelta(days=1):
            if d.strftime("%Y-%m-%d") not in ya:
                _espn_dia(d)
            d += timedelta(days=1)
        V39_STATE["espn_backfill"] = True
    for k in (-1, 0, 1, 2):
        _espn_dia(hoy + timedelta(days=k))


_MAPA_EQ = {}


def _equipo_espn(nombre: str):
    if nombre in _MAPA_EQ:
        return _MAPA_EQ[nombre]
    try:
        todos = {r["home"] for r in v36_rows("SELECT DISTINCT home FROM espn_juegos")} | \
                {r["away"] for r in v36_rows("SELECT DISTINCT away FROM espn_juegos")}
    except Exception:
        todos = set()
    n = _norm_eq(nombre)
    mejor, ratio = None, 0.0
    for e in todos:
        rr = difflib.SequenceMatcher(None, n, e).ratio()
        if rr > ratio:
            mejor, ratio = e, rr
    _MAPA_EQ[nombre] = mejor if ratio >= 0.7 else None
    if len(_MAPA_EQ) > MAPA_EQ_MAX:
        _recortar_dict(_MAPA_EQ, MAPA_EQ_MAX)
    return _MAPA_EQ[nombre]


def _historial(eq: str, antes: str):
    return v36_rows("SELECT * FROM espn_juegos WHERE completado = 1 AND fecha < ? AND (home = ? OR away = ?)", (antes, eq, eq))


def registrar_movimiento(ev_id: str, mkey: str, name: str, point, p_est: float) -> str:
    clave = (ev_id, mkey, name)
    previo = LAST_P.get(clave)
    LAST_P[clave] = (point, p_est, time.time())
    LAST_DP[clave] = 0.0
    if previo is None:
        return "primera foto"
    if previo[0] != point:
        return "línea cambió"
    dp = p_est - previo[1]
    LAST_DP[clave] = dp          # V3.9.9: el Canalizador de Flujo Puro lee el tamaño del movimiento
    return "mercado a favor" if dp >= 0.005 else ("mercado en contra" if dp <= -0.005 else "estable")


def contexto_capa_a(sport: str, ev: dict, fam: str, sel: str, point, velocidad: str) -> dict:
    tags = {"velocidad_linea": velocidad}
    if not CAPA_A_ON or sport != "basketball_ncaab":
        return tags
    try:
        com = parse_iso(ev.get("commence_time", ""))
        fecha = com.astimezone(ET_TZ).strftime("%Y-%m-%d") if com else datetime.now(ET_TZ).strftime("%Y-%m-%d")
        H, A = _equipo_espn(ev["home_team"]), _equipo_espn(ev["away_team"])
        if not H or not A:
            tags["ritmo"] = "sin datos"
            return tags
        hh, ha = _historial(H, fecha), _historial(A, fecha)

        def prom(h, eq):
            if len(h) < 3:
                return None
            pf = [r["hs"] if r["home"] == eq else r["as_"] for r in h]
            pc = [r["as_"] if r["home"] == eq else r["hs"] for r in h]
            return statistics.mean(pf), statistics.mean(pc)

        ph, pa = prom(hh, H), prom(ha, A)
        if ph and pa:
            total_p = (ph[0] + pa[1]) / 2 + (pa[0] + ph[1]) / 2
            margen_local = ((ph[0] - ph[1]) - (pa[0] - pa[1])) / 2 + 3.0
            if fam == "totals" and point is not None:
                colchon = (total_p - point) if sel == "Over" else (point - total_p)
            else:
                m_sel = margen_local if sel == ev["home_team"] else -margen_local
                colchon = (m_sel + point) if (fam == "spreads" and point is not None) else m_sel
            a_favor = colchon > 0
            tags["ritmo"] = "coincide" if a_favor else "contradice"
            tags["_proy"] = f"total proyectado {total_p:.1f} · margen local {margen_local:+.1f}"
            tags["_colchon"] = round(colchon, 1)       # V4.0 ÉLITE: puntos a favor en la proyección (Nivel 3)
        else:
            tags["ritmo"] = "sin datos"

        def descanso(h):
            if not h:
                return None, 0, False
            ult = max(h, key=lambda r: r["fecha"])
            dias = (datetime.strptime(fecha, "%Y-%m-%d") - datetime.strptime(ult["fecha"], "%Y-%m-%d")).days
            en5 = sum(1 for r in h if (datetime.strptime(fecha, "%Y-%m-%d") - datetime.strptime(r["fecha"], "%Y-%m-%d")).days <= 5)
            return dias, en5, (ult["away"] != "" and not ult["neutral"])

        dh, ch, _ = descanso(hh)
        da, ca, _ = descanso(ha)
        if hh:
            pass
        if dh is None or da is None:
            tags["descanso"] = "sin datos"
        elif fam == "totals":
            tags["descanso"] = "hay cansancio" if min(dh, da) <= 1 or max(ch, ca) >= 3 else "ambos descansados"
        else:
            d_sel, d_riv = (dh, da) if sel == ev["home_team"] else (da, dh)
            tags["descanso"] = "más descanso" if d_sel - d_riv >= 1 else ("menos descanso" if d_riv - d_sel >= 1 else "igual")
        if ha:
            ult_a = max(ha, key=lambda r: r["fecha"])
            tags["gira"] = "visitante en gira" if (ult_a["away"] == A and not ult_a["neutral"]) else "sin gira"
        tags["altitud"] = "visitante en altura" if (H in ALTITUD and A not in ALTITUD) else "sin altura"
        hoy = v36_rows("SELECT * FROM espn_juegos WHERE fecha = ? AND ((home = ? AND away = ?) OR (home = ? AND away = ?))",
                       (fecha, H, A, A, H))
        if hoy:
            g = hoy[0]
            canales = set((g["tv"] or "").split(",")) - {""}
            tags["tv_nacional"] = "TV nacional" if canales & TV_NACIONAL else "sin TV nacional"
            tags["conferencia"] = "duelo de conferencia" if g["conferencia"] else "no conferencia"
            if g["neutral"]:
                tags["cancha"] = "neutral"
    except Exception as e:
        print(f"[CAPA A] {type(e).__name__}: {e}")
    return tags


def guardar_etiquetas(sig: str, capa: str, tags: dict, detalle: dict | None = None):
    ahora = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for var, val in tags.items():
        if var.startswith("_"):
            continue
        d = (detalle or {}).get(var, {})
        try:
            v36_exec("""INSERT OR REPLACE INTO senal_etiquetas (sig, capa, variable, valor, confianza, fuente, dato, ts)
                        VALUES (?,?,?,?,?,?,?,?)""",
                     (sig, capa, var, str(val), d.get("confianza"), d.get("fuente"), d.get("dato"), ahora))
        except Exception as e:
            print(f"[CAPA D] {type(e).__name__}: {e}")


def texto_capa_a(tags: dict) -> str:
    partes = [f"{k.replace('_', ' ')}: {v}" for k, v in tags.items() if not k.startswith("_")]
    extra = f" · {tags['_proy']}" if tags.get("_proy") else ""
    return "🧭 Capa A: " + " · ".join(partes) + extra if partes else ""


# ---------------- Alternativas NCAAB: tope Micro hasta confirmar ----------------

def alt_confirmada(fam: str) -> tuple[bool, int]:
    c = V39_STATE["alt_cache"].get(fam)
    if c and time.monotonic() - c[2] < 600:
        return c[0], c[1]
    ok, n = False, 0
    try:
        filas = v36_rows("""SELECT COALESCE(clv_pct, clv_novig_pct) AS clv, neto_u FROM signals
                            WHERE etiqueta = ? AND market_fam = ? AND alt_delta > 0 AND resultado IS NOT NULL""",
                         (ETQ_COSECHA, fam))
        n = len(filas)
        clvs = [float(r["clv"]) for r in filas if r["clv"] is not None]
        neto = sum(float(r["neto_u"] or 0) for r in filas)
        ok = n >= ALT_CONFIRMA_N and clvs and statistics.mean(clvs) > 0 and neto > 0
    except Exception:
        pass
    V39_STATE["alt_cache"][fam] = (ok, n, time.monotonic())
    return ok, n


# ---------------- Telegram con id (para actualizar la alerta) ----------------

def send_telegram_id(message: str, reply_to=None):
    """V3.9.3: si es una actualización, el mensaje sale como respuesta a la señal original."""
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        return None
    campos = {"chat_id": TELEGRAM_CHAT_ID, "text": message[:4000], "parse_mode": "HTML",
              "disable_web_page_preview": "true"}
    if reply_to:
        campos["reply_to_message_id"] = str(reply_to)
        campos["allow_sending_without_reply"] = "true"
    data = urllib.parse.urlencode(campos).encode("utf-8")
    for intento in range(3):
        try:
            req = urllib.request.Request(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage", data=data, method="POST")
            with urllib.request.urlopen(req, timeout=15) as r:
                resp = json.loads(r.read().decode("utf-8"))
            if resp.get("ok"):
                time.sleep(0.35)
                return resp["result"]["message_id"]
            return None
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(5)
                continue
            print(f"[TELEGRAM] {e.code}")
            return None
        except Exception:
            time.sleep(2)
    return None


# ---------------- V4.3.4: 🔎 Lupita de Hard Rock (disparo rápido en 2 burbujas) ----------------
# Burbuja 1: una sola línea en <code> para copiarla de un toque y pegarla en el buscador de Hard Rock Bet.
# Burbuja 2: la tarjeta completa 1-10 de siempre (su message_id sigue siendo el de la señal: seguimiento intacto).

LUPITA_ON = os.getenv("LUPITA_ON", "true").lower() == "true"

# Mascotas compuestas de las ligas profesionales (se conservan completas)
LUPITA_MASCOTAS_PRO_2 = {
    "trail blazers", "blue jackets", "golden knights", "maple leafs", "red wings",
    "red sox", "white sox", "blue jays",
}
# Mascotas universitarias de 2 o 3 palabras (se quitan completas para dejar solo la universidad)
LUPITA_MASCOTAS_NCAA = {
    "blue devils", "tar heels", "crimson tide", "fighting irish", "red raiders", "wolf pack", "rainbow warriors",
    "blue hose", "great danes", "golden gophers", "horned frogs", "nittany lions", "sun devils", "yellow jackets",
    "demon deacons", "scarlet knights", "black knights", "fighting illini", "ragin cajuns", "ragin' cajuns",
    "thundering herd", "golden hurricane", "red storm", "mountain hawks", "big green", "big red", "blue demons",
    "purple eagles", "river hawks", "golden eagles", "golden bears", "golden flashes", "golden griffins",
    "golden lions", "golden panthers", "mean green", "red wolves", "blue raiders", "green wave", "orange",
    "red hawks", "redhawks", "black bears", "blue hens", "fighting hawks", "fighting camels", "fighting bees",
    "flying dutchmen", "mountaineers", "running rebels", "screaming eagles", "sea hawks", "seawolves",
    "skyhawks", "tar heels", "war eagles", "wolf pack", "little rock trojans", "delta devils", "lady vols",
    "lady bears", "lady tigers", "lady lions", "golden hurricanes", "golden rams", "black panthers",
    "blue bears", "purple aces", "purple knights", "red flash", "red foxes", "great danes", "hilltoppers",
    "ragin' cajuns", "golden grizzlies", "fightin' blue hens", "fighting sioux", "blue devils",
    "highlanders", "ospreys", "big blue", "crimson", "jaspers", "bonnies", "musketeers",
}
# Sufijos y prefijos que sobran en los clubes de fútbol
LUPITA_FUTBOL_SOBRA = {"fc", "cf", "sc", "afc", "ac", "cd", "ud", "sd", "rcd", "ca", "club", "de", "futbol", "fútbol"}
# Nombres con los que Hard Rock los encuentra al instante (editable)
LUPITA_ALIAS = {
    "guadalajara chivas": "Chivas", "chivas guadalajara": "Chivas", "cd guadalajara": "Chivas",
    "brighton and hove albion": "Brighton", "wolverhampton wanderers": "Wolves",
    "tottenham hotspur": "Tottenham", "west ham united": "West Ham", "newcastle united": "Newcastle",
    "nottingham forest": "Nottingham Forest", "club america": "America", "club américa": "America",
    "inter milan": "Inter", "internazionale": "Inter", "paris saint germain": "PSG", "paris saint-germain": "PSG",
    "athletic bilbao": "Athletic Bilbao", "atletico madrid": "Atletico Madrid", "atlético madrid": "Atletico Madrid",
    "utah hockey club": "Utah", "utah mammoth": "Mammoth",
}
LUPITA_COLUMNA = {"spreads": "SPREAD", "totals": "TOTAL", "h2h": "WINNER"}


def _lupita_grupo(liga: str) -> str:
    """'pro', 'ncaa' o 'futbol' a partir de la clave del deporte (basketball_nba) o de la liga corta (NBA)."""
    s = (liga or "").lower()
    if s.startswith("soccer") or s in ("epl", "laliga", "la liga", "seriea", "serie a", "ucl", "ligamx", "liga mx",
                                       "mls", "bundesliga", "ligue1", "ligue 1", "soccer", "futbol", "fútbol"):
        return "futbol"
    if "ncaa" in s:
        return "ncaa"
    return "pro"


def texto_lupita_hrb(equipo: str, liga: str) -> str:
    """El nombre exacto con el que el buscador de Hard Rock Bet encuentra el partido al instante.
    NBA/NFL/NHL/MLB → la mascota · NCAA → la universidad · Fútbol → el nombre limpio del club."""
    nombre = " ".join(str(equipo or "").split())
    if not nombre:
        return ""
    clave = nombre.lower()
    if clave in LUPITA_ALIAS:
        return LUPITA_ALIAS[clave]
    palabras = nombre.split(" ")
    grupo = _lupita_grupo(liga)
    if grupo == "pro":
        if len(palabras) >= 2 and " ".join(palabras[-2:]).lower() in LUPITA_MASCOTAS_PRO_2:
            return " ".join(palabras[-2:])
        return palabras[-1]
    if grupo == "ncaa":
        if len(palabras) == 1:
            return nombre
        for n in (3, 2):   # primero las mascotas largas (Fightin' Blue Hens, Rainbow Warriors…)
            if len(palabras) > n and " ".join(palabras[-n:]).lower() in LUPITA_MASCOTAS_NCAA:
                return " ".join(palabras[:-n])
        return " ".join(palabras[:-1])
    # Fútbol: fuera los FC / CF / Club… y el nombre principal queda limpio
    limpias = [p for p in palabras if p.lower().strip(".") not in LUPITA_FUTBOL_SOBRA]
    return " ".join(limpias) if limpias else nombre


def _lupita_hora(commence) -> str:
    try:
        d = commence.astimezone(ET_TZ)
        return f"{int(d.strftime('%I'))}:{d:%M} {d:%p}"
    except Exception:
        return ""


def linea_disparo_hrb(sport: str, fam: str, away: str, home: str, seleccion: str, linea, cuota_dec, commence) -> str:
    """[lupita] [COLUMNA HRB] [Línea] ([Cuota]) · [Hora Miami] — texto plano (se escapa al enviarse).
    SPREAD y WINNER buscan por el equipo elegido; TOTAL busca por el visitante y lleva O / U."""
    columna = LUPITA_COLUMNA.get(fam, (fam or "").upper())
    cuota = dec_a_am(cuota_dec)
    if fam == "totals":
        lado = "O" if str(seleccion).lower().startswith("over") else "U"
        texto_linea = f"{lado} {float(linea):g}" if linea is not None else lado
        equipo = away or home
    elif fam == "spreads":
        texto_linea = f"{float(linea):+g}" if linea is not None else ""
        equipo = seleccion
    else:
        texto_linea = ""
        equipo = seleccion
    partes = [texto_lupita_hrb(equipo, sport), columna]
    if texto_linea:
        partes.append(texto_linea)
    texto = " ".join(p for p in partes if p) + (f" ({cuota})" if cuota else "")
    hora = _lupita_hora(commence)
    return texto + (f" · {hora}" if hora else "")


def enviar_disparo_hrb(lineas) -> bool:
    """Burbuja 1: mensaje propio, solo la(s) línea(s) dentro de <code> para copiar con 1 toque.
    Si no sale, la tarjeta completa sale igual (la Cosecha nunca se frena por la lupita)."""
    if not LUPITA_ON:
        return False
    if isinstance(lineas, str):
        lineas = [lineas]
    cuerpo = "\n".join(f"<code>{esc(l)}</code>" for l in lineas if l)
    if not cuerpo:
        return False
    try:
        return bool(send_telegram_id(cuerpo))
    except Exception as e:
        print(f"[LUPITA] {type(e).__name__}: {e}")
        return False


def llave2_guardada(sig: str):
    """Para las actualizaciones: la tarjeta nueva muestra la Llave 2 que ya tenía la señal original."""
    try:
        r = v36_rows("SELECT veredicto, confianza, submercado, resumen FROM llave2 WHERE sig = ?", (sig,))
        if not r:
            return None
        vals = [x["valor"] for x in v36_rows("SELECT valor FROM senal_etiquetas WHERE sig = ? AND capa = 'B'", (sig,))]
        a, c, n = vals.count("a favor"), vals.count("en contra"), vals.count("neutral")
        return {"estado": "listo", "veredicto": r[0]["veredicto"], "confianza": r[0]["confianza"], "n_fuente": a + c + n,
                "a_favor": a, "en_contra": c, "neutrales": n, "resumen": r[0]["resumen"] or "",
                "submercado": r[0]["submercado"] or ""}
    except Exception:
        return None


def edit_telegram(message_id, message: str) -> bool:
    if not message_id or not TELEGRAM_BOT_TOKEN:
        return False
    data = urllib.parse.urlencode({"chat_id": TELEGRAM_CHAT_ID, "message_id": message_id, "text": message[:4000],
                                   "parse_mode": "HTML", "disable_web_page_preview": "true"}).encode("utf-8")
    try:
        req = urllib.request.Request(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/editMessageText", data=data, method="POST")
        with urllib.request.urlopen(req, timeout=15) as r:
            return bool(json.loads(r.read().decode("utf-8")).get("ok"))
    except Exception as e:
        print(f"[TELEGRAM] edición: {type(e).__name__}")
        return False


# ---------------- Capa B: auditor proactivo con búsqueda web ----------------

def capa_b_usadas_hoy() -> int:
    """V3.9.9: consultas de la Llave 2 usadas hoy (se muestra como X/150 en cada ciclo del log de Render)."""
    return V39_STATE["b_usadas"] if V39_STATE["b_dia"] == datetime.now(ET_TZ).strftime("%Y-%m-%d") else 0


def capa_b_cupo(es_validada: bool) -> bool:
    if not CAPA_B_ON or oai_client is None:
        return False
    hoy = datetime.now(ET_TZ).strftime("%Y-%m-%d")
    if V39_STATE["b_dia"] != hoy:
        V39_STATE["b_dia"], V39_STATE["b_usadas"] = hoy, 0
    limite = CAPA_B_MAX_DIA if es_validada else CAPA_B_MAX_DIA - CAPA_B_RESERVA_VALIDADAS
    if not es_validada and not CAPA_B_MONITOREO:
        return False
    if V39_STATE["b_usadas"] >= limite:
        return False
    V39_STATE["b_usadas"] += 1
    return True


def biblioteca_capa_b(job: dict) -> list:
    """V3.9.1: lee rh-libros-v2 filtrando por el deporte de la señal y las fichas generales."""
    if not CAPA_B_BIBLIOTECA or oai_client is None or rh_index is None:
        return []
    try:
        consulta = (f"{liga_corta(job['deporte'])} {job['mercado']} {job['seleccion']} · {job['capa_a']} · "
                    "ventaja de precio frente al cierre, contexto del partido, lesiones, descanso, viaje, altitud, árbitros, ritmo")
        vec = oai_client.embeddings.create(model="text-embedding-3-small", input=consulta, dimensions=1024).data[0].embedding
        res = rh_index.query(vector=vec, top_k=CAPA_B_FRAGMENTOS, namespace=PINECONE_NAMESPACE, include_metadata=True,
                             filter={"deporte": {"$in": [job["deporte"], "general"]}})
        out = []
        for m in list(getattr(res, "matches", []) or []):
            md = getattr(m, "metadata", None) or {}
            if md.get("text"):
                out.append({"titulo": str(md.get("title", ""))[:140], "texto": str(md["text"])[:900],
                            "tipo": md.get("tipo", ""), "score": float(getattr(m, "score", 0) or 0)})
        return out
    except Exception as e:
        print(f"[CAPA B] biblioteca: {type(e).__name__}: {e}")
        return []


def _prompt_capa_b(job: dict) -> str:
    variables = "\n".join(f"- {k}: {d}" for k, d in VARIABLES_B)
    frag = job.get("biblioteca") or []
    if frag:
        principios = "\n".join(f"[{i + 1}] {f['titulo']} ({f['tipo']}): {f['texto']}" for i, f in enumerate(frag))
        bloque_lib = ("\nPRINCIPIOS DE LA BIBLIOTECA Y LECCIONES EN VIVO (úsalos para pesar cada variable; "
                      "si un principio dice que una variable no tiene dato o ya está en el precio, respétalo):\n"
                      f"{principios}\n")
    else:
        bloque_lib = ""
    return (
        "Eres la Segunda Llave del ecosistema Real Harvest (Protocolo Maestro V10.12/V10.13). La Primera Llave ya encontró "
        "valor de precio: Hard Rock Bet paga más de lo que vale la apuesta según Pinnacle y el consenso afilado sin margen. "
        "Tu trabajo NO es buscar otros partidos: busca en la web información REAL y RECIENTE de este partido y di si el contexto "
        "CONFIRMA, es NEUTRAL o CONTRADICE la señal.\n\n"
        f"PARTIDO: {job['juego']} ({job['deporte']}) · inicio {job['hora']}\n"
        f"SEÑAL: {job['mercado']} → {job['seleccion']} @ {job['cuota']} (ROI estimado {job['roi']})\n"
        f"CAPA A (datos automáticos): {job['capa_a']}\n"
        f"{job.get('fuentes_txt') or ''}\n"
        f"{bloque_lib}\n"
        f"VARIABLES A RASTREAR (todas, sin excepción):\n{variables}\n\n"
        "REGLAS: usa solo datos con fuente; si no hay respaldo en la web, valor 'sin confirmar' y fuente 'sin confirmar'. "
        "Descarta rachas sin causa. En 'variables' no inventes probabilidades. Proyecta alineaciones si aún no son "
        "oficiales y dilo.\n\n"
        "CAPA E · ¿QUIÉN GANA Y QUIÉN PIERDE? (protocolo de Sandy): además, con tu propia lectura y sin copiar la cuota de "
        "la casa, di quién gana el partido (o si el total va por encima o por debajo) mirando contratos, lo que se juega "
        "cada equipo, desgaste, incentivos, presión y patrones. Da tu probabilidad propia (0 a 100) de que ESTA SEÑAL "
        "se cumpla; si faltan datos, dilo en la lectura y da una probabilidad prudente, sin exagerar.\n\n"
        "RESPONDE SOLO con un JSON válido, sin texto antes ni después, con esta forma exacta:\n"
        '{"veredicto":"CONFIRMA|NEUTRAL|CONTRADICE","confianza":"alta|media|baja",'
        '"resumen":"2 o 3 frases en español sencillo","submercado":"tramo o mercado a vigilar, o vacío",'
        '"variables":{"<nombre>":{"valor":"a favor|en contra|neutral|sin confirmar","confianza":"alta|media|baja",'
        '"fuente":"enlace o sin confirmar","dato":"el dato concreto en una frase"}},'
        '"principios_usados":["números de los principios de la biblioteca que usaste, por ejemplo 1, 3"],'
        '"capa_e":{"ganador":"equipo que gana (o Over/Under)","prob_senal":número de 0 a 100,'
        '"lectura":"2 frases: contratos, lo que se juega cada equipo, desgaste e incentivos"}}\n'
        "Incluye en 'variables' TODAS las de la lista, con esos nombres exactos."
    )


def _llamar_auditor(prompt: str):
    for herramienta in ("web_search", "web_search_preview", None):
        try:
            kwargs = {"model": CAPA_B_MODEL, "input": prompt, "max_output_tokens": 2500}
            if herramienta:
                kwargs["tools"] = [{"type": herramienta}]
            r = oai_client.responses.create(**kwargs)
            return (getattr(r, "output_text", "") or ""), (herramienta or "sin búsqueda web")
        except Exception as e:
            print(f"[CAPA B] {herramienta}: {type(e).__name__}: {str(e)[:160]}")
    return "", "falló"


def _parse_json(texto: str):
    try:
        a, b = texto.find("{"), texto.rfind("}")
        return json.loads(texto[a:b + 1]) if a >= 0 and b > a else None
    except Exception:
        return None


def encolar_capa_b(job: dict):
    CAPA_B_COLA.put(job)


def _prellenado_capa_a(job: dict) -> dict:
    """Lo que la V3.9.3 ya sabe (Capa A y velocidad de línea) entra a la ficha sin consultar de nuevo."""
    t = job.get("capa_a_tags") or {}
    pre = {}
    if t.get("altitud") and t["altitud"] != "sin datos":
        pre["altitud_cancha"] = (t["altitud"], "Capa A (ESPN)")
    if t.get("gira"):
        pre["viaje_zona_horaria"] = (t["gira"], "Capa A (ESPN)")
    if t.get("cancha") == "neutral":
        pre["torneo_neutral"] = ("cancha neutral", "Capa A (ESPN)")
    if t.get("tv_nacional"):
        pre["espectaculo_taquilla"] = (t["tv_nacional"] + (f" · {t['conferencia']}" if t.get("conferencia") else ""),
                                       "Capa A (ESPN, sin ESPN+)")
    vel = job.get("velocidad")
    if vel and vel != "primera foto":
        pre["movimiento_linea"] = (f"línea {vel} desde la foto anterior del radar", "The Odds API (radar)")
    ev = job.get("evento") or {}
    if ev.get("sport_key") == "basketball_ncaab":
        try:
            H, A = _equipo_espn(ev["home_team"]), _equipo_espn(ev["away_team"])
            com = parse_iso(ev.get("commence_time", ""))
            if H and A and com:
                previos = [r for r in _historial(H, com.astimezone(ET_TZ).strftime("%Y-%m-%d"))
                           if A in (r["home"], r["away"])]
                if previos:
                    p = max(previos, key=lambda r: r["fecha"])
                    pre["rivalidad"] = (f"revancha: ya jugaron el {p['fecha']} ({p['away']} {p['as_']:g} - "
                                        f"{p['hs']:g} {p['home']})", "Capa A (ESPN)")
        except Exception as e:
            print(f"[FUENTES] revancha: {type(e).__name__}: {e}")
    return pre


def _ficha_fuentes(job: dict):
    if FUENTES is None or not job.get("evento"):
        return None
    try:
        return FUENTES.preparar_llave2(job["evento"], capa_a=job.get("capa_a_tags"),
                                       prellenado=_prellenado_capa_a(job))
    except Exception as e:
        print(f"[FUENTES] ficha: {type(e).__name__}: {e}")
        return None


def _etiqueta_honesta(ver: str, conf: str, n_fuente: int) -> tuple[str, str]:
    """Sin ninguna variable con fuente → SIN COBERTURA. La confianza nunca pasa de lo que sostienen
    los datos: 1-3 variables con fuente → baja · 4-7 → media como máximo · 8+ → la del auditor."""
    if n_fuente == 0:
        return "SIN COBERTURA", "sin datos"
    orden = ["baja", "media", "alta"]
    conf = conf if conf in orden else "baja"
    tope = "baja" if n_fuente <= 3 else ("media" if n_fuente <= 7 else "alta")
    return ver, orden[min(orden.index(conf), orden.index(tope))]


# V3.9.9 (idea de Sandy): "confianza alta" solo cuando el dato real la sostiene y está ligado al mercado
VARIABLES_POR_MERCADO = {
    "TOTALS": {"lesiones", "rotaciones", "dependencia_triple", "arbitros", "torneo_neutral", "altitud_cancha",
               "viaje_zona_horaria", "movimiento_linea", "examenes", "partido_trampa"},
    "EQUIPO": {"lesiones", "rotaciones", "coach_nuevo", "continuidad_plantel", "presion_reputacional", "incentivos",
               "rivalidad", "movimiento_linea", "viaje_zona_horaria", "altitud_cancha", "partido_trampa", "patron_coach"},
}
L2_ALTA_MIN = int(os.getenv("L2_ALTA_MIN", "2"))
L2_COBERTURA_MIN = float(os.getenv("L2_COBERTURA_MIN", "0.40"))


def confianza_alta_precisa(ver: str, conf: str, tags: dict, mercado, n_fuente: int):
    """Alta solo con 2+ variables con fuente a favor del veredicto (a favor si CONFIRMA, en contra si CONTRADICE),
    ligadas al mercado evaluado, 0 en sentido opuesto y cobertura de 40%+ de las 19. Si no, baja a media."""
    if conf != "alta" or ver not in ("CONFIRMA", "CONTRADICE"):
        return ver, conf, ""
    ligadas = VARIABLES_POR_MERCADO["TOTALS" if "TOTAL" in str(mercado or "").upper() else "EQUIPO"]
    apoyo = "a favor" if ver == "CONFIRMA" else "en contra"
    opuesto = "en contra" if ver == "CONFIRMA" else "a favor"
    n_apoyo = sum(1 for k in ligadas if tags.get(k) == apoyo)
    n_opuesto = sum(1 for k, _ in VARIABLES_B if tags.get(k) == opuesto)
    cobertura = n_fuente / max(1, len(VARIABLES_B))
    if n_apoyo >= L2_ALTA_MIN and n_opuesto == 0 and cobertura >= L2_COBERTURA_MIN:
        return ver, "alta", f"alta sostenida: {n_apoyo} variables {apoyo} ligadas al mercado · cobertura {cobertura:.0%}"
    return ver, "media", (f"baja a media: {n_apoyo} {apoyo} ligadas al mercado (pide {L2_ALTA_MIN}), {n_opuesto} {opuesto}, "
                          f"cobertura {cobertura:.0%} (pide {L2_COBERTURA_MIN:.0%})")


def procesar_job_b(job: dict):
    ficha = _ficha_fuentes(job)
    job["fuentes_txt"] = (ficha or {}).get("texto_llave2", "")
    fv = (ficha or {}).get("variables", {})
    job["biblioteca"] = biblioteca_capa_b(job)
    texto, busqueda = _llamar_auditor(_prompt_capa_b(job))
    datos = _parse_json(texto) or {}
    ver = str(datos.get("veredicto", "NEUTRAL")).upper()
    if ver not in ("CONFIRMA", "NEUTRAL", "CONTRADICE"):
        ver = "NEUTRAL"
    conf = str(datos.get("confianza", "baja")).lower()
    variables = datos.get("variables") or {}
    tags, detalle = {}, {}
    for k, _ in VARIABLES_B:
        v = variables.get(k) or {}
        valor = normalizar_valor_b(v.get("valor"))
        fuente = str(v.get("fuente") or "sin confirmar")
        dato_f = fv.get(k) or {}
        if dato_f.get("estado") == "CON_FUENTE":
            # fuentes.py ya trajo el dato: nunca queda como "sin confirmar"
            if not fuente or fuente.lower() == "sin confirmar":
                fuente = str(dato_f.get("fuente") or "fuentes.py")
            if valor == "sin confirmar":
                valor = "neutral"
            if not v.get("dato"):
                v = dict(v, dato=str(dato_f.get("valor") or "")[:220])
        if valor != "sin confirmar" and (not fuente or fuente.lower() == "sin confirmar"):
            valor = "sin confirmar"
        tags[k] = valor
        detalle[k] = {"confianza": v.get("confianza"), "fuente": fuente, "dato": v.get("dato")}
    guardar_etiquetas(job["sig"], "B", tags, detalle)
    n_fuente = sum(1 for k, _ in VARIABLES_B if tags[k] != "sin confirmar")
    ver, conf = _etiqueta_honesta(ver, conf, n_fuente)
    ver, conf, regla_alta = confianza_alta_precisa(ver, conf, tags, job.get("mercado"), n_fuente)
    # V3.9.5 (mejora 3) + V4.3.3 (Llave 2 quirúrgica, decisión de Sandy): en contra con confianza alta → 🔍 solo si
    # el freno es un dato duro (baja confirmada o movimiento de línea). El resto queda como contexto en la Capa D.
    duros = [k for k in LLAVE2_DUROS if tags.get(k) == "en contra"]
    bajada = ver == "CONTRADICE" and conf == "alta" and bool(duros)
    if bajada:
        aplicar_llave2_en_contra(job, f"Llave 2 contradice con dato duro ({', '.join(d.replace('_', ' ') for d in duros)})")
    elif ver == "CONTRADICE" and conf == "alta":
        print(f"[LLAVE 2] {job.get('juego')}: contradice por contexto general → solo informativo (Capa D), la señal sigue")
    # V3.9.8: Capa E "¿Quién gana y quién pierde?" (misma llamada, sin costo extra)
    ce = datos.get("capa_e") if isinstance(datos.get("capa_e"), dict) else {}
    prob_e = None
    try:
        prob_e = float(str(ce.get("prob_senal")).replace("%", "").strip())
        prob_e = prob_e / 100.0 if prob_e > 1 else prob_e
        prob_e = min(0.99, max(0.01, prob_e))
    except Exception:
        prob_e = None
    p_mer = job.get("p_ref")
    if CAPA_E_ON and prob_e is not None:
        try:
            v36_exec("INSERT OR REPLACE INTO capa_e (sig, rh_id, ganador, prob, p_mercado, lectura, ts) VALUES (?,?,?,?,?,?,?)",
                     (job["sig"], job["rh_id"], str(ce.get("ganador") or "")[:120], prob_e, p_mer,
                      str(ce.get("lectura") or "")[:600], datetime.now(timezone.utc).isoformat(timespec="seconds")))
        except Exception as e:
            print(f"[CAPA E] registro: {type(e).__name__}: {e}")
    bajada_e = False                    # V4.3.6: la Capa E ya no baja ninguna 💵 (solo se mide en silencio)
    if not bajada and prob_e is not None and p_mer is not None:
        try:
            capae_subir_a_cosecha(job, prob_e, float(p_mer))         # V4.3.7 · 🧭 Capa E 360°
        except Exception as e:
            print(f"[CAPA E 360] {type(e).__name__}: {e}")
    if bajada_e:
        aplicar_llave2_en_contra(job, "Capa E no respalda la señal")
    doble = job["validada"] and not bajada and ver == "CONFIRMA" and job.get("ritmo") != "contradice"
    try:
        v36_exec("""INSERT OR REPLACE INTO llave2 (sig, rh_id, veredicto, confianza, submercado, resumen, busqueda, crudo, ts)
                    VALUES (?,?,?,?,?,?,?,?,?)""",
                 (job["sig"], job["rh_id"], ver, conf, submercado_limpio(datos.get("submercado"), job), str(datos.get("resumen") or ""),
                  busqueda, texto[:6000], datetime.now(timezone.utc).isoformat(timespec="seconds")))
        v36_exec("UPDATE signals SET llave2 = ?, doble_llave = ? WHERE sig_id = ?", (ver, 1 if doble else 0, job["sig"]))
    except Exception as e:
        print(f"[CAPA B] registro: {type(e).__name__}: {e}")
    icono = {"CONFIRMA": "✅", "NEUTRAL": "➖", "CONTRADICE": "⛔", "SIN COBERTURA": "⬜"}[ver]
    conf_txt = "sin variables con fuente" if ver == "SIN COBERTURA" else f"confianza {esc(conf)}"
    lineas = [f"🔑 <b>LLAVE 2 · {icono} {ver}</b> ({conf_txt}){' → <b>' + ETQ_DOBLE + '</b>' if doble else ''}"]
    if datos.get("resumen"):
        lineas.append(f"• {esc(str(datos['resumen']))}")
    confirmadas = [(k, tags[k], detalle[k]) for k, _ in VARIABLES_B if tags[k] in ("a favor", "en contra")]
    for k, val, d in confirmadas[:8]:
        signo = "🟢" if val == "a favor" else "🔴"
        fuente = d.get("fuente") or ""
        enlace = f' <a href="{esc(fuente)}">fuente</a>' if fuente.startswith("http") else ""
        lineas.append(f"{signo} {k.replace('_', ' ')}: {esc(str(d.get('dato') or val))}{enlace}")
    sin = sum(1 for k, _ in VARIABLES_B if tags[k] == "sin confirmar")
    neutras = sum(1 for k, _ in VARIABLES_B if tags[k] == "neutral")
    a_favor = sum(1 for k, _ in VARIABLES_B if tags[k] == "a favor")
    en_contra = sum(1 for k, _ in VARIABLES_B if tags[k] == "en contra")
    lineas.append(f"• Variables: {n_fuente} con fuente (a favor {a_favor} · en contra {en_contra} · neutrales {neutras}) "
                  f"· {sin} sin cobertura")
    if regla_alta:
        lineas.append(f"• Confianza: {esc(regla_alta)}")
    sub = submercado_limpio(datos.get("submercado"), job)
    if sub:
        lineas.append(f"• Submercado a vigilar: {esc(sub)}")
    usados = []
    for n in datos.get("principios_usados") or []:
        try:
            i = int(str(n).strip().strip("[]")) - 1
            if 0 <= i < len(job["biblioteca"]):
                usados.append(job["biblioteca"][i]["titulo"])
        except Exception:
            continue
    if usados:
        lineas.append("📚 Biblioteca: " + esc(" · ".join(dict.fromkeys(usados))[:300]))
    elif job["biblioteca"]:
        lineas.append(f"📚 Biblioteca: {len(job['biblioteca'])} principios leídos")
    if busqueda in ("falló", "sin búsqueda web"):
        lineas.append(f"• ⚠️ Auditor {esc(busqueda)}: veredicto con poca información.")
    base = job["msg"]
    if (bajada or bajada_e) and job.get("_bajo_a_lab") and job.get("linea_inv"):
        quien = "LLAVE 2" if bajada else "CAPA E"
        base = base.replace(job["linea_inv"], f"💵 <b>Invertir: $0.00 · {quien} EN CONTRA</b> · ⛔ esta señal ya no "
                                              "es para invertir", 1)
        if job.get("linea_estado"):
            base = base.replace(job["linea_estado"], f"❄️ <b>INVERNAL · EN OBSERVACIÓN</b> (bajó de 💵 por la "
                                                     f"{'Llave 2' if bajada else 'Capa E'})", 1)
    if doble and job.get("linea_estado"):
        base = base.replace(job["linea_estado"], f"💵💵 <b>{ETQ_DOBLE.replace('💵💵 ', '')} · INVERSIÓN VALIDADA</b>", 1)
    if doble and job.get("linea_inv"):
        # V4.0 ÉLITE · 🪜 la Doble Llave sube la escalera en el mismo mensaje ($50 → $75 / $100)
        nueva_inv = escalera_subir(job, conf)
        if nueva_inv:
            base = base.replace(job["linea_inv"], nueva_inv, 1)
            lineas.insert(1, f"🪜 <b>Escalera:</b> sube a {ESCALERA_NOMBRE.get(job['nivel_esc'], '')} · "
                             f"${float(job['stake_usd']):,.2f}")
    while True:
        nuevo = base.replace("🔑 Llave 2: analizando…", "\n".join(lineas))
        if len(nuevo) <= TG_MAX or len(lineas) <= 2:
            break
        lineas.pop(-2)          # V3.9.3: quita líneas enteras de la Llave 2 en vez de cortar el mensaje
    if len(nuevo) > TG_MAX:
        nuevo = base.replace("🔑 Llave 2: analizando…", lineas[0])
    if job.get("silencio"):
        return                      # V3.9.8: laboratorio silencioso, la Llave 2 y la Capa E quedan guardadas en el disco
    editado = edit_telegram(job.get("message_id"), nuevo)
    if not editado:
        send_telegram_id(f"🔑 <b>Llave 2 de la señal {id_visible(job['rh_id'])}</b> · {esc(job['juego'])}\n"
                         + "\n".join(lineas), reply_to=job.get("message_id"))


def capae_subir_a_cosecha(job: dict, prob_e: float, p_mer: float) -> bool:
    """V4.3.7 · 🧭 Capa E 360° (decisión de Sandy). La lectura de la Capa E acaba de llegar para una señal del
    Invernal cuyo único freno fue la vertical en 🔍. Si su patrón (lado directo si respalda, ángulo opuesto si no)
    está en 💵 por la Regla Maestra 360°, la señal sube a Cosecha con dinero real y sale a Telegram."""
    if not (RM360_ON and CAPA_E_ON) or job.get("validada") or not job.get("capae_elegible"):
        return False
    nombre = nombre_capae(prob_e, p_mer, job.get("fam"), job.get("sel_name"))   # V4.4: Over y Under por separado
    patron = f"MOD|{nombre}"
    if modulo_estado(nombre) != "COSECHA":
        return False
    ev = job.get("evento") or {}
    com = parse_iso(ev.get("commence_time", ""))
    if not com or com <= datetime.now(timezone.utc) + timedelta(minutes=1):
        print(f"[CAPA E 360] {job.get('juego')}: el partido ya empezó")
        return False
    if time.time() - float(job.get("ts_creada") or 0) > CAPAE_MAX_DEMORA_SEG:
        print(f"[CAPA E 360] {job.get('juego')}: lectura tardía, la cuota ya no es fresca")
        return False
    rec = EVENT_ALERTS.get(ev.get("id")) or {}
    if rec.get("tier_pct_sum", 0.0) > 0 or any(l.get("cosecha") for l in rec.get("lados", [])):
        print(f"[CAPA E 360] {job.get('juego')}: una sola entrada por partido")
        return False
    try:
        roi_cap = float(v36_rows("SELECT roi_entrada FROM signals WHERE sig_id = ?", (job["sig"],))[0]["roi_entrada"])
    except Exception:
        roi_cap = None
    if RENTA_ON and rm360_base(patron) != "COSECHA":     # con su 3 de 3 entra como siempre; por muestra, un sub-patrón ya medido y sin neto positivo no recibe dinero
        sk = descubridor.clave_sub(grupo_de(job["deporte"], job["fam"]), job["fam"], job["sel_name"], job.get("point"),
                                   float(job["O"]), roi_cap)
        fs = descubridor.fila(sk)
        if fs and fs["estado"] == "INVERNAL" and int(fs["n"]) >= RENTA_MIN_N:
            print(f"[CAPA E 360] {job.get('juego')}: {renta_motivo(sk)}")
            return False
    usd, pct, nivel, motivo = motor_escalera_v44(rec.get("tier_pct_sum", 0.0), patron, roi_cap, cuota=float(job["O"]))
    if motivo or usd <= 0:
        print(f"[CAPA E 360] sin entrada: {motivo}")
        return False
    sport, fam, O = job["deporte"], job["fam"], float(job["O"])
    angulo = ("lado directo (la Capa E respalda)" if nombre == "CAPAE" else
              f"ángulo opuesto 360° (la Capa E no respalda){' · carril ' + nombre.split('_')[-1] if nombre in ('CAPAE_OP_OVER', 'CAPAE_OP_UNDER') else ''}")
    titulo = MODULOS[nombre]
    v36_exec("UPDATE signals SET etiqueta = ?, stake_usd = ?, stake_tier_pct = ?, modo = 'COSECHA', "
             "motivo_observacion = NULL, regla = ? WHERE sig_id = ? AND etiqueta <> ?",
             (ETQ_COSECHA, usd, pct, REGLA_CAPAE[nombre], job["sig"], ETQ_COSECHA))
    rec = EVENT_ALERTS.setdefault(ev["id"], {"picks": [], "stake_sum": 0.0, "commence": com})
    rec["tier_pct_sum"] = rec.get("tier_pct_sum", 0.0) + pct
    marcado = False
    for l in rec.setdefault("lados", []):
        if l.get("sig") == job["sig"]:
            l["cosecha"] = marcado = True
    if not marcado:
        rec["lados"].append({"fam": fam, "sel": job["sel_name"], "cosecha": True, "rh_id": job["rh_id"],
                             "texto": _sel_txt(job["sel_name"], job.get("point"), fam), "sig": job["sig"]})
    job["capae_cosecha"] = (usd, pct, nivel)     # el monto sale tal cual en su tarjeta (sin subidas silenciosas)
    etq_mercado = {"spreads": "SPREAD", "totals": "TOTALS", "h2h": "MONEYLINE"}.get(fam, str(job.get("mkey", "")).upper())
    sel = job["sel_name"] if fam == "h2h" else job["seleccion"]
    msg = "\n".join([
        f"<b>🧭 CAPA E 360° · {'🛡️ ESCUDO' if nivel == 'escudo' else ESCALERA_NOMBRE.get(nivel, nivel).upper()} · "
        f"ID {id_visible(job['rh_id'])}</b>",
        "💵 <b>COSECHA · INVERSIÓN VALIDADA</b> (Regla Maestra 360°)",
        f"🕒 <b>{hora_inicio_miami(com)}</b>",
        f"{icono_deporte(sport)} <b>{esc(liga_corta(sport))} · {esc(job['juego'])}</b>",
        f"🎯 <b>{etq_mercado} · {esc(sel)} @ {job['cuota']}</b> en Hard Rock",
        f"💵 <b>Invertir: {txt_monto(usd, pct)}</b> · COSECHA ACTIVA",
        "",
        f"• {esc(titulo)} está en 💵 por {esc(motor_txt(patron))} · {angulo}: lectura {prob_e:.0%} vs mercado {p_mer:.0%}.",
        f"• Pasó toda la alineación de la Cosecha (filtros, biblioteca, Llave 2 sin dato duro en contra, una entrada por partido).",
        f"• ROI estimado {job['roi']} · {texto_escalera(nivel, usd)}",
    ] + ([f"• {esc(linea_doble(patron))}"] if linea_doble(patron) else [])
      + ([f"• <b>{esc(vida_linea(patron))}</b>"] if vida_linea(patron) else []))
    enviar_disparo_hrb(linea_disparo_hrb(sport, fam, ev["away_team"], ev["home_team"], job["sel_name"],
                                         job.get("point"), O, com))
    mid = send_telegram_id(msg)
    if mid:
        try:
            v36_exec("UPDATE signals SET tg_msg_id = ? WHERE sig_id = ?", (mid, job["sig"]))
        except Exception:
            pass
        try:
            roi_e = float(v36_rows("SELECT roi_entrada FROM signals WHERE sig_id = ?", (job["sig"],))[0]["roi_entrada"])
        except Exception:
            roi_e = None
        vida_entrada(job["sig"], patron, "signals", job["cuota"], roi_e, usd, liga_corta(sport))
    print(f"[CAPA E 360] {job.get('juego')} · {sel} sube a 💵 por {titulo} · ${usd:,.2f}")
    return True


def trabajador_capa_b():
    while True:
        job = CAPA_B_COLA.get()
        try:
            procesar_job_b(job)
        except Exception as e:
            print(f"[CAPA B] {type(e).__name__}: {e}")
        finally:
            CAPA_B_COLA.task_done()


def iniciar_capa_b():
    if CAPA_B_ON and oai_client is not None:
        threading.Thread(target=trabajador_capa_b, daemon=True, name="capa-b").start()
        print(f"[CAPA B] Auditor activo · modelo {CAPA_B_MODEL} · máximo {CAPA_B_MAX_DIA}/día")


# ---------------- Capa D: medición por etiqueta ----------------

def _medir(filas):
    c = [r for r in filas if r["resultado"] in ("GANADA", "PERDIDA", "PUSH", "MEDIA GANADA", "MEDIA PERDIDA")]
    if not c:
        return None
    g = sum(1 for r in c if "GANADA" in r["resultado"])
    p = sum(1 for r in c if "PERDIDA" in r["resultado"])
    # V3.9.3: a 1 unidad por señal (las 🔍 no llevan dinero; así todas se comparan igual)
    roi = sum(_k(r["resultado"], float(r["cuota_entrada"])) for r in c) / len(c)
    clvs = [float(r["clv"]) for r in c if r["clv"] is not None]
    return len(c), g, p, roi, (statistics.mean(clvs) if clvs else None)


def lineas_capa_d() -> list:
    L = []
    try:
        filas = v36_rows("""SELECT s.sig_id, s.etiqueta, s.doble_llave, s.alt_delta, s.market_fam, s.resultado, s.neto_u,
                            s.cuota_entrada, COALESCE(s.clv_pct, s.clv_novig_pct) AS clv FROM signals s WHERE s.resultado IS NOT NULL""")
        val = [r for r in filas if r["etiqueta"] == ETQ_COSECHA]
        doble = [r for r in val if r["doble_llave"] == 1]
        sola = [r for r in val if r["doble_llave"] != 1]
        for nombre, grupo in (("💵💵 Doble Llave", doble), ("💵 sola", sola)):
            m = _medir(grupo)
            if m:
                clv = f" · CLV {m[4] * 100:+.2f}%" if m[4] is not None else ""
                L.append(f"{nombre}: {m[1]}-{m[2]} en {m[0]} · {m[3]:+.1%} por señal{clv}")
        for fam in ("totals", "spreads"):
            ok, n = alt_confirmada(fam)
            L.append(f"📐 Alternativas {fam.upper()} en 💵: {n}/{ALT_CONFIRMA_N} cerradas · "
                     + ("tope Micro levantado (rinden en vivo)." if ok else "tope Micro activo."))
        etq = v36_rows("""SELECT e.capa, e.variable, e.valor, s.resultado, s.neto_u, s.cuota_entrada,
                          COALESCE(s.clv_pct, s.clv_novig_pct) AS clv
                          FROM senal_etiquetas e JOIN signals s ON s.sig_id = e.sig
                          WHERE s.resultado IS NOT NULL AND e.valor NOT IN ('sin confirmar', 'sin datos')""")
        grupos = {}
        for r in etq:
            grupos.setdefault((r["capa"], r["variable"], r["valor"]), []).append(r)
        medidas = []
        for (capa, var, valor), g in grupos.items():
            m = _medir(g)
            if m and m[0] >= VOZ_ETQ_MIN:
                medidas.append((m[0], capa, var, valor, m))
        for n, capa, var, valor, m in sorted(medidas, reverse=True)[:14]:
            clv = f" · CLV {m[4] * 100:+.2f}%" if m[4] is not None else ""
            L.append(f"Capa {capa} · {var.replace('_', ' ')} = {esc(valor)}: {m[1]}-{m[2]} · {m[3]:+.1%}{clv}")
        if not medidas:
            L.append(f"Las etiquetas opinarán con {VOZ_ETQ_MIN}+ señales cerradas cada una.")
        L += lineas_subio_alt()
    except Exception as e:
        print(f"[CAPA D] {type(e).__name__}: {e}")
    return L


def etiquetas_texto(sig: str) -> str:
    try:
        filas = v36_rows("SELECT capa, variable, valor FROM senal_etiquetas WHERE sig = ? AND valor NOT IN ('sin confirmar', 'sin datos')", (sig,))
        return " | ".join(f"{r['capa']}:{r['variable']}={r['valor']}" for r in filas)
    except Exception:
        return ""


def diagnostico_fuentes() -> str:
    """V3.9.4 /fuentes: revisa SOLO las fuentes gratuitas de fuentes.py. No llama a The Odds API ni a OpenAI.
    Las consultas pasan por el caché de /var/data/v2, así que repetir el comando casi no consume nada."""
    if FUENTES is None:
        return "🧩 <b>fuentes.py: OFF</b>\nEl archivo no cargó. Revisa en los Logs la línea que empieza con [FUENTES]."
    F = FUENTES
    hoy = datetime.now(ET_TZ)
    L = [f"🧩 <b>FUENTES · Real Harvest V3.9.9</b> · {hoy:%d/%m %I:%M %p} ET", "<i>Sin gasto de The Odds API ni OpenAI</i>", ""]

    def ok(b):
        return "✅" if b else "⚠️"

    # CollegeBasketballData
    try:
        if not F.CBBD_KEY:
            L.append("⚠️ <b>CBBD</b>: falta CBBD_API_KEY en Render")
        else:
            eq = len(F._cbbd("/stats/team/season"))
            aj = len(F._cbbd("/ratings/adjusted"))
            ju = len(F._cbbd("/stats/player/season"))
            L.append(f"{ok(eq and aj)} <b>CBBD</b>: clave activa · temporada {F.CBBD_SEASON} · "
                     f"stats {eq} equipos · ratings ajustados {aj} · jugadores {ju}")
            if not (eq and aj):
                L.append("   La clave está cargada pero CBBD no devolvió datos: revisa la clave o la temporada.")
    except Exception as e:
        L.append(f"⚠️ <b>CBBD</b>: {type(e).__name__}")

    # ESPN
    try:
        n_ncaab = len((F.espn_scoreboard("basketball_ncaab", f"{hoy:%Y%m%d}") or {}).get("events", []))
        L.append(f"{ok(n_ncaab)} <b>ESPN</b> calendario NCAAB hoy: {n_ncaab} partidos")
        partes = []
        for sp in ("basketball_nba", "americanfootball_nfl", "icehockey_nhl"):
            partes.append(f"{liga_corta(sp)} {len(F.espn_lesiones_liga(sp))}")
        L.append(f"✅ <b>ESPN</b> lesiones (equipos con reporte): " + " · ".join(partes))
    except Exception as e:
        L.append(f"⚠️ <b>ESPN</b>: {type(e).__name__}")

    # Lesiones NCAAB
    try:
        cv, rw = F.covers_ncaab(), F.rotowire_ncaab()
        n_cv = sum(len(v) for v in cv.values())
        n_rw = sum(len(v) for v in rw.values())
        L.append(f"{ok(cv)} <b>Covers</b> NCAAB: {len(cv)} equipos · {n_cv} bajas")
        L.append(f"{ok(rw)} <b>RotoWire</b> NCAAB: {len(rw)} equipos · {n_rw} bajas"
                 + ("" if rw else " (si sigue en 0, la página carga su lista con código; Covers queda como principal)"))
    except Exception as e:
        L.append(f"⚠️ <b>Lesiones NCAAB</b>: {type(e).__name__}")

    # Google News y Open-Meteo
    try:
        n_news = len(F.noticias_equipo("Duke Blue Devils", "basketball"))
        L.append(f"{ok(n_news)} <b>Google News</b>: {n_news} titulares de prueba (últimos 7 días)")
    except Exception as e:
        L.append(f"⚠️ <b>Google News</b>: {type(e).__name__}")
    try:
        geo = F._traer("https://geocoding-api.open-meteo.com/v1/search", F.TTL["geo"],
                       {"name": "Miami", "count": 1, "language": "en"}) or {}
        L.append(f"{ok(geo.get('results'))} <b>Open-Meteo</b>: {'responde' if geo.get('results') else 'sin respuesta'}")
    except Exception as e:
        L.append(f"⚠️ <b>Open-Meteo</b>: {type(e).__name__}")
    L.append(f"{'✅' if F.APIFY_ACTIVO else '⏸️'} <b>Apify</b>: {'activo' if F.APIFY_ACTIVO else 'apagado (fase 2)'}")

    # Cómo le está yendo a la Llave 2 con datos reales
    try:
        ult = v36_rows("SELECT sig, veredicto FROM llave2 ORDER BY ts DESC LIMIT 10")
        if ult:
            cuentas = []
            for r in ult:
                c = v36_rows("SELECT COUNT(*) AS n FROM senal_etiquetas WHERE sig = ? AND capa = 'B' "
                             "AND valor NOT IN ('sin confirmar', 'sin datos')", (r["sig"],))[0]["n"]
                cuentas.append(int(c or 0))
            sin_cob = sum(1 for r in ult if r["veredicto"] == "SIN COBERTURA")
            L += ["", f"🔑 <b>Últimas {len(ult)} Llave 2</b>: promedio {statistics.mean(cuentas):.1f} de 19 variables con fuente "
                      f"(mín {min(cuentas)} · máx {max(cuentas)}) · SIN COBERTURA {sin_cob}"]
        else:
            L += ["", "🔑 La Llave 2 todavía no ha corrido desde la instalación."]
    except Exception as e:
        L += ["", f"🔑 Llave 2: {type(e).__name__}"]
    return "\n".join(L)


# =====================================================================
# V3.9.5 ÉLITE — BLOQUE 1 (ideas de Sandy)
# =====================================================================
V395_COLS = {"modo": "TEXT", "motivo_observacion": "TEXT", "conflicto_partido": "TEXT",
             "subio_por_alt": "INTEGER", "roi_original": "REAL"}
RANGO_NIVEL = {"micro": 1, "base": 2, "alto": 3, "elite": 4}
VALORES_B = ("a favor", "en contra", "neutral", "sin confirmar")


def v395_migrate():
    """Agrega las 5 columnas nuevas sin tocar ninguna fila existente y llena 'modo' en el historial."""
    cols = _columnas("signals")
    for c, t in V395_COLS.items():
        if c not in cols:
            v36_exec(f"ALTER TABLE signals ADD COLUMN {c} {t}")
    v36_exec("UPDATE signals SET modo = 'COSECHA' WHERE modo IS NULL AND etiqueta = ?", (ETQ_COSECHA,))
    v36_exec("UPDATE signals SET modo = 'LABORATORIO' WHERE modo IS NULL AND etiqueta = ?", (ETQ_CALIB,))
    v36_exec("UPDATE signals SET roi_original = roi_entrada WHERE roi_original IS NULL")


def modo_de(etiqueta) -> str:
    return "COSECHA" if etiqueta == ETQ_COSECHA else "LABORATORIO"


def madurez_clave(clave: str) -> str:
    """Primero lo que Sandy cambió por Telegram (/promover, /laboratorio); luego el mapa vivo (V3.9.8, en el disco);
    al final el diccionario MADUREZ."""
    v = meta_get(f"madurez|{clave}")
    if v in ("COSECHA", "LABORATORIO"):
        return v
    if clave.upper() in PILARES:
        return "COSECHA"                     # V3.9.9: Pilar Base
    if RM360_ON:
        # V4.3: la vertical (lado directo) la gobierna la Regla Maestra 360°
        if RENTA_ON:
            return renta_estado(f"VERT|{clave}")          # V4.5.5: tiene al menos un sub-patrón en Cosecha
        return "COSECHA" if meta_get(f"rm360|VERT|{clave}") == "COSECHA" else "LABORATORIO"
    if MAPA_VIVO_ON:
        a = meta_get(f"madurez_auto|{clave}")
        if a in ("COSECHA", "LABORATORIO"):
            return a
    return MADUREZ.get(clave, MADUREZ_DEFAULT)


def origen_madurez(clave: str) -> str:
    if meta_get(f"madurez|{clave}") in ("COSECHA", "LABORATORIO"):
        return "manual"
    if clave.upper() in PILARES:
        return "pilar"
    if MAPA_VIVO_ON and meta_get(f"madurez_auto|{clave}") in ("COSECHA", "LABORATORIO"):
        return "automático"
    return "base"


def madurez_de(sport: str, fam: str) -> str:
    return madurez_clave(grupo_de(sport, fam))


def _opuesto(lado: dict, fam: str, sel: str) -> bool:
    """Totales contra totales: Over vs Under. Equipo contra equipo (spread/ML): otro equipo.
    Un total contra un mercado de equipo no es lado contrario (es correlación)."""
    if (lado["fam"] == "totals") != (fam == "totals"):
        return False
    return lado["sel"] != sel


def conflicto_en_partido(event_id: str, fam: str, sel: str):
    """V3.9.5 (mejora 2). Devuelve (tipo, texto, fuerza_laboratorio, motivo).
    · Lado contrario de cualquier señal anterior del partido → 🔍 con 🔀 GIRO.
    · El partido ya tiene su entrada 💵 → toda señal posterior va a 🔍 con 📌 CORRELACIÓN.
    · Mismo lado que una señal anterior en 🔍 → solo informa 📌 (puede ser la primera 💵 del partido)."""
    rec = EVENT_ALERTS.get(event_id) or {}
    lados = rec.get("lados") or []
    if not lados:
        return None, None, False, ""
    giro = [l for l in lados if _opuesto(l, fam, sel)]
    if giro:
        l = giro[-1]
        txt = f"🔀 GIRO: lado contrario de {id_visible(l['rh_id'])} ({l['texto']}) en este mismo partido"
        return "GIRO", txt, True, f"🔀 giro: lado contrario de {id_visible(l['rh_id'])} ({l['texto']})"
    cos = [l for l in lados if l["cosecha"]]
    if cos:
        l = cos[0]
        txt = f"📌 CORRELACIÓN: el partido ya tiene su entrada 💵 ({id_visible(l['rh_id'])} · {l['texto']})"
        return "CORRELACION", txt, True, f"📌 correlación: el partido ya tiene su entrada 💵 ({id_visible(l['rh_id'])})"
    l = lados[-1]
    txt = f"📌 Mismo partido que {id_visible(l['rh_id'])} ({l['texto']}, en 🔍)"
    return "CORRELACION_INFO", txt, False, ""


def normalizar_valor_b(valor) -> str:
    """V3.9.5 (mejora 6): cada variable queda en una de 4 casillas, así la suma siempre cuadra."""
    v = str(valor or "sin confirmar").strip().lower()
    if v in VALORES_B:
        return v
    if v.startswith("a favor"):
        return "a favor"
    if v.startswith("en contra"):
        return "en contra"
    if v.startswith("sin confirmar") or v in ("", "sin datos", "no disponible", "desconocido"):
        return "sin confirmar"
    return "neutral"


def submercado_limpio(sub, job: dict) -> str:
    """V3.9.5 (mejora 6): un solo submercado. Si el auditor devuelve una lista de variables, se usa el mercado."""
    if isinstance(sub, (list, tuple)):
        sub = sub[0] if sub else ""
    s = str(sub or "").strip()
    nombres = {k for k, _ in VARIABLES_B} | {k.replace("_", " ") for k, _ in VARIABLES_B}
    invalido = (not s or "," in s or len(s) > 40 or s.lower() in ("sin confirmar", "vacío", "ninguno")
                or any(n in s.lower() for n in nombres))
    if not invalido:
        return s
    mercado = str(job.get("mercado") or "").upper()
    return {"H2H": "H2H", "TOTALS": "Totales", "SPREADS": "Spread"}.get(mercado, mercado.title())


def aplicar_llave2_en_contra(job: dict, motivo: str = "Llave 2 contradice con confianza alta"):
    """V3.9.5 (mejora 3): la Llave 2 encontró contexto fuerte en contra con confianza alta.
    Una 💵 pasa a 🔍 (sin monto); una 🔍 guarda el dato. Queda en 'regla' para medirla en la Capa D.
    V3.9.8: también la usa la Capa E cuando ya es filtro oficial."""
    try:
        if job.get("validada"):
            v36_exec("UPDATE signals SET etiqueta = ?, stake_usd = 0, stake_tier_pct = 0, modo = 'LABORATORIO', "
                     "motivo_observacion = ?, regla = COALESCE(regla, 'llave2') WHERE sig_id = ?",
                     (ETQ_CALIB, motivo, job["sig"]))
            ev_id = (job.get("evento") or {}).get("id")
            rec = EVENT_ALERTS.get(ev_id) if ev_id else None
            if rec:
                rec["tier_pct_sum"] = max(0.0, rec.get("tier_pct_sum", 0.0) - float(job.get("stake_tier_pct") or 0.0))
                for l in rec.get("lados", []):
                    if l.get("sig") == job["sig"]:
                        l["cosecha"] = False
            job["validada"] = False
            job["_bajo_a_lab"] = True
        else:
            v36_exec("UPDATE signals SET motivo_observacion = TRIM(COALESCE(motivo_observacion, '') || ' · ' || ?, ' ·'), "
                     "regla = COALESCE(regla, 'llave2') WHERE sig_id = ?", (motivo, job["sig"]))
    except Exception as e:
        print(f"[V3.9.5] Llave 2 en contra: {type(e).__name__}: {e}")


def texto_madurez() -> str:
    """/madurez: el mapa de verticales con su muestra cerrada (a 1 unidad por señal)."""
    try:
        filas = v36_rows("SELECT deporte, market_fam, cuota_entrada, resultado, COALESCE(clv_pct, clv_novig_pct) AS clv "
                         "FROM signals WHERE resultado IN ('GANADA','PERDIDA','PUSH')")
    except Exception:
        filas = []
    stats = {}
    for r in filas:
        g = grupo_de(r["deporte"], r["market_fam"] or "")
        d = stats.setdefault(g, {"n": 0, "g": 0, "p": 0, "u": 0.0, "clv": []})
        d["n"] += 1
        d["g"] += r["resultado"] == "GANADA"
        d["p"] += r["resultado"] == "PERDIDA"
        d["u"] += _k(r["resultado"], float(r["cuota_entrada"]))
        if r["clv"] is not None:
            d["clv"].append(float(r["clv"]))
    claves = sorted(set(MADUREZ) | set(stats), key=lambda k: (-stats.get(k, {}).get("n", 0), k))
    L = ["🗺️ <b>MAPA DE MADUREZ · liga × mercado</b>", "💵 = Cosecha (lista para invertir) · 🔍 = Invernal", ""]
    sin_muestra = []
    for k in claves:
        estado = madurez_clave(k)
        icono = "💵" if estado == "COSECHA" else "🔍"
        d = stats.get(k)
        if d:
            clv = f" · CLV {statistics.mean(d['clv']) * 100:+.2f}%" if d["clv"] else ""
            org = origen_madurez(k)
            marca = f" ({org})" if org != "base" else ""
            L.append(f"{icono} <b>{esc(k)}</b>{marca}: {d['g']}-{d['p']} en {d['n']} · {d['u'] / d['n']:+.1%} por señal{clv}")
        elif estado == "COSECHA":
            L.append(f"{icono} <b>{esc(k)}</b>: sin señales cerradas todavía")
        else:
            sin_muestra.append(k)
    if sin_muestra:
        L.append(f"🔍 Sin muestra cerrada todavía: {len(sin_muestra)} verticales en invernal")
    L += ["", "Para mover una vertical: /promover NBA TOTALS · /laboratorio NBA TOTALS",
          "Para devolverla al mapa vivo automático: /auto NBA TOTALS"]
    return "\n".join(L)


def cambiar_madurez(texto: str, estado: str) -> str:
    partes = texto.strip().split()[1:]
    if len(partes) < 2:
        return "Escribe la liga y el mercado. Ejemplo: /promover NBA TOTALS"
    liga, fam = partes[0].upper(), partes[1].upper()
    fam = {"TOTAL": "TOTALS", "TOTALES": "TOTALS", "SPREAD": "SPREADS", "ML": "H2H", "MONEYLINE": "H2H"}.get(fam, fam)
    if liga not in LIGA_IMPORT or fam not in ("TOTALS", "SPREADS", "H2H"):
        return f"No reconozco {esc(liga)} {esc(fam)}. Ligas: {', '.join(LIGA_IMPORT)} · mercados: TOTALS, SPREADS, H2H"
    if estado == "AUTO":
        meta_set(f"madurez|{liga}|{fam}", "")
        actual = madurez_clave(f"{liga}|{fam}")
        return (f"Listo: <b>{liga}|{fam}</b> vuelve al mapa vivo automático "
                f"(hoy en {'💵 COSECHA' if actual == 'COSECHA' else '❄️ INVERNAL'}).")
    meta_set(f"madurez|{liga}|{fam}", estado)
    icono = "💵 COSECHA" if estado == "COSECHA" else "❄️ INVERNAL"
    return f"Listo: <b>{liga}|{fam}</b> queda en {icono} (manual: el mapa vivo la respeta). Aplica desde la próxima señal."


def lineas_subio_alt() -> list:
    try:
        filas = v36_rows("SELECT cuota_entrada, resultado, COALESCE(clv_pct, clv_novig_pct) AS clv FROM signals "
                         "WHERE subio_por_alt = 1 AND resultado IS NOT NULL")
    except Exception:
        return []
    m = _medir(filas)
    if not m:
        return []
    clv = f" · CLV {m[4] * 100:+.2f}%" if m[4] is not None else ""
    return [f"⬆️ Subieron por Alt: {m[1]}-{m[2]} en {m[0]} · {m[3]:+.1%} por señal{clv}"]


# =====================================================================
# V3.9.8 ÉLITE — MAPA VIVO · PISOS DINÁMICOS · CAPA E (todo guardado en /var/data/v2)
# =====================================================================

def v398_migrate():
    v36_exec("""CREATE TABLE IF NOT EXISTS capa_e (
                    sig TEXT PRIMARY KEY, rh_id TEXT, ganador TEXT, prob REAL, p_mercado REAL,
                    lectura TEXT, ts TEXT)""")


def _stats_vertical(filas):
    """(n, ganadas, perdidas, roi por señal a 1 u, CLV promedio o None, % que le ganó al cierre o None, n con cierre)"""
    if not filas:
        return None
    n = len(filas)
    g = sum(1 for r in filas if r["resultado"] == "GANADA")
    p = sum(1 for r in filas if r["resultado"] == "PERDIDA")
    roi = sum(_k(r["resultado"], float(r["cuota_entrada"])) for r in filas) / n
    clvs = [float(r["clv"]) for r in filas if r["clv"] is not None]
    clv = statistics.mean(clvs) if clvs else None
    gana = (sum(1 for c in clvs if c > 0) / len(clvs)) if clvs else None
    return n, g, p, roi, clv, gana, len(clvs)


def _txt_stats(st) -> str:
    n, g, p, roi, clv, gana, _ = st
    t = f"{g}-{p} en {n} · {roi:+.1%} por señal"
    if clv is not None:
        t += f" · CLV {clv * 100:+.2f}%"
    if gana is not None:
        t += f" · le gana al cierre {gana:.0%}"
    return t


def revisar_mapa_vivo() -> list:
    """V3.9.8 (idea de Sandy): cada noche sube a 💵 lo que ya rinde en vivo y regresa a 🔍 lo que dejó de rendir.
    Lo que Sandy movió a mano con /promover o /laboratorio no se toca. V4.3: con la Regla 360° activa no corre."""
    if not MAPA_VIVO_ON or RM360_ON:
        return []
    try:
        filas = v36_rows("SELECT deporte, market_fam, cuota_entrada, resultado, commence_utc, "
                         "COALESCE(clv_pct, clv_novig_pct) AS clv FROM signals "
                         "WHERE resultado IN ('GANADA','PERDIDA','PUSH') ORDER BY commence_utc")
    except Exception as e:
        print(f"[MAPA VIVO] {type(e).__name__}: {e}")
        return []
    grupos = {}
    for r in filas:
        if r["market_fam"] in ("spreads", "totals", "h2h"):
            grupos.setdefault(grupo_de(r["deporte"], r["market_fam"]), []).append(r)
    cambios = []
    for g, fs in sorted(grupos.items()):
        if origen_madurez(g) in ("manual", "pilar"):
            continue
        estado = madurez_clave(g)
        todo = _stats_vertical(fs)
        ultimas = _stats_vertical(fs[-MV_BAJA_N:]) if len(fs) >= MV_BAJA_N else None
        if estado != "COSECHA":
            sube = (todo[0] >= MV_PROMO_N and todo[3] > 0 and todo[4] is not None and todo[4] > 0
                    and todo[6] >= MV_PROMO_MIN_CLV_N and (todo[5] or 0) >= MV_PROMO_GANA_CIERRE
                    and (ultimas is None or ultimas[3] > 0))
            if sube:
                meta_set(f"madurez_auto|{g}", "COSECHA")
                cambios.append(f"🌾 <b>{esc(g)}</b> sube a 💵 Cosecha: {_txt_stats(todo)}.")
        elif ultimas is not None and ultimas[3] < 0 and ultimas[4] is not None and ultimas[4] < 0:
            meta_set(f"madurez_auto|{g}", "LABORATORIO")
            cambios.append(f"🔍 <b>{esc(g)}</b> vuelve a Invernal para seguir afinándose: últimas {MV_BAJA_N} "
                           f"{_txt_stats(ultimas)}.")
    return cambios


def aplicar_pisos_auto() -> list:
    """V3.9.8: las propuestas de piso se aplican solas en el cierre (un paso por noche, piso duro 2.0%)."""
    if not PISOS_AUTO_ON:
        return []
    salida = []
    try:
        for r in v36_rows("SELECT clave, valor, motivo FROM ajustes WHERE estado = 'propuesto'"):
            valor = max(PISO_DURO, float(r["valor"]))
            v36_exec("UPDATE ajustes SET estado = 'aplicado', valor = ? WHERE clave = ?", (valor, r["clave"]))
            salida.append(f"📏 <b>{esc(r['clave'].split('|', 1)[1])}</b>: piso aplicado en {valor:.1%} · {esc(r['motivo'] or '')}")
    except Exception as e:
        print(f"[PISOS] {type(e).__name__}: {e}")
    PISO_CACHE["ts"] = -1e9
    return salida


def _filas_capa_e():
    try:
        return v36_rows("""SELECT e.prob, e.p_mercado, s.resultado, s.cuota_entrada,
                           COALESCE(s.clv_pct, s.clv_novig_pct) AS clv
                           FROM capa_e e JOIN signals s ON s.sig_id = e.sig
                           WHERE s.resultado IN ('GANADA','PERDIDA','PUSH') AND e.prob IS NOT NULL""")
    except Exception:
        return []


def capa_e_activa() -> bool:
    """V4.3.6 (decisión de Sandy): la Capa E nunca es filtro; solo se mide en silencio."""
    return False


def _medir_capa_e():
    filas = _filas_capa_e()
    resp = [r for r in filas if r["p_mercado"] is not None and float(r["prob"]) >= float(r["p_mercado"])]
    nores = [r for r in filas if r["p_mercado"] is not None and float(r["prob"]) < float(r["p_mercado"])]
    dec = [r for r in filas if r["resultado"] in ("GANADA", "PERDIDA") and r["p_mercado"] is not None]
    brier_e = statistics.mean((float(r["prob"]) - (r["resultado"] == "GANADA")) ** 2 for r in dec) if dec else None
    brier_m = statistics.mean((float(r["p_mercado"]) - (r["resultado"] == "GANADA")) ** 2 for r in dec) if dec else None
    return len(filas), _stats_vertical(resp), _stats_vertical(nores), brier_e, brier_m


def lineas_capa_e() -> list:
    if not CAPA_E_ON:
        return ["Capa E apagada (variable CAPA_E en Render)."]
    n, resp, nores, be, bm = _medir_capa_e()
    estado = (f"Regla Maestra 360° · lado directo {modulo_estado('CAPAE').lower()} · ángulo opuesto "
              f"{modulo_estado('CAPAE_OPUESTO').lower()} · {n} cerradas · sube con {RM_TXT}")
    L = [f"Estado: {estado}"]
    if resp:
        L.append(f"Cuando respalda la señal: {_txt_stats(resp)}")
    if nores:
        L.append(f"Cuando no la respalda: {_txt_stats(nores)}")
    if be is not None:
        L.append(f"Precisión (Brier, más bajo es mejor): Capa E {be:.3f} · mercado {bm:.3f}")
    if n == 0:
        L.append("Todavía sin señales cerradas con lectura de la Capa E; se llena sola con cada Llave 2.")
    return L


def revisar_capa_e() -> list:
    """V4.3.6 (decisión de Sandy): la Capa E no se vuelve filtro con 50 cerradas ni con ningún número.
    Si una versión anterior la dejó activada en el disco, se apaga en silencio."""
    try:
        if meta_get("capa_e_activa") == "on":
            meta_set("capa_e_activa", "off")
    except Exception:
        pass
    return []


def lab_silencioso() -> bool:
    v = meta_get("lab_silencioso")
    return LAB_SILENCIOSO_DEF if v not in ("on", "off") else v == "on"


def lineas_graduandose(maximo: int = 10) -> list:
    """Verticales en 🔍 guardadas en el disco y qué tan cerca están de graduarse a 💵."""
    try:
        filas = v36_rows("SELECT deporte, market_fam, cuota_entrada, resultado, commence_utc, "
                         "COALESCE(clv_pct, clv_novig_pct) AS clv FROM signals "
                         "WHERE resultado IN ('GANADA','PERDIDA','PUSH') ORDER BY commence_utc")
    except Exception:
        return []
    grupos = {}
    for r in filas:
        if r["market_fam"] in ("spreads", "totals", "h2h"):
            grupos.setdefault(grupo_de(r["deporte"], r["market_fam"]), []).append(r)
    items = []
    for g, fs in grupos.items():
        if madurez_clave(g) == "COSECHA":
            continue
        st = _stats_vertical(fs)
        if st[0] < 5:
            continue
        falta = []
        if st[0] < MV_PROMO_N:
            falta.append(f"{MV_PROMO_N - st[0]} señales más")
        if st[3] <= 0:
            falta.append("ROI positivo")
        if st[4] is None or st[4] <= 0:
            falta.append("CLV positivo")
        if (st[5] or 0) < MV_PROMO_GANA_CIERRE:
            falta.append(f"{MV_PROMO_GANA_CIERRE:.0%} ganando al cierre")
        manual = " · en 🔍 por decisión manual" if origen_madurez(g) == "manual" else ""
        estado = ("✅ lista: se gradúa en el próximo cierre" if not falta and not manual
                  else "le falta: " + ", ".join(falta) if falta else "cumple todo")
        items.append((len(falta), -st[0], f"<b>{esc(g)}</b> · {st[0]}/{MV_PROMO_N} · {_txt_stats(st)} · {estado}{manual}"))
    return [x[2] for x in sorted(items)[:maximo]]


def balance_4am() -> str:
    """V3.9.8 (regla 2 de Sandy): balance integral del ecosistema cada madrugada."""
    ahora = datetime.now(timezone.utc)
    desde = (ahora - timedelta(hours=24)).isoformat(timespec="seconds")
    L = [f"🌙 <b>BALANCE DEL ECOSISTEMA · LA VOZ DEL RADAR · {datetime.now(ET_TZ):%d/%m} 4 AM</b>", ""]
    # (a) cómo cerró la Cosecha (V4.2: con marcador, GANADA / DIFERENTE e incluye el 🌊 Flujo Puro con dinero real)
    cos = []
    try:
        for r in v36_rows("SELECT rh_id, juego, seleccion, linea, market_fam, cuota_entrada, stake_usd, neto_usd, resultado, "
                          "marcador, commence_utc FROM signals WHERE etiqueta = ? AND COALESCE(stake_usd, 0) > 0 "
                          "AND resultado IN ('GANADA','PERDIDA','PUSH') AND settled_utc >= ?", (ETQ_COSECHA, desde)):
            cos.append({"origen": id_visible(r["rh_id"]), "juego": r["juego"], "fam": r["market_fam"],
                        "sel": _sel_txt(r["seleccion"], r["linea"], r["market_fam"]), "cuota": float(r["cuota_entrada"]),
                        "stake": float(r["stake_usd"] or 0), "neto": float(r["neto_usd"] or 0), "res": r["resultado"],
                        "marcador": r["marcador"] or "", "com": r["commence_utc"] or ""})
    except Exception as e:
        print(f"[BALANCE] señales: {type(e).__name__}: {e}")
    try:
        for r in v36_rows("SELECT sig, juego, seleccion, linea, fam, cuota, stake_usd, neto_usd, resultado, marcador, commence_utc "
                          "FROM flujo WHERE COALESCE(stake_usd, 0) > 0 AND resultado IN ('GANADA','PERDIDA','PUSH') "
                          "AND settled_utc >= ?", (desde,)):
            cos.append({"origen": "🐺 Competidor B" if str(r["sig"]).startswith("dog|") else "🌊 Flujo", "juego": r["juego"], "fam": r["fam"],
                        "sel": _sel_txt(r["seleccion"], r["linea"], r["fam"]), "cuota": float(r["cuota"]),
                        "stake": float(r["stake_usd"] or 0), "neto": float(r["neto_usd"] or 0), "res": r["resultado"],
                        "marcador": r["marcador"] or "", "com": r["commence_utc"] or ""})
    except Exception as e:
        print(f"[BALANCE] flujo: {type(e).__name__}: {e}")
    try:
        for r in v36_rows("SELECT juego, seleccion, linea, fam, cuota, stake_usd, neto_usd, resultado, marcador, commence_utc "
                          "FROM sombra WHERE COALESCE(stake_usd, 0) > 0 AND resultado IN ('GANADA','PERDIDA','PUSH') "
                          "AND settled_utc >= ?", (desde,)):
            cos.append({"origen": "🪞 Espejo", "juego": r["juego"], "fam": r["fam"],
                        "sel": _sel_txt(r["seleccion"], r["linea"], r["fam"]), "cuota": float(r["cuota"]),
                        "stake": float(r["stake_usd"] or 0), "neto": float(r["neto_usd"] or 0), "res": r["resultado"],
                        "marcador": r["marcador"] or "", "com": r["commence_utc"] or ""})
    except Exception as e:
        print(f"[BALANCE] espejo: {type(e).__name__}: {e}")
    cos.sort(key=lambda x: x["com"])
    L.append("💵 <b>Cosecha de las últimas 24 h</b> (señales, 🌊 Flujo Puro, 🐺 Competidor B y 🪞 Espejo con dinero real)")
    if cos:
        g = sum(1 for r in cos if r["res"] == "GANADA")
        p = sum(1 for r in cos if r["res"] == "PERDIDA")
        pu = sum(1 for r in cos if r["res"] == "PUSH")
        inv = sum(r["stake"] for r in cos)
        neto = sum(r["neto"] for r in cos)
        L.append(f"• {g} GANADA · {p} DIFERENTE" + (f" · {pu} PUSH" if pu else "") + f" en {len(cos)} · invertido "
                 f"${inv:,.2f} · resultado {neto:+,.2f} USD" + (f" · ROI real {neto / inv:+.1%}" if inv > 0 else ""))
        for r in cos[:20]:
            com = parse_iso(r["com"])
            hora = f"{int(com.astimezone(ET_TZ).strftime('%I'))}:{com.astimezone(ET_TZ):%M %p}" if com else ""
            palabra = {"GANADA": "GANADA", "PERDIDA": "DIFERENTE"}.get(r["res"], r["res"])
            sel = f"{r['sel']} (ML)" if r["fam"] == "h2h" else r["sel"]
            L.append(f"  {hora} · {esc(r['juego'])} · {esc(sel)} @ {dec_a_am(r['cuota'])} · "
                     f"{esc(r['marcador'] or 'marcador sin dato')} · {palabra} · ${r['stake']:,.2f} · {r['origen']}")
    else:
        L.append("• Sin Cosecha cerrada en las últimas 24 h; el bankroll queda blindado en reserva.")
    L.append(f"• Bankroll: <b>${bankroll_actual():,.2f}</b> (inicio ${BANKROLL_USD:,.2f})")
    # (b) verticales en el disco acercándose a graduarse
    L.append(f"• {texto_escudo()}")
    L += ["", f"⚖️ <b>Camino a la Cosecha</b> (Regla Maestra 360°: {RM_TXT})"]
    L += [f"• {x}" for x in lineas_progreso()]
    comb = lineas_combinadas()
    if comb:
        L += ["", "🎯 <b>Combinadas en el disco</b>"] + [f"• {x}" for x in comb]
    # (c) lo que se movió esta noche
    cambios = lineas_aprendizaje()
    L += ["", "🗺️ <b>Promociones y pisos de esta noche</b>"] + ([f"• {x}" for x in cambios] if cambios else
                                                              ["• Sin movimientos esta noche."])
    if VOZ_PROACTIVA_ON:              # V4.4: la voz dice qué carriles aceleran y cuáles entran en zona de ajuste
        acel, ajuste = lineas_voz_carriles()
        L += ["", "🚀 <b>Carriles acelerando</b> (CLV de cierre de los últimos 5 subiendo)"] + \
             ([f"• {x}" for x in acel] if acel else ["• Ningún carril acelerando esta noche; seguimos midiendo."])
        L += ["", "🔧 <b>En zona de ajuste</b> (M5 bajo 0.0% o 3 de 5 cierres en contra)"] + \
             ([f"• {x}" for x in ajuste] if ajuste else ["• Ningún carril en zona de ajuste."])
    if CARRILES_ON and carriles:
        perm = lineas_permanencia()
        L += ["", "⏳ <b>Permanencia en Telegram</b> (carriles operando como Inversión Validada)"] + \
             ([f"• {esc(x)}" for x in perm] if perm else ["• Ningún carril en Telegram ahora mismo."])
    if VIDA_ON and vida:
        L += ["", "🌱 <b>Vida de los patrones</b> (desde que llegan a Telegram)"] + [f"• {esc(x)}" for x in lineas_vida()]
    return "\n".join(L)


def aprendizaje_noche() -> list:
    """Se ejecuta en el cierre de las 4 AM; lo que cambió queda en el disco para La Voz de las 9 AM."""
    cambios = []
    for f in (aplicar_pisos_auto, revisar_mapa_vivo, regla_maestra):      # V4.3.6: la Capa E ya no se activa como filtro
        try:
            cambios += f()
        except Exception as e:
            print(f"[V3.9.8] {f.__name__}: {type(e).__name__}: {e}")
    try:
        # V3.9.9: lo que la Regla Maestra movió durante el día también entra al balance
        d = json.loads(meta_get("aprendizaje_dia") or "{}")
        cambios = (d.get("cambios") or []) + cambios
        meta_set("aprendizaje_dia", "{}")
    except Exception:
        pass
    # V3.9.9: la fecha es la de la noche que se cierra (el cierre de las 4 AM del 11/12 habla del 10/12)
    noche = (datetime.now(ET_TZ) - timedelta(days=1)).strftime("%d/%m")
    meta_set("aprendizaje_noche", json.dumps({"fecha": noche, "cambios": cambios}, ensure_ascii=False))
    return cambios


def lineas_aprendizaje(solo_cambios: bool = False) -> list:
    try:
        d = json.loads(meta_get("aprendizaje_noche") or "{}")
    except Exception:
        d = {}
    cambios = d.get("cambios") or []
    if not cambios and solo_cambios:
        return []
    if not cambios:
        return [f"Anoche ({d.get('fecha', '—')}) ninguna vertical completó su {RM360_N} de {RM360_N}; "
                f"los pisos se mantuvieron."] if d else []
    return cambios


# =====================================================================
# V3.9.9 ÉLITE — REGLA MAESTRA · COMBINADAS · FLUJO PURO (ideas de Sandy)
#   Todo nace en silencio en /var/data/v2, se mide con resultado y CLV, sube a 💵 con 5 de 7
#   y vuelve al disco con 2 fallos seguidos. Los Pilares Base (NCAAB|TOTALS, NCAAB|H2H) no bajan nunca.
# =====================================================================
MODULOS = {"COMB_CRUZADA": "🎯 Combinadas · Sinergia Cruzada", "COMB_INTERNA": "🎯 Combinadas · Sinergia Interna",
           "FLUJO": "🌊 Canalizador de Flujo Puro",
           "ALT": "📐 Compuerta Alt-Line NCAAB",   # V3.9.9.2: la Regla Maestra abre y cierra la compuerta
           "BIBNO": "📚 Bloque NO de la biblioteca",
           "DOG": "🐺 Competidor B · Underdogs +110 a +200",
           "CAPAE": "🧭 Capa E · lado directo (respalda la señal)",            # V4.3.7: Capa E 360°
           "CAPAE_OPUESTO": "🧭 Capa E · ángulo opuesto 360° (no respalda la señal)"}
if CAPAE_SPLIT_ON:   # V4.4: Over y Under con llaves independientes; CAPAE_OPUESTO queda para spreads y moneyline
    MODULOS["CAPAE_OPUESTO"] = "🧭 Capa E · ángulo opuesto 360° · spreads y moneyline"
    MODULOS["CAPAE_OP_OVER"] = "🧭 Capa E · ángulo opuesto · Over"
    MODULOS["CAPAE_OP_UNDER"] = "🧭 Capa E · ángulo opuesto · Under"
if FLUJO_SPLIT_ON:   # V4.4: carril propio para Totales y para Spreads; FLUJO queda para moneyline
    MODULOS["FLUJO"] = "🌊 Flujo Puro · moneyline"
    MODULOS["FLUJO_TOTALS"] = "🌊 Flujo Puro · Totales"
    MODULOS["FLUJO_SPREADS"] = "🌊 Flujo Puro · Spreads"
FLUJO_NOMBRES = ("FLUJO", "FLUJO_TOTALS", "FLUJO_SPREADS")
CAPAE_OP_NOMBRES = ("CAPAE_OPUESTO", "CAPAE_OP_OVER", "CAPAE_OP_UNDER")


def nombre_flujo(fam: str) -> str:
    """V4.4: el carril del Flujo Puro según el mercado (totales, spreads o moneyline)."""
    if not FLUJO_SPLIT_ON:
        return "FLUJO"
    return {"totals": "FLUJO_TOTALS", "spreads": "FLUJO_SPREADS"}.get(fam or "", "FLUJO")


def nombre_capae(prob_e: float, p_mer: float, fam, sel) -> str:
    """V4.4: lado directo, o ángulo opuesto separado en Over y Under cuando es un total."""
    if prob_e >= p_mer:
        return "CAPAE"
    if CAPAE_SPLIT_ON and fam == "totals":
        s = str(sel or "").strip().lower()
        if s.startswith("over"):
            return "CAPAE_OP_OVER"
        if s.startswith("under"):
            return "CAPAE_OP_UNDER"
    return "CAPAE_OPUESTO"   # V4.3.3: compite en paralelo con el Ecosistema A   # V4.3: lo gobierna la Regla Maestra 360°


def v42_migrate():
    """V4.2: marcador en sombra y flujo; motivo en flujo (por qué una entrada graduada se quedó en silencio)."""
    for tabla, cols in (("sombra", {"marcador": "TEXT", "stake_usd": "REAL", "neto_usd": "REAL", "tg_msg_id": "INTEGER",
                                    "estado": "TEXT"}),                       # V4.3: 🪞 ESPEJO con dinero real
                        ("flujo", {"marcador": "TEXT", "motivo": "TEXT",
                                   "modulo": "TEXT"})):                     # V4.3.3: FLUJO o DOG (Competidor B)
        try:
            existentes = _columnas(tabla)
        except Exception:
            continue
        for c, t in cols.items():
            if c not in existentes:
                v36_exec(f"ALTER TABLE {tabla} ADD COLUMN {c} {t}")


def v399_migrate():
    v36_exec("""CREATE TABLE IF NOT EXISTS combinadas (
        id TEXT PRIMARY KEY, clave TEXT UNIQUE, created_utc TEXT, dia TEXT, tipo TEXT, piezas TEXT, detalle TEXT,
        cuota REAL, p_ref REAL, roi REAL, primer_inicio TEXT, estado TEXT, stake_usd REAL DEFAULT 0, tg_msg_id INTEGER,
        resultado TEXT, neto_u REAL, neto_usd REAL, clv_pct REAL, settled_utc TEXT)""")
    v36_exec("""CREATE TABLE IF NOT EXISTS flujo (
        sig TEXT PRIMARY KEY, created_utc TEXT, event_id TEXT, deporte TEXT, juego TEXT, commence_utc TEXT,
        mercado TEXT, fam TEXT, seleccion TEXT, linea REAL, cuota REAL, p_ref REAL, roi REAL, dp REAL, fuente TEXT,
        estado TEXT, stake_usd REAL DEFAULT 0, tg_msg_id INTEGER, resultado TEXT, neto_u REAL, neto_usd REAL,
        settled_utc TEXT, clv_pct REAL, linea_cierre REAL, fuente_cierre TEXT, p_cierre_fair REAL, cuota_cierre REAL)""")


def modulo_estado(nombre: str) -> str:
    if RENTA_ON:
        return renta_estado(f"MOD|{nombre}")
    v = meta_get(f"modulo|{nombre}")
    return v if v in ("COSECHA", "LABORATORIO") else "LABORATORIO"


def _fila_rm(resultado, cuota, clv, inv=False, roi=None):
    # V4.4: roi = ventaja de entrada (CLV al inicio) para la ⚡ Doble Alineación
    return {"resultado": resultado, "cuota_entrada": cuota, "clv": clv, "inv": bool(inv), "roi": roi}


def _roi_de(r):
    try:
        return float(r["roi"]) if "roi" in r.keys() and r["roi"] is not None else None
    except Exception:
        return None


def _rm_decidir(nombre: str, filas: list, estado: str, clave_estado: str, clave_subio: str):
    """Aplica la Regla Maestra a una lista de cerradas en orden. Devuelve el texto del cambio o None."""
    filas = [f for f in filas if f["resultado"] in ("GANADA", "PERDIDA", "PUSH")]
    if estado != "COSECHA":
        ult = filas[-RM_VENTANA:]
        if len(ult) < RM_VENTANA:
            return None
        st = _stats_vertical(ult)
        if st[1] >= RM_GANADAS and st[3] > 0 and st[4] is not None and st[4] > 0 and st[6] >= RM_MIN_CLV_N:
            meta_set(clave_estado, "COSECHA")
            meta_set(clave_subio, len(filas))
            return f"🌾 <b>{esc(nombre)}</b> sube a 💵 Cosecha con la Regla Maestra: últimas {RM_VENTANA} {_txt_stats(st)}."
        return None
    desde = int(meta_get(clave_subio, "0") or 0)
    tras = [f for f in filas[desde:] if f["resultado"] != "PUSH"]
    cola = tras[-RM_FALLOS:]
    if len(cola) == RM_FALLOS and all(f["resultado"] == "PERDIDA" for f in cola):
        meta_set(clave_estado, "LABORATORIO")
        meta_set(clave_subio, "0")
        return (f"🔍 <b>{esc(nombre)}</b> hiberna en el disco tras {RM_FALLOS} "
                f"{'fallo' if RM_FALLOS == 1 else 'fallos seguidos'}; sigue midiéndose en silencio sin dinero real y "
                f"vuelve sola a 💵 cuando valide otra vez {RM_TXT}.")
    return None


BIBNO_CACHE = {"ts": -1e9, "v": (False, 0, None)}


def _filas_bibno():
    """Señales cuyo único freno para ser 💵 fue la biblioteca (y las que ya entraron como bloque graduado)."""
    return v36_rows("SELECT resultado, cuota_entrada AS cuota, COALESCE(clv_pct, clv_novig_pct) AS clv_pct, roi_entrada AS roi, "
                    "CASE WHEN etiqueta = ? AND COALESCE(stake_usd, 0) > 0 THEN 1 ELSE 0 END AS inv FROM signals "
                    "WHERE (regla = 'bibno' OR motivo_observacion LIKE ?) AND resultado IN ('GANADA','PERDIDA','PUSH') "
                    "ORDER BY commence_utc", (ETQ_COSECHA, BIBNO_PREFIJO + "%"))


def bibno_elegible(force: bool = False):
    """(elegible, n_cerradas, stats). Elegible con BIBNO_MIN_N cerradas y ROI positivo a 1 unidad."""
    if not force and time.monotonic() - BIBNO_CACHE["ts"] < 300:
        return BIBNO_CACHE["v"]
    try:
        filas = [_fila_rm(r["resultado"], r["cuota"], r["clv_pct"]) for r in _filas_bibno()]
    except Exception as e:
        print(f"[BIBNO] {type(e).__name__}: {e}")
        filas = []
    st = _stats_vertical(filas) if filas else None
    ok = BIBNO_ON and (st is not None and st[0] >= BIBNO_MIN_N and st[3] > 0 if BIBNO_MIN_N > 0 else True)
    BIBNO_CACHE.update(ts=time.monotonic(), v=(ok, st[0] if st else 0, st))
    return BIBNO_CACHE["v"]


def bibno_en_cosecha() -> bool:
    return BIBNO_ON and bibno_elegible()[0] and modulo_estado("BIBNO") == "COSECHA"


def bibno_texto() -> str:
    ok, n, st = bibno_elegible()
    if BIBNO_MIN_N <= 0:
        return (f"Regla Maestra 360° · {modulo_estado('BIBNO').lower()} · {n} cerradas"
                + (f" · {_txt_stats(st)}" if st else ""))
    base = f"{n}/{BIBNO_MIN_N} cerradas" + (f" · {_txt_stats(st)}" if st else "")
    return base + (" · elegible" if ok else " · midiendo")


REGLA_CAPAE = {"CAPAE": "capae", "CAPAE_OPUESTO": "capae_op", "CAPAE_OP_OVER": "capae_op_over",
               "CAPAE_OP_UNDER": "capae_op_under"}


def _filas_modulo(nombre: str) -> list:
    try:
        if nombre == "BIBNO":
            rows = _filas_bibno()
        elif nombre == "ALT":
            # V3.9.9.2: todas las alternativas NCAAB (💵 y 🔍) con Δ dentro de la compuerta, en orden de partido
            rows = v36_rows("SELECT resultado, cuota_entrada AS cuota, COALESCE(clv_pct, clv_novig_pct) AS clv_pct, "
                            "roi_entrada AS roi, CASE WHEN etiqueta = ? AND COALESCE(stake_usd, 0) > 0 THEN 1 ELSE 0 END AS inv "
                            "FROM signals WHERE deporte = 'basketball_ncaab' AND market_fam IN ('totals','spreads') "
                            "AND COALESCE(alt_delta, 0) > 0 AND alt_delta <= ? "
                            "AND resultado IN ('GANADA','PERDIDA','PUSH') ORDER BY commence_utc",
                            (ETQ_COSECHA, ALT_MAX_COMPUERTA))
        elif nombre in FLUJO_NOMBRES:
            # V4.4: cada carril del Flujo Puro con su propio mercado (sin división: todo el Flujo como antes)
            if not FLUJO_SPLIT_ON:
                fam_sql = ""
            elif nombre == "FLUJO_TOTALS":
                fam_sql = "AND fam = 'totals' "
            elif nombre == "FLUJO_SPREADS":
                fam_sql = "AND fam = 'spreads' "
            else:
                fam_sql = "AND COALESCE(fam, '') NOT IN ('totals', 'spreads') "
            rows = v36_rows("SELECT resultado, cuota, clv_pct, roi, CASE WHEN COALESCE(stake_usd, 0) > 0 THEN 1 ELSE 0 END "
                            "AS inv FROM flujo WHERE COALESCE(modulo, 'FLUJO') = 'FLUJO' " + fam_sql +
                            "AND resultado IN ('GANADA','PERDIDA','PUSH') ORDER BY commence_utc, created_utc")
        elif nombre == "CAPAE" or nombre in CAPAE_OP_NOMBRES:
            # V4.3.7: cada señal con lectura de la Capa E, en orden de partido; directo si respalda, opuesto si no
            # V4.4: el ángulo opuesto se separa en Over, Under y el resto (spreads y moneyline)
            cmp_ = ">=" if nombre == "CAPAE" else "<"
            extra, reglas = "", (REGLA_CAPAE[nombre],)
            if CAPAE_SPLIT_ON and nombre == "CAPAE_OP_OVER":
                extra, reglas = "AND s.market_fam = 'totals' AND LOWER(s.seleccion) LIKE 'over%' ", ("capae_op_over", "capae_op")
            elif CAPAE_SPLIT_ON and nombre == "CAPAE_OP_UNDER":
                extra, reglas = "AND s.market_fam = 'totals' AND LOWER(s.seleccion) LIKE 'under%' ", ("capae_op_under", "capae_op")
            elif CAPAE_SPLIT_ON and nombre == "CAPAE_OPUESTO":
                extra = "AND COALESCE(s.market_fam, '') <> 'totals' "
            rows = v36_rows("SELECT s.resultado, s.cuota_entrada AS cuota, COALESCE(s.clv_pct, s.clv_novig_pct) AS clv_pct, "
                            "s.roi_entrada AS roi, CASE WHEN s.etiqueta = ? AND COALESCE(s.stake_usd, 0) > 0 AND s.regla IN "
                            f"({','.join('?' * len(reglas))}) THEN 1 ELSE 0 END "
                            "AS inv FROM capa_e e JOIN signals s ON s.sig_id = e.sig "
                            f"WHERE e.prob IS NOT NULL AND e.p_mercado IS NOT NULL AND e.prob {cmp_} e.p_mercado "
                            + extra + "AND s.resultado IN ('GANADA','PERDIDA','PUSH') ORDER BY s.commence_utc",
                            (ETQ_COSECHA,) + tuple(reglas))
        elif nombre == "DOG":
            rows = v36_rows("SELECT resultado, cuota, clv_pct, roi, CASE WHEN COALESCE(stake_usd, 0) > 0 THEN 1 ELSE 0 END "
                            "AS inv FROM flujo WHERE modulo = 'DOG' AND resultado IN ('GANADA','PERDIDA','PUSH') "
                            "ORDER BY commence_utc, created_utc")
        else:
            tipo = "CRUZADA" if nombre == "COMB_CRUZADA" else "INTERNA"
            rows = v36_rows("SELECT resultado, cuota, clv_pct, roi, CASE WHEN COALESCE(stake_usd, 0) > 0 THEN 1 ELSE 0 END "
                            "AS inv FROM combinadas WHERE tipo = ? AND "
                            "resultado IN ('GANADA','PERDIDA','PUSH') ORDER BY primer_inicio, created_utc", (tipo,))
    except Exception:
        return []
    return [_fila_rm(r["resultado"], r["cuota"], r["clv_pct"], r["inv"], _roi_de(r)) for r in rows]


# ---------------- V4.3 · ⚖️ Regla Maestra 360° (decisión de Sandy) ----------------

def _rm360_cerradas(filas: list) -> list:
    """Solo GANADA / PERDIDA cuentan para la racha (un PUSH no suma ni resta)."""
    return [f for f in filas if f["resultado"] in ("GANADA", "PERDIDA")]


def _filas_verticales() -> dict:
    """Lado directo: todas las señales cerradas de cada liga|mercado, en orden de partido."""
    out = {}
    try:
        for r in v36_rows("SELECT deporte, market_fam, cuota_entrada, resultado, COALESCE(clv_pct, clv_novig_pct) AS clv, "
                          "roi_entrada AS roi, "
                          "CASE WHEN etiqueta = ? AND COALESCE(stake_usd, 0) > 0 THEN 1 ELSE 0 END AS inv FROM signals "
                          "WHERE resultado IN ('GANADA','PERDIDA','PUSH') ORDER BY commence_utc", (ETQ_COSECHA,)):
            if r["market_fam"] in ("spreads", "totals", "h2h"):
                out.setdefault(grupo_de(r["deporte"], r["market_fam"]), []).append(
                    _fila_rm(r["resultado"], r["cuota_entrada"], r["clv"], r["inv"], _roi_de(r)))
    except Exception as e:
        print(f"[360] verticales: {type(e).__name__}: {e}")
    return out


def _filas_espejos() -> dict:
    """ESPEJO: el lado contrario medido en sombra de cada liga|mercado (CLV neto contra el cierre sin margen)."""
    out = {}
    try:
        for r in v36_rows("SELECT deporte, fam, cuota, resultado, clv_pct, roi, "
                          "CASE WHEN COALESCE(stake_usd, 0) > 0 THEN 1 ELSE 0 END AS inv FROM sombra "
                          "WHERE COALESCE(origen, '') <> '' AND resultado IN ('GANADA','PERDIDA','PUSH') "
                          "ORDER BY commence_utc, created_utc"):
            if r["fam"] in ("spreads", "totals", "h2h"):
                out.setdefault(grupo_de(r["deporte"], r["fam"]), []).append(
                    _fila_rm(r["resultado"], r["cuota"], r["clv_pct"], r["inv"], _roi_de(r)))
    except Exception as e:
        print(f"[360] espejos: {type(e).__name__}: {e}")
    return out


def _rm360_claves(patron: str):
    """Claves en el disco: módulos usan su estado de siempre (modulo|X); verticales y espejos, rm360|…"""
    if patron.startswith("MOD|"):
        n = patron.split("|", 1)[1]
        return f"modulo|{n}", f"rm_subio_mod|{n}"
    return f"rm360|{patron}", f"rm360_subio|{patron}"


def rm360_base(patron: str) -> str:
    """Estado que decide la Regla Maestra 360° (3 de 3 / 1 fallo), sin mirar los otros motores."""
    v = meta_get(_rm360_claves(patron)[0])
    return v if v == "COSECHA" else "LABORATORIO"


def rm360_estado(patron: str) -> str:
    if RENTA_ON:
        return renta_estado(patron)
    v = meta_get(_rm360_claves(patron)[0])
    return v if v == "COSECHA" else "LABORATORIO"


def _rm360_filas(patron: str) -> list:
    tipo, nombre = patron.split("|", 1)
    if tipo == "MOD":
        return _filas_modulo(nombre)
    if tipo == "VERT":
        return _filas_verticales().get(nombre, [])
    if tipo == "ESPEJO":
        return _filas_espejos().get(nombre, [])
    return []


def _rm360_medidas(filas: list) -> list:
    """V4.3.2 (validación estricta de Sandy): solo los partidos cerrados con CLV real medido al cierre.
    Un partido sin CLV se ignora por completo: no suma como victoria ni corta la racha."""
    return [f for f in _rm360_cerradas(filas) if f["clv"] is not None]


def _rm360_racha(filas: list) -> int:
    """Victorias seguidas al final, contando solo partidos con CLV medido."""
    n = 0
    for f in reversed(_rm360_medidas(filas)):
        if f["resultado"] == "GANADA":
            n += 1
        else:
            break
    return n


def _rm360_clv_racha(filas: list):
    """CLV promedio de los últimos RM360_N partidos con CLV medido. Devuelve (promedio o None, cuántos)."""
    ult = _rm360_medidas(filas)[-RM360_N:]
    clvs = [float(f["clv"]) for f in ult]
    return (statistics.mean(clvs) if clvs else None), len(clvs)


def _rm360_valida(filas: list) -> bool:
    """3 de 3 ganados, los 3 con CLV real medido, y su CLV promedio ≥ RM360_CLV_MIN (0.0% exacto incluido)."""
    if _rm360_racha(filas) < RM360_N:
        return False
    prom, n_clv = _rm360_clv_racha(filas)
    return prom is not None and n_clv == RM360_N and prom >= RM360_CLV_MIN - 1e-12


def _bibno_decidir(patron: str, titulo: str, filas: list):
    """V4.4 · 📚 Bloque NO por muestra sólida (decisión de Sandy): sube a 💵 con BIBNO_MUESTRA_N+ cerradas, ROI por
    señal positivo y CLV promedio positivo; se sostiene mientras sus últimas BIBNO_VENTANA tengan ROI y CLV ≥ 0.0%."""
    clave_estado, clave_subio = _rm360_claves(patron)
    cerradas = _rm360_cerradas(filas)
    st = _stats_vertical(cerradas) if cerradas else None
    if rm360_base(patron) != "COSECHA":
        if st and st[0] >= BIBNO_MUESTRA_N and st[3] > 0 and st[4] is not None and st[4] > 0 \
                and st[6] >= BIBNO_MUESTRA_CLV_N:
            meta_set(clave_estado, "COSECHA")
            meta_set(clave_subio, len(cerradas))
            return (f"🌾 <b>{esc(titulo)}</b> sube a 💵 Cosecha por muestra sólida: {_txt_stats(st)} · se sostiene "
                    f"mientras sus últimas {BIBNO_VENTANA} mantengan ROI y CLV ≥ 0.0%")
        return None
    ult = cerradas[-BIBNO_VENTANA:]
    st_u = _stats_vertical(ult) if ult else None
    if st_u and len(ult) >= BIBNO_VENTANA and (st_u[3] < 0 or (st_u[4] is not None and st_u[4] < 0)):
        meta_set(clave_estado, "LABORATORIO")
        meta_set(clave_subio, "0")
        return (f"🔍 <b>{esc(titulo)}</b> vuelve a calibrarse en ❄️ Invernal (silencioso): sus últimas {BIBNO_VENTANA} "
                f"quedaron en {_txt_stats(st_u)}; regresa a 💵 cuando su muestra vuelva a ROI y CLV positivos.")
    return None


def _comb_valida(filas: list) -> bool:
    """V4.4 · 🎯 Combinadas: las últimas 3 cierres con CLV medido, los 3 positivos, y ROI acumulado positivo."""
    ult = _rm360_medidas(filas)[-RM360_N:]
    if len(ult) < RM360_N or not all(float(f["clv"]) > 0 for f in ult):
        return False
    st = _stats_vertical(_rm360_cerradas(filas))
    return bool(st and st[3] > 0)


def _comb_decidir(patron: str, titulo: str, filas: list):
    """V4.4 (decisión de Sandy): la prioridad es terminar con CLV positivo. Sube con 3 de 3 cierres con CLV
    positivo + ROI acumulado positivo; se sostiene mientras cada entrada con dinero cierre con CLV ≥ 0.0%
    y el ROI acumulado siga positivo."""
    clave_estado, clave_subio = _rm360_claves(patron)
    cerradas = _rm360_cerradas(filas)
    if rm360_base(patron) != "COSECHA":
        if _comb_valida(cerradas):
            meta_set(clave_estado, "COSECHA")
            meta_set(clave_subio, len(cerradas))
            ult = _rm360_medidas(cerradas)[-RM360_N:]
            clv_txt = " · ".join(f"{float(f['clv']) * 100:+.2f}%" for f in ult)
            st = _stats_vertical(cerradas)
            return (f"🌾 <b>{esc(titulo)}</b> sube a 💵 Cosecha por su carril propio: {RM360_N} de {RM360_N} cierres "
                    f"con CLV positivo ({clv_txt}) · ROI acumulado {st[3]:+.1%} por señal · entra con "
                    f"${escalera_monto('escudo'):,.2f}")
        return None
    desde = int(meta_get(clave_subio, "0") or 0)
    tras = cerradas[desde:]
    st = _stats_vertical(cerradas)
    if any(f["inv"] and f["clv"] is not None and float(f["clv"]) < 0 for f in tras) or (st and st[3] <= 0):
        meta_set(clave_estado, "LABORATORIO")
        meta_set(clave_subio, "0")
        return (f"🔍 <b>{esc(titulo)}</b> vuelve a ❄️ Invernal (silencioso): una entrada cerró con CLV negativo o el ROI "
                f"acumulado dejó de ser positivo; regresa con 3 de 3 cierres con CLV positivo y ROI positivo.")
    return None


def _rm360_decidir(patron: str, titulo: str, filas: list):
    """3 de 3 ganados con CLV promedio ≥ 0.0% → 💵 (entra en Escudo). En 💵, 1 fallo con dinero real → hiberna."""
    if patron == "MOD|BIBNO" and BIBNO_MUESTRA_ON:
        return _bibno_decidir(patron, titulo, filas)          # V4.4: muestra sólida
    if patron in ("MOD|COMB_CRUZADA", "MOD|COMB_INTERNA") and COMB_CLV_ON:
        return _comb_decidir(patron, titulo, filas)           # V4.4: carril propio de las combinadas
    clave_estado, clave_subio = _rm360_claves(patron)
    cerradas = _rm360_cerradas(filas)
    if rm360_base(patron) != "COSECHA":
        if _rm360_valida(cerradas):
            meta_set(clave_estado, "COSECHA")
            meta_set(clave_subio, len(cerradas))
            ult = cerradas[-RM360_N:]
            prom, n_clv = _rm360_clv_racha(cerradas)
            ult = _rm360_medidas(cerradas)[-RM360_N:]
            clv_txt = " · ".join(f"{float(f['clv']) * 100:+.2f}%" for f in ult)
            return (f"🌾 <b>{esc(titulo)}</b> sube a 💵 Cosecha con la Regla Maestra 360°: {RM360_N} de {RM360_N} "
                    f"ganados · CLV promedio {prom * 100:+.2f}% ({clv_txt}) · entra en Escudo "
                    f"${escalera_monto('escudo'):,.2f}")
        return None
    desde = int(meta_get(clave_subio, "0") or 0)
    if any(f["inv"] and f["resultado"] == "PERDIDA" for f in cerradas[desde:]):
        meta_set(clave_estado, "LABORATORIO")
        meta_set(clave_subio, "0")
        return (f"🔍 <b>{esc(titulo)}</b> hiberna en ❄️ Invernal (silencioso) tras 1 fallo en Cosecha; vuelve sola a 💵 "
                f"cuando valide otra vez {RM_TXT}.")
    return None


def rm360_ganadas_en_vivo(patron: str) -> int:
    """Aciertos con dinero real desde que el patrón subió a 💵 (decide Escudo o Nivel 1)."""
    if rm360_base(patron) != "COSECHA":
        return 0
    desde = int(meta_get(_rm360_claves(patron)[1], "0") or 0)
    return sum(1 for f in _rm360_cerradas(_rm360_filas(patron))[desde:] if f["inv"] and f["resultado"] == "GANADA")


def rm360_nivel_entrada(patron: str) -> str:
    """V4.3: Escudo ($25) en la primera entrada del patrón; Nivel 1 ($50) desde su primer acierto en vivo."""
    if not RM360_ON:
        return "n1"
    return "n1" if rm360_ganadas_en_vivo(patron) >= 1 else "escudo"


def rm360_progreso_txt(patron: str) -> str:
    filas = _rm360_filas(patron)
    if patron == "MOD|BIBNO" and BIBNO_MUESTRA_ON:      # V4.4
        st = _stats_vertical(_rm360_cerradas(filas))
        return (f"muestra {st[0] if st else 0}/{BIBNO_MUESTRA_N} · " + (_txt_stats(st) if st else "sin cerradas")
                + " · sube con ROI y CLV positivos")
    if patron in ("MOD|COMB_CRUZADA", "MOD|COMB_INTERNA") and COMB_CLV_ON:   # V4.4
        ult = _rm360_medidas(filas)[-RM360_N:]
        pos = 0
        for f in reversed(ult):
            if float(f["clv"]) > 0:
                pos += 1
            else:
                break
        st = _stats_vertical(_rm360_cerradas(filas))
        return (f"{pos}/{RM360_N} cierres seguidos con CLV positivo · ROI acumulado "
                f"{(st[3] if st else 0):+.1%} por señal (pide CLV 3 de 3 + ROI positivo)")
    racha = _rm360_racha(filas)
    txt = f"racha {min(racha, RM360_N)}/{RM360_N} ganados con CLV medido"
    if racha >= RM360_N:
        prom, _ = _rm360_clv_racha(filas)
        txt += f" · CLV promedio {prom * 100:+.2f}% (pide ≥ {RM360_CLV_MIN * 100:.1f}%)"
    return txt


def titulo_patron(patron: str) -> str:
    if patron.startswith("SUB|"):
        return descubridor._titulo_sub(patron) if RENTA_ON else patron
    if patron.startswith("LIB|"):
        return descubridor.titulo_libre(patron) if RENTA_ON else patron
    if patron.startswith("FIL|"):
        return descubridor.titulo_filtros(patron) if RENTA_ON else patron
    tipo, nombre = patron.split("|", 1)
    if tipo == "MOD":
        return MODULOS.get(nombre, nombre)
    return f"🪞 ESPEJO {nombre}" if tipo == "ESPEJO" else nombre


def patrones_360() -> dict:
    """Todos los patrones del ecosistema con sus cerradas: verticales, espejos y módulos."""
    pat = {f"VERT|{g}": fs for g, fs in _filas_verticales().items()}
    if ESPEJO_ON:
        pat.update({f"ESPEJO|{g}": fs for g, fs in _filas_espejos().items()})
    for nombre in MODULOS:
        pat[f"MOD|{nombre}"] = _filas_modulo(nombre)
    return pat


def espejo_en_cosecha(sport: str, fam: str) -> bool:
    return RM360_ON and ESPEJO_ON and rm360_estado(f"ESPEJO|{grupo_de(sport, fam)}") == "COSECHA"


def regla_maestra() -> list:
    """V3.9.9 (idea de Sandy): 5 de 7 con ROI y CLV positivos → 💵; 2 fallos seguidos → descanso en el disco.
    Gobierna todas las verticales menos los Pilares Base y lo que Sandy movió a mano, y también los módulos."""
    if not REGLA_MAESTRA_ON:
        return []
    if RM360_ON:
        # V4.3: Regla Maestra 360° para todo el ecosistema (lo manual y los Pilares se respetan)
        cambios = renta_recalcular() if RENTA_ON else []       # V4.5.5: los tres motores se deciden juntos ahí
        for patron, fs in ([] if RENTA_ON else sorted(patrones_360().items())):
            if patron.startswith("VERT|") and origen_madurez(patron.split("|", 1)[1]) in ("manual", "pilar"):
                continue
            try:
                txt = _rm360_decidir(patron, titulo_patron(patron), fs)
            except Exception as e:
                print(f"[360] {patron}: {type(e).__name__}: {e}")
                txt = None
            if txt:
                cambios.append(txt)
        if RENTA_ON:
            BIBNO_CACHE["ts"] = -1e9
            return cambios                       # V4.5.5: vida y carriles ya quedaron al día en renta_recalcular()
        pats_ = patrones_360()
        try:
            vida_reconciliar(pats_)  # V4.3.8: graduaciones e hibernaciones quedan anotadas en la vida
        except Exception as e:
            print(f"[VIDA] reconciliar: {type(e).__name__}: {e}")
        try:
            carriles_reconciliar(pats_)   # V4.4: permanencia, rendimiento activo y ⚡ Doble Alineación en el disco
        except Exception as e:
            print(f"[CARRILES] reconciliar: {type(e).__name__}: {e}")
        BIBNO_CACHE["ts"] = -1e9
        return cambios
    cambios = []
    try:
        filas = v36_rows("SELECT deporte, market_fam, cuota_entrada, resultado, commence_utc, "
                         "COALESCE(clv_pct, clv_novig_pct) AS clv FROM signals "
                         "WHERE resultado IN ('GANADA','PERDIDA','PUSH') ORDER BY commence_utc")
    except Exception as e:
        print(f"[REGLA MAESTRA] {type(e).__name__}: {e}")
        filas = []
    grupos = {}
    for r in filas:
        if r["market_fam"] in ("spreads", "totals", "h2h"):
            grupos.setdefault(grupo_de(r["deporte"], r["market_fam"]), []).append(
                _fila_rm(r["resultado"], r["cuota_entrada"], r["clv"]))
    if MOTOR_V4:
        cambios.extend(v4_revisar_verticales())       # V4.0: las verticales las gobierna el Régimen Bayesiano
        grupos = {}
    for g, fs in sorted(grupos.items()):
        if origen_madurez(g) in ("manual", "pilar"):
            continue
        txt = _rm_decidir(g, fs, madurez_clave(g), f"madurez_auto|{g}", f"rm_subio|{g}")
        if txt:
            cambios.append(txt)
    for nombre, titulo in MODULOS.items():
        if nombre == "BIBNO" and not bibno_elegible(force=True)[0]:
            # V4.2: hasta tener 30 cerradas con ROI positivo, el bloque solo se mide (nunca 💵)
            if modulo_estado("BIBNO") == "COSECHA":
                meta_set("modulo|BIBNO", "LABORATORIO")
                meta_set("rm_subio_mod|BIBNO", "0")
                cambios.append(f"🔍 <b>{esc(titulo)}</b> vuelve a medirse en silencio: {bibno_texto()}.")
            continue
        txt = _rm_decidir(titulo, _filas_modulo(nombre), modulo_estado(nombre), f"modulo|{nombre}", f"rm_subio_mod|{nombre}")
        if txt:
            cambios.append(txt)
    return cambios


# ---------------- V4.3.8 · 🌱 Capa de Vida y Régimen de Patrones (decisión de Sandy) ----------------

def _vida_partes(patron: str):
    """(liga, mercado, ángulo) de un patrón de la Regla Maestra 360°."""
    tipo, nombre = patron.split("|", 1)
    if tipo == "FIL":
        liga, _, mercado = nombre.partition("|")
        return liga, f"{mercado} · filtros puros", "DIRECTO"
    if tipo == "LIB":
        liga, mercado, lado, cond = nombre.split("|", 3)
        return liga, f"{mercado} {lado} · {cond}".replace("  ", " "), "DIRECTO"
    if tipo == "SUB":                                   # V4.5.5
        liga, mercado, lado, rango = nombre.split("|")
        return liga, f"{mercado} {lado} · ventaja {rango}", "DIRECTO"
    if tipo in ("VERT", "ESPEJO"):
        liga, _, mercado = nombre.partition("|")
        return liga, mercado, ("OPUESTO" if tipo == "ESPEJO" else "DIRECTO")
    if nombre == "CAPAE":
        return "TODAS", "CAPA E", "CAPA_E"
    if nombre == "CAPAE_OPUESTO":
        return "TODAS", "CAPA E", "CAPA_E_OPUESTO"
    if nombre == "CAPAE_OP_OVER":                       # V4.4
        return "TODAS", "CAPA E OVER", "CAPA_E_OPUESTO"
    if nombre == "CAPAE_OP_UNDER":
        return "TODAS", "CAPA E UNDER", "CAPA_E_OPUESTO"
    return ("NCAAB" if nombre == "ALT" else "TODAS"), nombre, "DIRECTO"


def vida_linea(patron) -> str:
    if not (VIDA_ON and vida and patron):
        return ""
    try:
        return vida.linea_tarjeta(patron, _regla_vida(patron)) if RENTA_ON else vida.linea_tarjeta(patron)
    except Exception as e:
        print(f"[VIDA] línea: {type(e).__name__}: {e}")
        return ""


def vida_entrada(id_senal, patron, tabla, cuota_txt, ventaja, monto, liga=""):
    v45_registrar_cosecha(id_senal, tabla, patron, monto)       # V4.5: para el CIERRE DE PARTIDO al instante
    if not (VIDA_ON and vida and patron) or not monto or float(monto) <= 0:
        return
    try:
        vida.registrar_entrada(id_senal, patron, tabla, cuota_txt, ventaja, monto, liga,
                               **({"motor": motor_txt(patron)} if RENTA_ON else {}))
    except Exception as e:
        print(f"[VIDA] entrada: {type(e).__name__}: {e}")


def vida_reconciliar(pats: dict):
    """Lo que la Regla Maestra 360° decidió (sube a 💵 o hiberna) queda anotado en la vida del patrón."""
    if not (VIDA_ON and vida):
        return
    vivos = set(vida.vivos())
    for patron, fs in pats.items():
        en_cosecha = rm360_estado(patron) == "COSECHA"
        if en_cosecha and patron not in vivos:
            clvs = [float(f["clv"]) for f in _rm360_medidas(_rm360_cerradas(fs))[-RM360_N:]]
            liga, mercado, angulo = _vida_partes(patron)
            vida.registrar_graduacion(patron, liga, mercado, angulo, clvs)
        elif not en_cosecha and patron in vivos:
            vida.registrar_hibernacion(patron)


def _regla_vida(codigo):
    r = descubridor.fila(codigo) if codigo else None
    if not r or not r["n"]:
        return None
    return {"cosecha": r["estado"] == "COSECHA", "neto_usd": r["neto_usd"], "acierto": r["ganadas"] / r["n"],
            "pedido": r["requerido"], "clv": r["clv"], "ganadas": r["ganadas"], "n": r["n"],
            "motor": descubridor.txt_motor(r) if r["estado"] == "COSECHA" else ""}


def vida_cerrar_pendientes() -> int:
    """Cierra en la vida cada entrada 💵 ya liquidada (señales, espejos, Flujo, Competidor B y combinadas)."""
    if not (VIDA_ON and vida):
        return 0
    n = 0
    llaves = {"signals": "sig_id", "sombra": "sig", "flujo": "sig", "combinadas": "id"}
    for id_senal, info in vida.pendientes().items():
        tabla = info.get("tabla", "signals")
        try:
            filas = v36_rows(f"SELECT * FROM {tabla} WHERE {llaves[tabla]} = ?", (id_senal,))
        except Exception:
            continue
        if not filas:
            continue
        r = filas[0]
        res = r["resultado"]
        if RENTA_ON and tabla == "signals" and r["etiqueta"] and r["etiqueta"] != ETQ_COSECHA:
            vida.anular_entrada(id_senal)            # V4.5.5: la Llave 2 la frenó, no llevó dinero
            continue
        if res is None:
            continue
        palabra = {"GANADA": "GANADA", "PERDIDA": "DIFERENTE"}.get(res, res)
        clv = clv_de(r)
        keys = r.keys()
        cuota_cierre = ""
        if "cuota_cierre" in keys and r["cuota_cierre"]:
            try:
                cuota_cierre = dec_a_am(float(r["cuota_cierre"]))
            except Exception:
                cuota_cierre = ""
        marcador = r["marcador"] if "marcador" in keys else ""
        clv_op, capa_e = None, ""
        if tabla == "signals":
            try:
                rh = r["rh_id"] if "rh_id" in keys else None
                if rh:
                    op = v36_rows("SELECT clv_pct FROM sombra WHERE origen = ? AND clv_pct IS NOT NULL", (rh,))
                    if op:
                        clv_op = float(op[0]["clv_pct"])
                ce = v36_rows("SELECT prob, p_mercado FROM capa_e WHERE sig = ?", (id_senal,))
                if ce and ce[0]["prob"] is not None and ce[0]["p_mercado"] is not None:
                    capa_e = "RESPALDA" if float(ce[0]["prob"]) >= float(ce[0]["p_mercado"]) else "NO RESPALDA"
            except Exception:
                pass
        elif tabla == "sombra":
            try:
                rh = r["origen"] if "origen" in keys else None
                if rh:
                    op = v36_rows("SELECT clv_pct, clv_novig_pct FROM signals WHERE rh_id = ?", (rh,))
                    if op:
                        clv_op = clv_de(op[0])
            except Exception:
                pass
        ganancia = float(r["neto_usd"] or 0.0) if "neto_usd" in keys else 0.0
        try:
            vida.cerrar_entrada(id_senal, palabra, ganancia, clv, cuota_cierre, marcador or "", clv_op, capa_e,
                                **({"regla": _regla_vida(info.get("codigo"))} if RENTA_ON else {}))
            n += 1
        except Exception as e:
            print(f"[VIDA] cerrar {id_senal}: {type(e).__name__}: {e}")
    return n


def lineas_vida() -> list:
    if not (VIDA_ON and vida):
        return ["La Capa de Vida no está activa (falta vida_patrones.py o VIDA_ON=false)."]
    try:
        return vida.lineas_balance(titulo_patron)
    except Exception as e:
        return [f"Sin lectura de la vida ahora mismo ({type(e).__name__})."]


def texto_vida_arranque() -> str:
    """V4.3.8: confirma en el arranque que vida_patrones.py quedó conectado (o por qué no)."""
    if not vida:
        STATE["vida"] = "NO DISPONIBLE"
        return "NO DISPONIBLE (falta vida_patrones.py junto a main.py) · el radar sigue como la V4.3.7"
    if not VIDA_ON:
        STATE["vida"] = "APAGADA"
        return "APAGADA (VIDA_ON=false)"
    try:
        n_v, n_p = len(vida.vivos()), len(vida.pendientes())
    except Exception as e:
        STATE["vida"] = "ERROR"
        return f"conectada, sin lectura del disco ({type(e).__name__})"
    STATE["vida"] = f"ACTIVA · {n_v} vivos · {n_p} abiertas"
    return (f"ACTIVA · {n_v} patrones vivos en 💵 · {n_p} entradas abiertas · última racha en Telegram · "
            f"disco {vida.RUTAS['dir']} · /vida")


def enviar_vida_export() -> int:
    if not (VIDA_ON and vida):
        return 0
    n = 0
    for ruta in vida.archivos_export():
        try:
            with open(ruta, "rb") as f:
                if send_document(os.path.basename(ruta), f.read(),
                                 "🌱 Vida de los patrones · para la pestaña del mismo nombre en Google Sheets"):
                    n += 1
        except Exception as e:
            print(f"[VIDA] export: {type(e).__name__}: {e}")
    return n


def guardar_aprendizaje_extra(cambios: list):
    """Lo que la Regla Maestra movió durante el día también aparece en el balance de las 4 AM."""
    try:
        d = json.loads(meta_get("aprendizaje_dia") or "{}")
    except Exception:
        d = {}
    hoy = datetime.now(ET_TZ).strftime("%d/%m")
    if d.get("fecha") != hoy:
        d = {"fecha": hoy, "cambios": []}
    d["cambios"] = (d.get("cambios") or []) + list(cambios)
    meta_set("aprendizaje_dia", json.dumps(d, ensure_ascii=False))


def _progreso_linea(nombre, fs, estado, origen) -> str:
    icono = "🏛️" if origen == "pilar" else ("💵" if estado == "COSECHA" else "🔍")
    ult = fs[-RM_VENTANA:]
    st7 = _stats_vertical(ult) if ult else None
    st = _stats_vertical(fs) if fs else None
    partes = [f"{icono} <b>{esc(nombre)}</b>"]
    if st7:
        g7 = st7[1]
        partes.append(f"últimas {len(ult)}: {g7}-{st7[2]} · {st7[3]:+.1%}"
                      + (f" · CLV {st7[4] * 100:+.2f}%" if st7[4] is not None else " · CLV sin dato"))
        if origen == "pilar":
            partes.append("Pilar Base (no baja)")
        elif estado != "COSECHA":
            falta = []
            if len(ult) < RM_VENTANA:
                falta.append(f"{RM_VENTANA - len(ult)} cerradas más")
            if g7 < RM_GANADAS:
                falta.append(f"{RM_GANADAS - g7} ganadas más en la ventana")
            if st7[3] <= 0:
                falta.append("ROI positivo")
            if st7[4] is None or st7[4] <= 0:
                falta.append("CLV positivo")
            partes.append("camino a 💵: " + ("✅ lista" if not falta else "le falta " + ", ".join(falta)))
        else:
            partes.append(f"en 💵 · baja con {RM_FALLOS} fallo{'s seguidos' if RM_FALLOS != 1 else ''}")
    return " · ".join(partes)


def lineas_progreso(maximo: int = 12) -> list:
    """Progreso de cada vertical y módulo hacia su 3 de 3 (Regla Maestra 360°).
    V4.3: con la Regla 360° muestra cada patrón (directo, ESPEJO y módulos) con su racha y su escalón."""
    if RM360_ON:
        L = []
        items = []
        for patron, fs in patrones_360().items():
            cerr = _rm360_cerradas(fs)
            if not cerr and not patron.startswith("MOD|"):
                continue
            estado = rm360_estado(patron)
            if patron.startswith("VERT|"):
                estado = madurez_clave(patron.split("|", 1)[1])
            ult = _rm360_medidas(cerr)[-RM360_N:]          # V4.3.2: solo partidos con CLV medido
            marcas = " ".join(("G" if f["resultado"] == "GANADA" else "D") + f"({float(f['clv']) * 100:+.1f}%)"
                              for f in ult)
            if estado == "COSECHA":
                esc_txt = "Nivel 1" if rm360_nivel_entrada(patron) == "n1" else "Escudo"
                if doble_alineacion(patron)[0]:
                    esc_txt += " · ⚡ Doble Alineación"   # V4.4
                if RENTA_ON:
                    esc_txt += f" · abre {motor_txt(patron)}"
                txt = f"💵 <b>{esc(titulo_patron(patron))}</b> · en Cosecha · escalón {esc_txt} · últimas: {marcas or '—'}"
            else:
                txt = (f"🔍 <b>{esc(titulo_patron(patron))}</b> · {rm360_progreso_txt(patron)} · últimas: "
                       f"{marcas or 'sin cerradas'}")
            items.append((0 if estado == "COSECHA" else 1, -_rm360_racha(fs), -len(cerr), txt))
        for it in sorted(items)[:maximo + len(MODULOS)]:
            L.append(it[3])
        if RENTA_ON:
            L += [esc(x) for x in descubridor.lineas_renta(maximo, con_obs=False) if " Carril " not in x]
        return L
    try:
        filas = v36_rows("SELECT deporte, market_fam, cuota_entrada, resultado, commence_utc, "
                         "COALESCE(clv_pct, clv_novig_pct) AS clv FROM signals "
                         "WHERE resultado IN ('GANADA','PERDIDA','PUSH') ORDER BY commence_utc")
    except Exception:
        filas = []
    grupos = {}
    for r in filas:
        if r["market_fam"] in ("spreads", "totals", "h2h"):
            grupos.setdefault(grupo_de(r["deporte"], r["market_fam"]), []).append(
                _fila_rm(r["resultado"], r["cuota_entrada"], r["clv"]))
    orden = sorted(grupos.items(), key=lambda x: (x[0].upper() not in PILARES, -len(x[1])))
    L = ([f"🧮 Régimen Bayesiano (γ {V4_GAMMA:g}, percentil {V4_PERCENTIL:.0%})"] + v4_lineas()[:maximo]) if MOTOR_V4 else \
        [_progreso_linea(g, fs, madurez_clave(g), origen_madurez(g)) for g, fs in orden[:maximo]]
    for nombre, titulo in MODULOS.items():
        fs = _filas_modulo(nombre)
        if nombre == "BIBNO" and not bibno_elegible()[0]:
            L.append(f"🔍 <b>{titulo}</b> · activación {bibno_texto()} (con {BIBNO_MIN_N} y ROI positivo pasa a la "
                     f"Regla Maestra 360°: {RM_TXT})")
            continue
        if fs:
            L.append(_progreso_linea(titulo, fs, modulo_estado(nombre), "modulo"))
        else:
            L.append(f"{'💵' if modulo_estado(nombre) == 'COSECHA' else '🔍'} <b>{titulo}</b> · incubando en silencio "
                     f"(sin cerradas todavía)")
    return L


# ---------------- 🌊 Canalizador de Flujo Puro ----------------

def filtro_cosecha_flujo(sport, ev, mkey, fam, o, O, p_est, roi, source, alt_delta, edad, q_push, velocidad):
    """V4.2 (blindaje del Flujo Puro, decisión de Sandy): ya graduado, cada entrada pasa por lo mismo que una 💵.
    Devuelve None si puede invertir, o el motivo por el que se queda midiéndose en silencio."""
    # 1) una sola entrada por partido (💵 normales, Flujo ya invertido en este partido, también tras un reinicio)
    rec = EVENT_ALERTS.get(ev["id"]) or {}
    if rec.get("tier_pct_sum", 0.0) > 0 or any(l.get("cosecha") for l in rec.get("lados", [])):
        return "una sola entrada por partido: este partido ya tiene su 💵"
    try:
        ya = v36_rows("SELECT COUNT(*) AS c FROM flujo WHERE event_id = ? AND COALESCE(stake_usd, 0) > 0", (ev["id"],))
        if ya and int(ya[0]["c"] or 0) > 0:
            return "una sola entrada por partido: el Flujo ya invirtió en este partido"
    except Exception:
        pass
    # 2) los filtros validados de la Cosecha (piso de 2.5%, reglas del perfil, alternativas, calibración, categoría)
    _, tier = classify_tier(roi)
    _, roi_cal, _, _, _ = kelly_calibrado(sport, fam, p_est, O, q_push, 1.0)
    etq, motivo = decidir_etiqueta(mkey, fam, O, roi, source, alt_delta, make_categoria(sport, fam, tier), sport,
                                   roi_cal, o.get("point"), edad=edad, gate_vertical=False)   # V4.3: lo gradúa su patrón
    if etq != ETQ_COSECHA:
        return f"filtros de la Cosecha: {motivo}"
    if MOTOR_V4 and not RM360_ON:
        p_cal_f = min(0.97, max(0.03, p_est))
        _, _, motivo_v4 = v4_fraccion(sport, fam, p_est, p_cal_f, O, q_push)
        if motivo_v4:
            return f"filtros de la Cosecha: {motivo_v4}"      # la vertical hiberna en el Régimen Bayesiano
    # 3) la biblioteca (con la Capa A y la Capa N, igual que una señal normal)
    capa_a = contexto_capa_a(sport, ev, fam, o["name"], o.get("point"), velocidad)
    linea_str = "" if o.get("point") is None else (f" {o['point']:g}" if fam == "totals" else f" {o['point']:+g}")
    aud = auditar_con_biblioteca({
        "deporte": sport, "mercado": f"{mkey.upper()} -> {o['name']}{linea_str}", "cuota_hrb": dec_a_am(O),
        "cuota_dec": round(O, 2), "p_imp_hrb": round(100.0 / O, 1), "p_ref": round(p_est * 100, 1), "fuente": source,
        "n_casas": 0, "roi_pct": round(roi * 100, 1), "nivel": tier, "delta_pts": round(alt_delta or 0.0, 2),
        "kelly_pct": 0.0, "piso_exigido_pct": round((COSECHA_ROI_MIN + piso_offset(sport, fam)) * 100, 1),
        "roi_calibrado_pct": round(roi_cal * 100, 1), "p_calibrada": round(p_est * 100, 1),
        "capa_a": texto_capa_a(capa_a) or "sin datos", "noticias": noticias_previas(sport, ev) or "sin reportes",
        "edad_cuota_seg": edad, "edad_max_seg": MAX_AGE_SEC, "roi_sospechoso_pct": round(SUSPECT_ROI * 100, 1),
    })
    if not aud.get("aprobada", False) and not bibno_en_cosecha():
        return f"{BIBNO_PREFIJO}: " + str(aud.get("motivo_no") or aud.get("resumen") or "sin respaldo")[:200]
    return None


def registrar_flujo(sport, ev, mkey, fam, o, O, p_est, roi, dp, source, stake_f, now_utc,
                    alt_delta=0.0, edad=None, q_push=0.0, velocidad="mercado a favor"):
    """Guarda en silencio el movimiento afilado que Hard Rock todavía no siguió. Si el módulo ya está en 💵,
    manda la alerta con el monto del Motor de Capital (sin duplicar una 💵 que ya salió para esa selección)."""
    sig = f"flujo|{ev['id']}|{mkey}|{o['name']}|{o.get('point')}"
    try:
        n = v36_exec("""INSERT OR IGNORE INTO flujo (sig, created_utc, event_id, deporte, juego, commence_utc, mercado, fam,
                        seleccion, linea, cuota, p_ref, roi, dp, fuente, estado) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                     (sig, now_utc.isoformat(timespec="seconds"), ev["id"], sport, f"{ev['away_team']} @ {ev['home_team']}",
                      ev["commence_time"], mkey, fam, o["name"], o.get("point"), round(O, 4), round(p_est, 4),
                      round(roi, 4), round(dp, 4), source, modulo_estado(nombre_flujo(fam))))
    except Exception as e:
        print(f"[FLUJO] {type(e).__name__}: {e}")
        return
    if not n:
        return
    agendar_cita("f", sig, sport, ev["id"], ev["commence_time"], mkey, fam, o["name"], o.get("point"), O)
    nombre_f = nombre_flujo(fam)            # V4.4: carril propio (totales, spreads o moneyline)
    patron_f = f"MOD|{nombre_f}"
    if modulo_estado(nombre_f) != "COSECHA":
        return
    # V4.2/V4.3: graduado con la Regla Maestra 360° → pasa por los mismos filtros de la Cosecha
    motivo_filtro = filtro_cosecha_flujo(sport, ev, mkey, fam, o, O, p_est, roi, source, alt_delta, edad, q_push, velocidad)
    rec = EVENT_ALERTS.get(ev["id"]) or {}
    usado = rec.get("tier_pct_sum", 0.0)
    nivel_f = "n1"
    if not motivo_filtro:
        if RM360_ON:   # V4.3: Escudo en su primera entrada, Nivel 1 desde su primer acierto
            usd, pct, nivel_f, motivo_monto = motor_escalera_v44(usado, patron_f, roi, cuota=O)
            plano = nivel_f == "escudo"
        else:
            usd, pct, plano, motivo_monto = motor_capital("micro", usado, stake_f, O, cosecha=True)
        if motivo_monto or usd <= 0:
            motivo_filtro = motivo_monto or "sin monto para invertir"
    if motivo_filtro:
        try:
            v36_exec("UPDATE flujo SET estado = 'FILTRADO', motivo = ? WHERE sig = ?", (motivo_filtro[:300], sig))
        except Exception as e:
            print(f"[FLUJO] motivo: {type(e).__name__}: {e}")
        print(f"[FLUJO] en silencio · {ev['away_team']} @ {ev['home_team']} {o['name']} {o.get('point')} → {motivo_filtro}")
        return
    linea_txt = "" if o.get("point") is None else (f" {o['point']:g}" if fam == "totals" else f" {o['point']:+g}")
    etq_mercado = {"spreads": "SPREAD", "totals": "TOTALS", "h2h": "MONEYLINE"}.get(fam, mkey.upper())
    com = parse_iso(ev["commence_time"])
    msg = "\n".join([
        f"<b>🌊 FLUJO PURO · {'🛡️ ESCUDO' if plano else ESCALERA_NOMBRE.get(nivel_f, 'COSECHA').upper()} · "
        f"carril {esc(MODULOS.get(nombre_f, nombre_f).split('· ')[-1])}</b>",
        "💵 <b>COSECHA · INVERSIÓN VALIDADA</b> (módulo graduado con la Regla Maestra)",
        f"🕒 <b>{hora_inicio_miami(com) if com else ''}</b>",
        f"{icono_deporte(sport)} <b>{esc(liga_corta(sport))} · {esc(ev['away_team'])} @ {esc(ev['home_team'])}</b>",
        f"🎯 <b>{etq_mercado} · {esc(o['name'])}{esc(linea_txt)} @ {dec_a_am(O)}</b> en Hard Rock",
        f"💵 <b>Invertir: {txt_monto(usd, pct)}</b>",
        "",
        f"• El precio afilado se movió {dp * 100:+.1f} pts a favor ({esc(source)}) y Hard Rock todavía no lo siguió.",
        f"• ROI estimado {roi:+.1%} · pasó los filtros de la Cosecha, la biblioteca y una entrada por partido",
        f"• {texto_escudo()}" + (f" · 🛡️ bajo el pico: tope {ESCUDO_PISO_PCT:.1%}" if bajo_el_pico() else ""),
    ] + ([f"• {esc(linea_doble(patron_f))}"] if linea_doble(patron_f) else [])
      + ([f"• <b>{esc(vida_linea(patron_f))}</b>"] if vida_linea(patron_f) else []))
    enviar_disparo_hrb(linea_disparo_hrb(sport, fam, ev["away_team"], ev["home_team"], o["name"],
                                         o.get("point"), O, com))
    mid = send_telegram_id(msg)
    if mid:
        v36_exec("UPDATE flujo SET stake_usd = ?, tg_msg_id = ?, estado = 'COSECHA' WHERE sig = ?", (usd, mid, sig))
        vida_entrada(sig, patron_f, "flujo", dec_a_am(O), roi, usd, liga_corta(sport))
        rec = EVENT_ALERTS.setdefault(ev["id"], {"picks": [], "stake_sum": 0.0, "commence": com})
        rec["tier_pct_sum"] = rec.get("tier_pct_sum", 0.0) + pct
        # V4.2: queda registrado como la entrada 💵 del partido (GIRO y CORRELACIÓN lo ven)
        rec.setdefault("lados", []).append({"fam": fam, "sel": o["name"], "cosecha": True, "rh_id": "FLUJO",
                                            "texto": _sel_txt(o["name"], o.get("point"), fam), "sig": sig})


# ---------------- 🐺 Competidor B · Underdogs +110 a +200 (V4.3.3, idea de Sandy) ----------------

def filtro_cosecha_underdog(sport, ev, mkey, fam, o, O, p_est, roi, source, edad, q_push, velocidad):
    """Ya graduado, cada entrada del Competidor B respeta una entrada por partido y la biblioteca quirúrgica
    (solo datos duros). Devuelve None si puede invertir, o el motivo por el que se queda midiéndose en silencio."""
    if SHARPS_DIV_TXT in str(source):
        return f"{SHARPS_DIV_TXT}: Pinnacle y Circa discrepan (V4.5)"
    rec = EVENT_ALERTS.get(ev["id"]) or {}
    if rec.get("tier_pct_sum", 0.0) > 0 or any(l.get("cosecha") for l in rec.get("lados", [])):
        return "una sola entrada por partido: este partido ya tiene su 💵"
    try:
        ya = v36_rows("SELECT COUNT(*) AS c FROM flujo WHERE event_id = ? AND COALESCE(stake_usd, 0) > 0", (ev["id"],))
        if ya and int(ya[0]["c"] or 0) > 0:
            return "una sola entrada por partido: este partido ya tiene una entrada del Flujo o del Competidor B"
    except Exception:
        pass
    _, tier = classify_tier(roi)
    capa_a = contexto_capa_a(sport, ev, fam, o["name"], o.get("point"), velocidad)
    linea_str = "" if o.get("point") is None else (f" {o['point']:g}" if fam == "totals" else f" {o['point']:+g}")
    aud = auditar_con_biblioteca({
        "deporte": sport, "mercado": f"{mkey.upper()} -> {o['name']}{linea_str}", "cuota_hrb": dec_a_am(O),
        "cuota_dec": round(O, 2), "p_imp_hrb": round(100.0 / O, 1), "p_ref": round(p_est * 100, 1), "fuente": source,
        "n_casas": 0, "roi_pct": round(roi * 100, 1), "nivel": tier, "delta_pts": 0.0, "kelly_pct": 0.0,
        "piso_exigido_pct": round(DOG_ROI_MIN * 100, 1), "roi_calibrado_pct": round(roi * 100, 1),
        "p_calibrada": round(p_est * 100, 1), "capa_a": texto_capa_a(capa_a) or "sin datos",
        "noticias": noticias_previas(sport, ev) or "sin reportes",
        "edad_cuota_seg": edad, "edad_max_seg": MAX_AGE_SEC, "roi_sospechoso_pct": round(SUSPECT_ROI * 100, 1),
    })
    if not aud.get("aprobada", False):
        return "📚 la biblioteca dice NO (dato duro): " + str(aud.get("motivo_no") or aud.get("resumen") or "sin respaldo")[:200]
    return None


def registrar_underdog(sport, ev, mkey, fam, o, O, p_est, roi, source, now_utc, edad=None, q_push=0.0,
                       velocidad="sin datos"):
    """Guarda en silencio (/var/data/v2, tabla flujo con modulo = 'DOG') cada underdog moderado con ventaja de precio;
    su CLV se mide en las mismas citas de cierre. Graduado con la Regla Maestra 360° estricta, entra en 💵 con el
    Escudo y todos los topes de protección."""
    sig = f"dog|{ev['id']}|{mkey}|{o['name']}|{o.get('point')}"
    try:
        n = v36_exec("""INSERT OR IGNORE INTO flujo (sig, created_utc, event_id, deporte, juego, commence_utc, mercado, fam,
                        seleccion, linea, cuota, p_ref, roi, dp, fuente, estado, modulo)
                        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                     (sig, now_utc.isoformat(timespec="seconds"), ev["id"], sport, f"{ev['away_team']} @ {ev['home_team']}",
                      ev["commence_time"], mkey, fam, o["name"], o.get("point"), round(O, 4), round(p_est, 4),
                      round(roi, 4), round(LAST_DP.get((ev["id"], mkey, o["name"]), 0.0), 4), source,
                      modulo_estado("DOG"), "DOG"))
    except Exception as e:
        print(f"[COMPETIDOR B] {type(e).__name__}: {e}")
        return
    if not n:
        return
    agendar_cita("f", sig, sport, ev["id"], ev["commence_time"], mkey, fam, o["name"], o.get("point"), O)
    if modulo_estado("DOG") != "COSECHA":
        return
    motivo_filtro = filtro_cosecha_underdog(sport, ev, mkey, fam, o, O, p_est, roi, source, edad, q_push, velocidad)
    rec = EVENT_ALERTS.get(ev["id"]) or {}
    usado = rec.get("tier_pct_sum", 0.0)
    if not motivo_filtro:
        usd, pct, nivel_d, motivo_monto = motor_escalera_v44(usado, "MOD|DOG", roi, cuota=O)
        plano = nivel_d == "escudo"
        if motivo_monto or usd <= 0:
            motivo_filtro = motivo_monto or "sin monto para invertir"
    if motivo_filtro:
        try:
            v36_exec("UPDATE flujo SET estado = 'FILTRADO', motivo = ? WHERE sig = ?", (motivo_filtro[:300], sig))
        except Exception as e:
            print(f"[COMPETIDOR B] motivo: {type(e).__name__}: {e}")
        print(f"[COMPETIDOR B] en silencio · {ev['away_team']} @ {ev['home_team']} {o['name']} {o.get('point')} → {motivo_filtro}")
        return
    linea_txt = "" if o.get("point") is None else (f" {o['point']:g}" if fam == "totals" else f" {o['point']:+g}")
    etq_mercado = {"spreads": "SPREAD", "totals": "TOTALS", "h2h": "MONEYLINE"}.get(fam, mkey.upper())
    com = parse_iso(ev["commence_time"])
    msg = "\n".join([
        f"<b>🐺 COMPETIDOR B · UNDERDOG · {'🛡️ ESCUDO' if plano else 'COSECHA'}</b>",
        "💵 <b>COSECHA · INVERSIÓN VALIDADA</b> (módulo graduado con la Regla Maestra 360°)",
        f"🕒 <b>{hora_inicio_miami(com) if com else ''}</b>",
        f"{icono_deporte(sport)} <b>{esc(liga_corta(sport))} · {esc(ev['away_team'])} @ {esc(ev['home_team'])}</b>",
        f"🎯 <b>{etq_mercado} · {esc(o['name'])}{esc(linea_txt)} @ {dec_a_am(O)}</b> en Hard Rock",
        f"💵 <b>Invertir: {txt_monto(usd, pct)}</b>",
        "",
        f"• Underdog moderado con ventaja de precio: ROI estimado {roi:+.1%} frente al precio justo ({esc(source)})",
        f"• En 💵 por {esc(motor_txt('MOD|DOG'))} · biblioteca quirúrgica sin datos duros en contra · una entrada por partido",
        f"• {texto_escudo()}" + (f" · 🛡️ bajo el pico: tope {ESCUDO_PISO_PCT:.1%}" if bajo_el_pico() else ""),
    ] + ([f"• <b>{esc(vida_linea('MOD|DOG'))}</b>"] if vida_linea("MOD|DOG") else []))
    enviar_disparo_hrb(linea_disparo_hrb(sport, fam, ev["away_team"], ev["home_team"], o["name"],
                                         o.get("point"), O, com))
    mid = send_telegram_id(msg)
    if mid:
        v36_exec("UPDATE flujo SET stake_usd = ?, tg_msg_id = ?, estado = 'COSECHA' WHERE sig = ?", (usd, mid, sig))
        vida_entrada(sig, "MOD|DOG", "flujo", dec_a_am(O), roi, usd, liga_corta(sport))
        rec = EVENT_ALERTS.setdefault(ev["id"], {"picks": [], "stake_sum": 0.0, "commence": com})
        rec["tier_pct_sum"] = rec.get("tier_pct_sum", 0.0) + pct
        rec.setdefault("lados", []).append({"fam": fam, "sel": o["name"], "cosecha": True, "rh_id": "DOG",
                                            "texto": _sel_txt(o["name"], o.get("point"), fam), "sig": sig})


# ---------------- 🎯 Combinadas (Sinergia Interna y Cruzada) ----------------

def _candidatas_combinada(now_utc: datetime) -> list:
    """Piezas válidas de la jornada: 💵 Cosecha activa + candidatas élite de los Pilares Base (fuente afilada,
    ventaja entre COMB_ROI_PIEZA_MIN y COMB_ROI_PIEZA_MAX)."""
    desde = now_utc.isoformat(timespec="seconds")
    hasta = (now_utc + timedelta(hours=HOURS_AHEAD)).isoformat(timespec="seconds")
    try:
        rows = v36_rows("""SELECT sig_id, rh_id, event_id, deporte, juego, commence_utc, market_fam, seleccion, linea,
                           cuota_entrada, p_ref_entrada, roi_entrada, etiqueta, fuente, alt_delta FROM signals
                           WHERE resultado IS NULL AND commence_utc > ? AND commence_utc <= ?""", (desde, hasta))
    except Exception:
        return []
    out = []
    for r in rows:
        roi = float(r["roi_entrada"] or 0)
        cos = r["etiqueta"] == ETQ_COSECHA
        elite = (es_nucleo(r["deporte"], r["market_fam"] or "") and COMB_ROI_PIEZA_MIN <= roi < COMB_ROI_PIEZA_MAX
                 and not str(r["fuente"] or "").startswith("Consenso") and float(r["alt_delta"] or 0) <= ALT_MAX_COSECHA)
        if (cos or elite) and r["p_ref_entrada"]:
            out.append(r)
    return sorted(out, key=lambda r: -float(r["roi_entrada"]))


def _combo(piezas) -> tuple[float, float, float]:
    cuota = math.prod(float(r["cuota_entrada"]) for r in piezas)
    p = math.prod(float(r["p_ref_entrada"]) for r in piezas)
    return cuota, p, p * cuota - 1.0


def armar_combinadas(now_utc: datetime | None = None) -> int:
    """V3.9.9 (idea de Sandy): empareja 2 o 3 piezas válidas, con el pago libre que dé la matemática.
    · Cruzada: partidos distintos (probabilidad = producto; ventaja neta después del margen acumulado).
    · Interna: mismo partido, un total con un mercado de equipo (cuota estimada: Hard Rock re-precia la combinada
      del mismo juego, por eso se confirma en la app antes de invertir)."""
    if not COMB_ON:
        return 0
    now_utc = now_utc or datetime.now(timezone.utc)
    dia = now_utc.astimezone(ET_TZ).strftime("%Y-%m-%d")
    try:
        hechas_hoy = int(v36_rows("SELECT COUNT(*) AS c FROM combinadas WHERE dia = ?", (dia,))[0]["c"] or 0)
        ya = {r["clave"] for r in v36_rows("SELECT clave FROM combinadas WHERE dia = ?", (dia,))}
    except Exception:
        return 0
    cupo = COMB_MAX_DIA - hechas_hoy
    if cupo <= 0:
        return 0
    cand = _candidatas_combinada(now_utc)[:8]
    if len(cand) < 2:
        return 0
    import itertools
    propuestas = []
    for k in (2, 3):
        for grupo in itertools.combinations(cand, k):
            eventos = [r["event_id"] for r in grupo]
            if len(set(eventos)) == k:
                tipo = "CRUZADA"
            elif k == 2 and len(set(eventos)) == 1 and \
                    {("totals" if r["market_fam"] == "totals" else "equipo") for r in grupo} == {"totals", "equipo"}:
                tipo = "INTERNA"
            else:
                continue
            cuota, p, roi = _combo(grupo)
            if roi <= 0:
                continue
            clave = "+".join(sorted(r["sig_id"] for r in grupo))
            if clave in ya:
                continue
            propuestas.append((roi, tipo, grupo, cuota, p, clave))
    propuestas.sort(key=lambda x: -x[0])
    creadas = 0
    for roi, tipo, grupo, cuota, p, clave in propuestas[:cupo]:
        with ID_LOCK:
            n = int(meta_get("comb_seq", "0") or 0) + 1
            meta_set("comb_seq", n)
        cid = f"C-{n:04d}"
        primer = min(r["commence_utc"] for r in grupo)
        detalle = [{"sig": r["sig_id"], "rh_id": r["rh_id"], "juego": r["juego"], "deporte": r["deporte"],
                    "fam": r["market_fam"], "sel": _sel_txt(r["seleccion"], r["linea"], r["market_fam"]),
                    "cuota": float(r["cuota_entrada"]), "sel_raw": r["seleccion"], "linea": r["linea"],
                    "commence": r["commence_utc"]} for r in grupo]
        modulo = "COMB_CRUZADA" if tipo == "CRUZADA" else "COMB_INTERNA"
        try:
            v36_exec("""INSERT OR IGNORE INTO combinadas (id, clave, created_utc, dia, tipo, piezas, detalle, cuota, p_ref, roi,
                        primer_inicio, estado) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                     (cid, clave, now_utc.isoformat(timespec="seconds"), dia, tipo,
                      json.dumps([r["sig_id"] for r in grupo]), json.dumps(detalle, ensure_ascii=False),
                      round(cuota, 4), round(p, 4), round(roi, 4), primer, modulo_estado(modulo)))
        except Exception as e:
            print(f"[COMBINADAS] {type(e).__name__}: {e}")
            continue
        creadas += 1
        ya.add(clave)
        print(f"[COMBINADAS] {cid} {tipo} x{cuota:.2f} ROI {roi:+.1%} · " + " + ".join(d["sel"] for d in detalle))
        if modulo_estado(modulo) == "COSECHA":
            alertar_combinada(cid, tipo, detalle, cuota, p, roi, primer)
    return creadas


def alertar_combinada(cid, tipo, detalle, cuota, p, roi, primer):
    _, _, kelly = calc_metrics_and_kelly(p, cuota, 0.0, 1.0, roi_floor=0.0)
    if RM360_ON:   # V4.3: escalón según su patrón
        usd, pct, _, motivo = motor_escalera_v44(0.0, "MOD|COMB_CRUZADA" if tipo == "CRUZADA"
                                                 else "MOD|COMB_INTERNA", roi, cuota=cuota)
    else:
        usd, pct, plano, motivo = motor_capital("micro", 0.0, kelly, cuota, cosecha=True)
    if motivo or usd <= 0:
        print(f"[COMBINADAS] {cid} sin entrada: {motivo}")
        return
    com = parse_iso(primer)
    L = [f"<b>🎯 COMBINADA · SINERGIA {tipo} · {len(detalle)} piezas · {cid}</b>",
         "💵 <b>COSECHA · INVERSIÓN VALIDADA</b> (carril propio: 3 de 3 cierres con CLV positivo + ROI positivo)",
         f"🕒 <b>Primer partido: {hora_inicio_miami(com) if com else ''}</b>"]
    for i, d in enumerate(detalle, 1):
        L.append(f"{i}) {icono_deporte(d['deporte'])} {esc(liga_corta(d['deporte']))} · {esc(d['juego'])} · "
                 f"{d['fam'].upper()} {esc(d['sel'])} @ {dec_a_am(d['cuota'])}")
    am = dec_a_am(cuota)
    L += [f"🎯 <b>Cuota combinada x{cuota:.2f} ({am})</b> en Hard Rock"
          + (" · <b>estimada: confirma el precio de la combinada del mismo juego en la app</b>" if tipo == "INTERNA" else ""),
          f"💵 <b>Invertir: {txt_monto(usd, pct)}</b>", "",
          f"• Probabilidad combinada {p:.1%} · ROI estimado {roi:+.1%} · {texto_escudo()}"]
    patron_c = "MOD|COMB_CRUZADA" if tipo == "CRUZADA" else "MOD|COMB_INTERNA"
    if linea_doble(patron_c):
        L.append(f"• {esc(linea_doble(patron_c))}")
    if vida_linea(patron_c):
        L.append(f"• <b>{esc(vida_linea(patron_c))}</b>")
    disparos = []
    for d in detalle:
        try:
            a, h = (d["juego"].split(" @ ", 1) + [""])[:2]
            disparos.append(linea_disparo_hrb(d["deporte"], d["fam"], a, h, d.get("sel_raw") or d["sel"], d.get("linea"), d["cuota"],
                                              parse_iso(d["commence"]) if d.get("commence") else com))
        except Exception:
            pass
    enviar_disparo_hrb(disparos)
    mid = send_telegram_id("\n".join(L))
    if mid:
        v36_exec("UPDATE combinadas SET stake_usd = ?, tg_msg_id = ?, estado = 'COSECHA' WHERE id = ?", (usd, mid, cid))
        vida_entrada(cid, patron_c, "combinadas", am, roi, usd, "COMBINADA")


def liquidar_combinadas(ahora: str) -> int:
    try:
        abiertas = v36_rows("SELECT * FROM combinadas WHERE resultado IS NULL")
    except Exception:
        return 0
    n = 0
    for c in abiertas:
        sigs = json.loads(c["piezas"] or "[]")
        if not sigs:
            continue
        filas = v36_rows(f"SELECT sig_id, resultado, cuota_entrada, COALESCE(clv_pct, clv_novig_pct) AS clv FROM signals "
                         f"WHERE sig_id IN ({','.join('?' * len(sigs))})", tuple(sigs))
        res = [r["resultado"] for r in filas]
        if any(x == "PERDIDA" for x in res):
            final = "PERDIDA"
        elif len(filas) < len(sigs) or any(x is None for x in res):
            continue
        elif any(x not in ("GANADA", "PUSH") for x in res):
            final = "SIN DATO"
        elif all(x == "PUSH" for x in res):
            final = "PUSH"
        else:
            final = "GANADA"
        cuota_ef = math.prod(float(r["cuota_entrada"]) for r in filas if r["resultado"] == "GANADA") or 1.0
        k_ = (cuota_ef - 1.0) if final == "GANADA" else (-1.0 if final == "PERDIDA" else 0.0)
        clvs = [float(r["clv"]) for r in filas if r["clv"] is not None]
        st_ = float(c["stake_usd"] or 0.0)
        v36_exec("UPDATE combinadas SET resultado = ?, neto_u = ?, neto_usd = ?, clv_pct = ?, settled_utc = ? WHERE id = ?",
                 (final, round(k_, 3), round(st_ * k_, 2), statistics.mean(clvs) if clvs else None, ahora, c["id"]))
        n += 1
    return n


def lineas_combinadas() -> list:
    L = []
    try:
        for tipo in ("CRUZADA", "INTERNA"):
            filas = v36_rows("SELECT resultado, cuota, clv_pct FROM combinadas WHERE tipo = ? AND "
                             "resultado IN ('GANADA','PERDIDA','PUSH')", (tipo,))
            ab = v36_rows("SELECT COUNT(*) AS c FROM combinadas WHERE tipo = ? AND resultado IS NULL", (tipo,))[0]["c"]
            st = _stats_vertical([_fila_rm(r["resultado"], r["cuota"], r["clv_pct"]) for r in filas])
            mod = "COMB_CRUZADA" if tipo == "CRUZADA" else "COMB_INTERNA"
            estado = "💵 en Cosecha" if modulo_estado(mod) == "COSECHA" else "🔍 incubando en silencio"
            L.append(f"Sinergia {tipo.title()} ({estado}): " + (_txt_stats(st) if st else "sin cerradas")
                     + f" · abiertas {ab}")
    except Exception:
        pass
    return L


# ---------------- V4.4 ÉLITE · 🛤️ carriles: permanencia, ⚡ Doble Alineación y voz proactiva ----------------

def carriles_reconciliar(pats: dict):
    """Cada carril en 💵 queda en el disco con su tramo en Telegram (alta, baja, horas) y su rendimiento activo;
    cada racha de 3 de 3 en ⚡ Doble Alineación queda en doble_alineacion.csv."""
    if not (CARRILES_ON and carriles):
        return
    vivos = set(carriles.activos())
    for patron, fs in pats.items():
        titulo = titulo_patron(patron)
        en_cosecha = rm360_estado(patron) == "COSECHA"
        if patron.startswith("VERT|"):
            en_cosecha = madurez_clave(patron.split("|", 1)[1]) == "COSECHA"
        ok, m_clv, m_roi, ult = doble_alineacion(patron)
        if en_cosecha and patron not in vivos:
            carriles.alta(patron, titulo, "Regla Maestra 360° / regla de su carril", ok)
        elif not en_cosecha and patron in vivos:
            carriles.baja(patron, "volvió a ❄️ Invernal (silencioso)")
        if en_cosecha:
            desde = int(meta_get(_rm360_claves(patron)[1], "0") or 0) if not patron.startswith("VERT|") else 0
            vivas = [f for f in _rm360_cerradas(fs)[desde:] if f["inv"]]
            st = _stats_vertical(vivas) if vivas else None
            rois = [float(f["roi"]) for f in vivas if f.get("roi") is not None]
            carriles.actualizar(patron, len(vivas), st[1] if st else 0, st[2] if st else 0,
                                st[3] if st else None, st[4] if st else None,
                                statistics.mean(rois) if rois else None)
        if ok and ult:
            firma = f"{len(_rm360_cerradas(fs))}|" + "|".join(f"{float(f['clv']):.4f}" for f in ult)
            carriles.marcar_doble(patron, titulo, [f.get("roi") for f in ult], [float(f["clv"]) for f in ult],
                                  "COSECHA" if en_cosecha else "LABORATORIO", firma)


def lineas_voz_carriles(maximo: int = 8):
    """V4.4 · voz proactiva: qué carriles aceleran en CLV y cuáles entran en zona de ajuste.
    M5 = CLV de cierre promedio de los últimos 5 con CLV medido; se compara con los 5 anteriores."""
    acel, ajuste = [], []
    for patron, fs in patrones_360().items():
        med = _rm360_medidas(fs)
        if len(med) < 5:
            continue
        clvs = [float(f["clv"]) for f in med]
        m5 = statistics.mean(clvs[-5:])
        prev = statistics.mean(clvs[-10:-5]) if len(clvs) >= 10 else None
        en_contra = sum(1 for c in clvs[-5:] if c < 0)
        estado = "💵" if rm360_estado(patron) == "COSECHA" or (
            patron.startswith("VERT|") and madurez_clave(patron.split("|", 1)[1]) == "COSECHA") else "🔍"
        da = " · ⚡ Doble Alineación" if doble_alineacion(patron)[0] else ""
        titulo = esc(titulo_patron(patron))
        if m5 > 0 and ((prev is not None and m5 > prev) or (prev is None and m5 >= ACELERA_CLV_MIN)):
            desde = f" (antes {prev * 100:+.2f}%)" if prev is not None else ""
            acel.append((m5, f"{estado} <b>{titulo}</b> · M5 {m5 * 100:+.2f}%{desde}{da}"))
        elif m5 < 0 or en_contra >= 3:
            ajuste.append((m5, f"{estado} <b>{titulo}</b> · M5 {m5 * 100:+.2f}% · {en_contra} de 5 cierres en contra"))
    acel.sort(key=lambda x: -x[0])
    ajuste.sort(key=lambda x: x[0])
    return [x[1] for x in acel[:maximo]], [x[1] for x in ajuste[:maximo]]


def lineas_permanencia() -> list:
    if not (CARRILES_ON and carriles):
        return []
    try:
        return carriles.lineas_permanencia(titulo_patron)
    except Exception as e:
        return [f"Sin lectura de los carriles ahora mismo ({type(e).__name__})."]


def enviar_carriles_export() -> int:
    if not (CARRILES_ON and carriles):
        return 0
    n = 0
    for ruta in carriles.archivos_export():
        try:
            with open(ruta, "rb") as f:
                if send_document(os.path.basename(ruta), f.read(),
                                 "🛤️ Carriles del ecosistema · permanencia en Telegram y ⚡ Doble Alineación"):
                    n += 1
        except Exception as e:
            print(f"[CARRILES] export: {type(e).__name__}: {e}")
    return n


def v44_migrate() -> list:
    """Una sola vez, al primer arranque de la V4.4 (decisiones de Sandy, 17 dic):
    · el Flujo Puro se divide en carriles; el FLUJO general pasa a moneyline y arranca en Invernal
      (Totales y Spreads suben por mérito propio con la Regla Maestra 360°);
    · el Over de la Capa E opuesta arranca en 💵 Cosecha con su historia (6-2, CLV de +4.21% a +9.17%) y la
      Regla Maestra 360° lo protege desde ahí; el Under se calibra en Invernal."""
    if meta_get("v44_migrado") == "1":
        return []
    avisos = []
    try:
        if FLUJO_SPLIT_ON:
            if modulo_estado("FLUJO") == "COSECHA":
                meta_set("modulo|FLUJO", "LABORATORIO")
                meta_set("rm_subio_mod|FLUJO", "0")
            avisos.append("🛤️ <b>Flujo Puro en carriles propios</b>: Totales y Spreads suben por mérito propio con la "
                          f"Regla Maestra 360° ({RM_TXT}); la entrada ya enviada se respeta y se liquida igual.")
        if CAPAE_SPLIT_ON:
            n_over = len(_rm360_cerradas(_filas_modulo("CAPAE_OP_OVER")))
            meta_set("modulo|CAPAE_OP_OVER", "COSECHA")
            meta_set("rm_subio_mod|CAPAE_OP_OVER", n_over)
            avisos.append(f"🌾 <b>{esc(MODULOS['CAPAE_OP_OVER'])}</b> arranca en 💵 Cosecha (decisión de Sandy: 6-2 y CLV "
                          f"de +4.21% a +9.17%) · {n_over} cerradas en el disco · la Regla Maestra 360° lo protege.")
            avisos.append(f"🔍 <b>{esc(MODULOS['CAPAE_OP_UNDER'])}</b> se calibra en Invernal hasta su propio "
                          f"{RM360_N} de {RM360_N}.")
        meta_set("v44_migrado", "1")
    except Exception as e:
        print(f"[V4.4] migración: {type(e).__name__}: {e}")
    for a in avisos:
        print(f"[V4.4] {a}")
    return avisos


# =====================================================================
# V4.5 ÉLITE (19 dic 2026) — 🌾 Cosecha validada en disco · ❄️ Invernal · 🔭 Descubridor abierto (ideas de Sandy)
# Todo aditivo: si descubridor.py no está, el radar sigue con todo lo demás de la V4.5.
# =====================================================================
try:
    import descubridor
except Exception as _e_desc:
    descubridor = None
    print(f"[DESCUBRIDOR] módulo no disponible: {type(_e_desc).__name__}: {_e_desc}")

def _por_deporte(texto: str) -> dict:
    out = {}
    for x in texto.split(","):
        k, _, n = x.partition(":")
        if k.strip() and n.strip().isdigit():
            out[k.strip().upper()] = int(n)
    return out


RENTA_ON = bool(RENTA_PEDIDA and RM360_ON and REGLA_MAESTRA_ON and V45_ON and descubridor
                and getattr(descubridor, "VERSION", "") == VERSION_RADAR)
if RENTA_ON:
    descubridor.configurar_renta(min_n=RENTA_MIN_N, min_bibno=max(BIBNO_MUESTRA_N, RENTA_MIN_N), k=RENTA_K,
                                 tope=RENTA_TOPE, clv_n=RENTA_CLV_N, unidad=UNIDAD_MIN_USD, invertible=sub_invertible,
                                 min_deporte=_por_deporte(RENTA_MIN_DEPORTE), temprana_n=TEMPRANA_N,
                                 temprana_on=TEMPRANA_ON, dias=TEMPRANA_DIAS,
                                 dias_deporte=_por_deporte(TEMPRANA_DIAS_DEPORTE), libre_on=LIBRE_ON,
                                 libre_azar=LIBRE_AZAR, inter_n=INTER_N, zona=zona_invertible)

V45_STATE = {"ultimo_rapido": -1e9}
V45_TABLAS = ("signals", "sombra", "flujo", "combinadas")


def v45_migrate():
    v36_exec("CREATE TABLE IF NOT EXISTS v45_cosecha (id TEXT, tabla TEXT, patron TEXT, monto REAL, created_utc TEXT, "
             "PRIMARY KEY (id, tabla))")
    if "motor" not in {r["name"] for r in v36_rows("PRAGMA table_info(v45_cosecha)")}:
        v36_exec("ALTER TABLE v45_cosecha ADD COLUMN motor TEXT")          # V4.5.5
    v36_exec("CREATE TABLE IF NOT EXISTS v45_cierres (id TEXT, tabla TEXT, ts TEXT, PRIMARY KEY (id, tabla))")
    if meta_get("v45_cierres_inicio") is None:
        # Solo se reportan los cierres desde el despliegue de la V4.5 (nada de historia vieja de golpe)
        meta_set("v45_cierres_inicio", datetime.now(timezone.utc).isoformat(timespec="seconds"))
    if descubridor:
        descubridor.configurar(v36_rows, v36_exec, lambda base: rm360_estado(f"VERT|{base}"), grupo_de, FUENTES,
                               ETQ_COSECHA, dias=DESC_DIAS, ctx_max=DESC_CTX_MAX, n_confirma=RM360_N,
                               clv_min=RM360_CLV_MIN)
        descubridor.migrar()
        if RENTA_ON:
            descubridor.migrar_renta()
            if "motores_teo" not in _columnas("signals"):
                v36_exec("ALTER TABLE signals ADD COLUMN motores_teo TEXT")          # V4.5.5


def v45_registrar_cosecha(id_senal, tabla, patron, monto):
    """Cada 💵 con dinero real queda anotada con su patrón para el CIERRE DE PARTIDO."""
    if not V45_ON or not id_senal or not monto or float(monto) <= 0:
        return
    try:
        v36_exec("INSERT OR IGNORE INTO v45_cosecha (id, tabla, patron, monto, created_utc, motor) VALUES (?,?,?,?,?,?)",
                 (str(id_senal), tabla, patron or "", float(monto), datetime.now(timezone.utc).isoformat(timespec="seconds"),
                  motor_txt(patron) if RENTA_ON else ""))
    except Exception as e:
        print(f"[CIERRE V4.5] registro: {type(e).__name__}: {e}")


# ---------------- Buzón de La Voz del Radar (lo que de día no va a Telegram) ----------------

def v45_a_voz(texto: str):
    try:
        buz = json.loads(meta_get("v45_voz_buzon") or "[]")
    except Exception:
        buz = []
    hora = datetime.now(ET_TZ).strftime("%d/%m %I:%M %p")
    buz = (buz + [f"{hora} · {texto}"])[-60:]
    meta_set("v45_voz_buzon", json.dumps(buz, ensure_ascii=False))


def v45_voz_pendiente(vaciar: bool = True) -> list:
    try:
        buz = json.loads(meta_get("v45_voz_buzon") or "[]")
    except Exception:
        buz = []
    if vaciar and buz:
        meta_set("v45_voz_buzon", "[]")
    return buz


# ---------------- CIERRE DE PARTIDO al instante ----------------

def v45_cierre_rapido():
    """Mientras haya 💵 con dinero cuyo partido ya debió terminar, busca el marcador final cada CIERRE_RAPIDO_MIN."""
    if not (V45_ON and CIERRE_INSTANTE_ON):
        return
    if time.monotonic() - V45_STATE["ultimo_rapido"] < CIERRE_RAPIDO_MIN * 60:
        return
    limite = (datetime.now(timezone.utc) - timedelta(hours=SETTLE_AFTER_H)).strftime("%Y-%m-%dT%H:%M:%S")
    hay = False
    consultas = (("SELECT COUNT(*) AS c FROM signals WHERE etiqueta = ? AND COALESCE(stake_usd, 0) > 0 "
                  "AND resultado IS NULL AND commence_utc <= ?", (ETQ_COSECHA, limite)),
                 ("SELECT COUNT(*) AS c FROM sombra WHERE COALESCE(stake_usd, 0) > 0 AND resultado IS NULL "
                  "AND commence_utc <= ?", (limite,)),
                 ("SELECT COUNT(*) AS c FROM flujo WHERE COALESCE(stake_usd, 0) > 0 AND resultado IS NULL "
                  "AND commence_utc <= ?", (limite,)))
    for sql, prm in consultas:
        try:
            if int(v36_rows(sql, prm)[0]["c"] or 0) > 0:
                hay = True
                break
        except Exception:
            continue
    if hay:
        V45_STATE["ultimo_rapido"] = time.monotonic()
        liquidar_resultados(force=True)


def _v45_cerradas_sin_reporte() -> list:
    inicio = meta_get("v45_cierres_inicio") or ""
    try:
        hechos = {(r["id"], r["tabla"]) for r in v36_rows("SELECT id, tabla FROM v45_cierres")}
    except Exception:
        hechos = set()
    sqls = {
        "signals": ("SELECT sig_id AS id, event_id, juego, deporte, market_fam AS fam, mercado, seleccion, linea, "
                    "cuota_entrada AS cuota, stake_usd, neto_usd, resultado, marcador, "
                    "COALESCE(clv_pct, clv_novig_pct) AS clv, tg_msg_id, rh_id, settled_utc FROM signals "
                    "WHERE etiqueta = ? AND COALESCE(stake_usd, 0) > 0 AND resultado IN ('GANADA','PERDIDA','PUSH') "
                    "AND COALESCE(settled_utc, '') > ?", (ETQ_COSECHA, inicio)),
        "sombra": ("SELECT sig AS id, event_id, juego, deporte, fam, mercado, seleccion, linea, cuota, stake_usd, neto_usd, "
                   "resultado, marcador, clv_pct AS clv, tg_msg_id, NULL AS rh_id, settled_utc FROM sombra "
                   "WHERE COALESCE(stake_usd, 0) > 0 AND resultado IN ('GANADA','PERDIDA','PUSH') "
                   "AND COALESCE(settled_utc, '') > ?", (inicio,)),
        "flujo": ("SELECT sig AS id, event_id, juego, deporte, fam, mercado, seleccion, linea, cuota, stake_usd, neto_usd, "
                  "resultado, marcador, clv_pct AS clv, tg_msg_id, NULL AS rh_id, settled_utc FROM flujo "
                  "WHERE COALESCE(stake_usd, 0) > 0 AND resultado IN ('GANADA','PERDIDA','PUSH') "
                  "AND COALESCE(settled_utc, '') > ?", (inicio,)),
        "combinadas": ("SELECT id, id AS event_id, detalle AS juego, NULL AS deporte, 'combinada' AS fam, "
                       "'combinada' AS mercado, tipo AS seleccion, NULL AS linea, cuota, stake_usd, neto_usd, resultado, "
                       "NULL AS marcador, clv_pct AS clv, tg_msg_id, NULL AS rh_id, settled_utc FROM combinadas "
                       "WHERE COALESCE(stake_usd, 0) > 0 AND resultado IN ('GANADA','PERDIDA','PUSH') "
                       "AND COALESCE(settled_utc, '') > ?", (inicio,)),
    }
    out = []
    for tabla, (sql, prm) in sqls.items():
        try:
            for r in v36_rows(sql, prm):
                if (str(r["id"]), tabla) not in hechos:
                    out.append((tabla, dict(r)))
        except Exception as e:
            print(f"[CIERRE V4.5] lectura {tabla}: {type(e).__name__}: {e}")
    return out


def _v45_patron(tabla: str, r: dict) -> str:
    try:
        f = v36_rows("SELECT patron FROM v45_cosecha WHERE id = ? AND tabla = ?", (str(r["id"]), tabla))
        if f and f[0]["patron"]:
            return f[0]["patron"]
    except Exception:
        pass
    if tabla == "combinadas":
        return "MOD|COMB_CRUZADA"
    if tabla == "flujo":
        return "MOD|FLUJO"
    g = grupo_de(r.get("deporte") or "", r.get("fam") or "")
    return f"ESPEJO|{g}" if tabla == "sombra" else f"VERT|{g}"


def _v45_estado_patron(patron: str):
    """(sigue_en_cosecha, título, detalle del carril)."""
    if patron.startswith("DESC|"):
        clave = patron.split("|", 1)[1]
        ok = bool(descubridor and not RENTA_ON and descubridor.en_cosecha(clave))
        titulo = clave
        try:
            f = v36_rows("SELECT titulo, conf_txt FROM desc_patrones WHERE clave = ?", (clave,))
            if f:
                titulo = f[0]["titulo"] or clave
        except Exception:
            pass
        return ok, f"🔭 {titulo}", "patrón descubierto por el disco"
    try:
        if RENTA_ON:
            r = descubridor.fila(patron)
            return (bool(r and r["estado"] == "COSECHA"), r["titulo"] if r else titulo_patron(patron),
                    (f"abre {motor_txt(patron)} · " if r and r["estado"] == "COSECHA" else "")
                    + descubridor.txt_renta(r) if r else "todavía sin cerradas")
        ok = rm360_estado(patron) == "COSECHA"
        titulo = titulo_patron(patron)
        filas = _rm360_filas(patron)
        prom, n = _rm360_clv_racha(_rm360_cerradas(filas))
        det = (f"CLV de cierre del carril {prom * 100:+.2f}% en sus últimas {n} medidas" if prom is not None
               else "CLV de cierre del carril en medición")
        return ok, titulo, det
    except Exception as e:
        print(f"[CIERRE V4.5] estado {patron}: {type(e).__name__}: {e}")
        return True, patron, ""


def v45_reportar_cierres() -> int:
    """Un mensaje por partido, en respuesta a la alerta original: resultado, CLV de cierre, Cosecha o Invernal y la
    Oportunidad Detectada (360°)."""
    if not (V45_ON and CIERRE_INSTANTE_ON):
        return 0
    filas = _v45_cerradas_sin_reporte()
    if not filas:
        return 0
    por_partido = {}
    for tabla, r in filas:
        por_partido.setdefault(r.get("event_id") or r["id"], []).append((tabla, r))
    ultimo_ts = meta_get("v45_ultimo_cierre_ts") or meta_get("v45_cierres_inicio") or ""
    oportunidades = descubridor.eventos_desde(ultimo_ts, 4) if descubridor else []
    enviados = 0
    for _, grupo in por_partido.items():
        juego = grupo[0][1].get("juego") or "Combinada"
        L = [f"🏁 <b>CIERRE DE PARTIDO — {esc(juego)}</b>"]
        if grupo[0][1].get("marcador"):
            L.append(f"🧾 Marcador final: <b>{esc(grupo[0][1]['marcador'])}</b>")
        estados, responder = [], None
        for tabla, r in grupo:
            responder = responder or r.get("tg_msg_id")
            fam = r.get("fam") or ""
            if r.get("linea") is not None and fam in ("spreads", "totals"):
                lin = f" {float(r['linea']):g}" if fam == "totals" else f" {float(r['linea']):+g}"
            else:
                lin = ""
            mercado = {"spreads": "SPREAD", "totals": "TOTALS", "h2h": "MONEYLINE"}.get(fam, str(r.get("mercado") or "").upper())
            try:
                cuota_txt = dec_a_am(float(r["cuota"]))
            except Exception:
                cuota_txt = str(r.get("cuota") or "")
            stake = float(r.get("stake_usd") or 0)
            neto = float(r.get("neto_usd") or 0)
            res = r["resultado"]
            if res == "GANADA":
                res_txt = f"✅ <b>GANADA</b> ({neto:+,.2f} USD)"
            elif res == "PERDIDA":
                res_txt = f"🔁 <b>DIFERENTE</b> ({neto:+,.2f} USD)"
            else:
                res_txt = "↔️ <b>EMPATE</b> (se devuelve la inversión)"
            clv = r.get("clv")
            clv_txt = (f"CLV de cierre {float(clv) * 100:+.2f}% " + ("(compraste mejor que el cierre)" if float(clv) > 0
                                                                       else "(el cierre fue mejor)")
                       if clv is not None else "CLV de cierre: sin medir")
            idv = f"ID {id_visible(r['rh_id'])} · " if r.get("rh_id") else ""
            L.append(f"• {idv}{mercado} · {esc(str(r.get('seleccion') or ''))}{esc(lin)} @ {cuota_txt} · ${stake:,.0f} → {res_txt}")
            L.append(f"   {clv_txt}")
            patron = _v45_patron(tabla, r)
            ok, titulo, det = _v45_estado_patron(patron)
            estados.append((ok, titulo, det))
            if RENTA_ON and tabla == "signals" and patron.startswith("VERT|"):
                try:
                    v = v36_rows("SELECT COALESCE(roi_original, roi_entrada) AS roi FROM signals WHERE sig_id = ?", (r["id"],))
                    estados.append(_v45_estado_patron(descubridor.clave_sub(
                        grupo_de(r["deporte"], fam), fam, r["seleccion"], r["linea"], float(r["cuota"]), v[0]["roi"])))
                except Exception as e:
                    print(f"[CIERRE] sub-patrón: {type(e).__name__}: {e}")
            if RENTA_ON and patron.startswith(("SUB|", "LIB|", "FIL|")):
                estados.append(_v45_estado_patron("VERT|" + "|".join(patron.split("|")[1:3])))
        for ok, titulo, det in dict(((t, (o, t, d)) for o, t, d in estados)).values():
            if ok:
                L.append(f"💵 <b>Cosecha Activa:</b> {esc(titulo)} sigue en Cosecha · {esc(det)}")
            else:
                L.append(f"❄️ <b>Pase a Invernal:</b> {esc(titulo)} bajó a Invernal hasta que vuelva a reactivar la "
                         f"cosecha · {esc(det)}")
        if oportunidades:
            L.append("🔭 <b>Oportunidad Detectada (360°):</b>")
            L += [f"   {esc(x)}" for x in oportunidades]
        else:
            L.append("🔭 <b>Oportunidad Detectada (360°):</b> el Descubridor sigue leyendo el disco; nada nuevo "
                     "validado desde el último cierre.")
        ok_env = bool(send_telegram_id("\n".join(L), reply_to=responder)) or bool(send_telegram_id("\n".join(L)))
        if ok_env:
            enviados += 1
            ahora = datetime.now(timezone.utc).isoformat(timespec="seconds")
            for tabla, r in grupo:
                try:
                    v36_exec("INSERT OR IGNORE INTO v45_cierres (id, tabla, ts) VALUES (?,?,?)", (str(r["id"]), tabla, ahora))
                except Exception as e:
                    print(f"[CIERRE V4.5] marca: {type(e).__name__}: {e}")
            oportunidades = []                     # cada oportunidad se cuenta una sola vez
    if enviados:
        meta_set("v45_ultimo_cierre_ts", datetime.now(timezone.utc).isoformat(timespec="seconds"))
    return enviados


# ---------------- 🔭 Descubridor 24/7 ----------------

def v45_bucle_descubridor():
    STOP.wait(120)
    while not STOP.is_set():
        try:
            if RENTA_ON:
                descubridor.llenar_contexto_historial()
            for c in (renta_recalcular() if RENTA_ON else descubridor.analizar()):
                v45_a_voz(c)
        except Exception as e:
            print(f"[DESCUBRIDOR] {type(e).__name__}: {e}")
        STOP.wait(max(5, DESC_CADA_MIN) * 60)


# ---------------- Créditos contra el plan ----------------

def v45_creditos() -> dict:
    _, gasto, presupuesto = ritmo_creditos()
    left = STATE.get("credits_left")
    proy = gasto * 30 if gasto is not None else None
    return {"hoy": CREDIT_DAY.get("spent", 0), "ultimas_24h": round(gasto) if gasto is not None else None,
            "proyeccion_30_dias": round(proy) if proy is not None else None, "plan": PLAN_CREDITOS,
            "pct_del_plan": round(proy / PLAN_CREDITOS * 100, 1) if (proy is not None and PLAN_CREDITOS) else None,
            "quedan": left}


def v45_txt_creditos() -> str:
    c = v45_creditos()
    partes = [f"créditos hoy {c['hoy']:,}"]
    if c["ultimas_24h"] is not None:
        partes.append(f"últimas 24 h {c['ultimas_24h']:,}")
        partes.append(f"proyección 30 días {c['proyeccion_30_dias']:,} de {c['plan']:,} ({c['pct_del_plan']:.1f}% del plan)")
    else:
        partes.append("proyección: midiendo las primeras 24 h")
    if c["quedan"] is not None:
        partes.append(f"quedan {c['quedan']:,}")
    return " · ".join(partes)


# ---------------- La Voz del Radar V4.5 ----------------

def v45_propuestas() -> list:
    P = []
    c = v45_creditos()
    if c["pct_del_plan"] is not None:
        if c["pct_del_plan"] > 95:
            P.append(f"Créditos: la proyección llega al {c['pct_del_plan']:.0f}% del plan. Propuesta: subir LIGERA_FACTOR "
                     f"a {LIGERA_FACTOR + 1:g} para estirar la madrugada sin tocar la ventana de 4 h.")
        elif c["pct_del_plan"] < 40:
            P.append(f"Créditos: se usa el {c['pct_del_plan']:.0f}% del plan. Hay espacio para abrir el barrido de "
                     f"player props (prueba primero con /props).")
    sd = STATE.get("sharps_divididos", 0)
    if sd:
        P.append(f"⚖️ {sd} lecturas con Pinnacle y Circa divididos desde el arranque: quedaron en Invernal y se miden "
                 f"en el disco.")
    if descubridor:
        try:
            conf = [] if RENTA_ON else v36_rows("SELECT titulo FROM desc_patrones WHERE fase = 'CONFIRMADO'")
            for f in conf[:5]:
                P.append(f"💵 {f['titulo']}: confirmado en partidos nuevos; sus señales llegan como Cosecha.")
        except Exception:
            pass
    br, pico, dd = curva_bankroll()
    if RENTA_ON:
        P += propuestas_motores()
        P.append(f"Monto por entrada: de ${escalera_monto('escudo'):,.0f} a ${math.floor(br * RENTA_TOPE):,.0f} sobre "
                 f"${br:,.2f}, según la muestra y el CLV de cada sub-patrón.")
        return P
    P.append(f"Unidad del día: ${escalera_monto('escudo'):,.0f} → ${escalera_monto('n1'):,.0f} → "
             f"${escalera_monto('n2'):,.0f} → ${escalera_monto('n3'):,.0f} sobre ${br:,.2f} (sube sola con el bankroll).")
    return P


def v45_voz(momento: str, vaciar: bool = True) -> str:
    L = [f"🌾 <b>LA VOZ DEL RADAR · V4.5 · {esc(momento)}</b>"]
    ult = parse_iso(STATE.get("last_scan_utc") or "")
    hora = ult.astimezone(ET_TZ).strftime("%I:%M %p") if ult else "arrancando"
    L.append(f"🟢 <b>Motor Real Harvest activo 24/7</b> · último escaneo {hora} ET · {esc(v45_txt_creditos())}")
    pend = v45_voz_pendiente(vaciar)
    if pend:
        L.append("📚 <b>Lo que aprendió el disco</b>")
        L += [f"• {x}" for x in pend[-25:]]
    if descubridor:
        try:
            L.append("🌾 <b>Los motores</b> (detalle en /motores)" if RENTA_ON else
                     "🔭 <b>Anticipación y patrones descubiertos</b> (sin monto hasta confirmar en partidos nuevos)")
            L += [f"• {esc(x)}" for x in ((descubridor.lineas_renta() if RENTA_ON else descubridor.lineas_voz(10))
                                          or ["todavía sin patrones"])]
            ctx = descubridor.resumen_contexto()
            if ctx:
                L.append("📅 <b>Contexto ESPN</b> (viene de derrota · back-to-back)")
                L += [f"• {esc(x)}" for x in ctx]
        except Exception as e:
            print(f"[VOZ V4.5] descubridor: {type(e).__name__}: {e}")
    if RENTA_ON:
        try:
            L.append("📡 <b>Pulso del mercado</b>")
            L += [f"• {esc(x)}" for x in lineas_pulso()]
        except Exception as e:
            print(f"[PULSO] {type(e).__name__}: {e}")
    L.append("📦 Paquete para tu Google Sheet: el CSV llega con el cierre de las 4 AM (/export a cualquier hora).")
    L.append("🛠️ <b>Propuestas del radar</b>")
    L += [f"• {esc(x)}" for x in v45_propuestas()]
    return "\n".join(L)


# ---------------- Prueba de player props (1 partido NBA) ----------------

def v45_props_prueba() -> str:
    sport = "basketball_nba"
    try:
        now = datetime.now(timezone.utc)
        evs = api_get(f"/sports/{sport}/events", {
            "commenceTimeFrom": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "commenceTimeTo": (now + timedelta(hours=36)).strftime("%Y-%m-%dT%H:%M:%SZ")}, expected_cost=0) or []
        if not evs:
            return "🧪 Props: no hay partidos de NBA en las próximas 36 h para la prueba."
        ev = evs[0]
        casas = "pinnacle,circasports,hardrockbet,hardrockbet_fl"
        data = api_get(f"/sports/{sport}/events/{ev['id']}/odds", {
            "bookmakers": casas, "markets": "player_points,player_rebounds,player_assists",
            "oddsFormat": "decimal"}, expected_cost=3) or {}
    except Exception as e:
        return f"🧪 Props: la prueba no se pudo completar ({type(e).__name__}: {e})."
    L = [f"🧪 <b>PRUEBA DE PLAYER PROPS</b> · {esc(ev.get('away_team'))} @ {esc(ev.get('home_team'))}",
         f"• Créditos de esta prueba: {STATE.get('credits_last')}"]
    vistos = {b.get("key"): b for b in data.get("bookmakers", [])}
    for k in casas.split(","):
        b = vistos.get(k)
        if not b:
            L.append(f"• {k}: sin props en este partido")
            continue
        partes = [f"{m.get('key')} ({len(m.get('outcomes') or [])} líneas)" for m in b.get("markets", [])]
        L.append(f"• {k}: " + (", ".join(partes) or "sin mercados"))
    L.append("• Lectura: los props con referencia de Pinnacle o Circa pueden medirse con el mismo estándar de CLV de "
             "cierre; los que solo trae Hard Rock quedan en Invernal.")
    return "\n".join(L)


def manejar_comando(texto: str):
    cmd = texto.strip().split()[0].split("@")[0].lower()
    if cmd == "/reporte":
        liquidar_resultados(force=True)
        enviar_largo(construir_voz())
        enviar_largo(construir_reporte("REPORTE AL INSTANTE"))
    elif cmd == "/voz":
        liquidar_resultados(force=True)
        enviar_largo(construir_voz())
        if V45_ON:
            enviar_largo(v45_voz("al instante", vaciar=False))
    elif cmd == "/aprobar":
        send_telegram("✅ " + aprobar_todo())
    elif cmd == "/rechazar":
        v36_exec("DELETE FROM ajustes WHERE estado = 'propuesto'")
        send_telegram("Propuestas descartadas. El radar sigue con los pisos actuales.")
    elif cmd == "/export":
        if not enviar_export("Real Harvest · listo para Google Sheets (CLV limpio + lado contrario)"):
            send_telegram("No pude enviar el archivo CSV en este momento.")
    elif cmd == "/importar":
        send_telegram("📦 Para cargar tu experiencia previa, envíame el archivo <b>jugadas_rh.csv</b> como documento "
                      "y escribe <b>/importar</b> en el comentario del archivo.")
    elif cmd == "/fuentes":
        enviar_largo(diagnostico_fuentes())
    elif cmd == "/madurez":
        enviar_largo(texto_madurez())
    elif cmd == "/promover":
        send_telegram(cambiar_madurez(texto, "COSECHA"))
    elif cmd in ("/laboratorio", "/invernal"):
        send_telegram(cambiar_madurez(texto, "LABORATORIO"))
    elif cmd == "/pulso":                  # V4.5.5
        liquidar_resultados(force=True)
        enviar_largo("📡 <b>PULSO DEL MERCADO</b> (dentro de tus filtros)\n" + "\n".join(f"• {esc(x)}" for x in lineas_pulso()))
    elif cmd == "/motor":                  # V4.5.4
        send_telegram(comando_motor(texto))
    elif cmd == "/motores":                # V4.5.5
        liquidar_resultados(force=True)
        enviar_largo("⚙️ <b>MOTORES DEL ECOSISTEMA</b>\n" + "\n".join(x if x.startswith("<b>") else f"• {esc(x)}" for x in lineas_motores()))
    elif cmd == "/rentabilidad" or (cmd == "/anticipacion" and RENTA_ON):       # V4.5.5
        enviar_largo("🌾 <b>RENTABILIDAD POR SUB-PATRÓN</b>\n" + ("\n".join(f"• {esc(x)}" for x in descubridor.lineas_renta(20))
                     if RENTA_ON else "La Cosecha por sub-patrón no está activa."))
    elif cmd == "/anticipacion":           # V4.5
        enviar_largo("🔭 <b>ANTICIPACIÓN · Descubridor abierto</b> (sin monto hasta confirmar en partidos nuevos)\n"
                     + "\n".join(f"• {esc(x)}" for x in ((descubridor.lineas_voz(25) if descubridor else [])
                                                         or ["el Descubridor todavía no tiene patrones"])))
    elif cmd == "/creditos":               # V4.5
        send_telegram("📡 " + v45_txt_creditos())
    elif cmd == "/props":                  # V4.5
        enviar_largo(v45_props_prueba())
    elif cmd == "/auto":
        send_telegram(cambiar_madurez(texto, "AUTO"))
    elif cmd == "/silencio":
        partes = texto.strip().split()
        if len(partes) > 1 and partes[1].lower() in ("on", "off"):
            meta_set("lab_silencioso", partes[1].lower())
        send_telegram("🔇 Invernal silencioso: <b>" + ("ON" if lab_silencioso() else "OFF") + "</b> · "
                      + ("solo llegan las 💵 Cosecha; el 🔍 se guarda y se mide en el disco." if lab_silencioso()
                         else "llegan 💵 y 🔍.") + "\nCambiar: /silencio on · /silencio off")
    elif cmd == "/balance":
        enviar_largo(balance_4am())
    elif cmd == "/regla":
        enviar_largo(f"⚖️ <b>REGLA MAESTRA 360° · progreso</b> (sube con {RM_TXT}, {RM_BAJA_TXT} · "
                     f"Ecosistema A y 🐺 Competidor B compiten con la misma regla)\n"
                     + "\n".join(f"• {x}" for x in lineas_progreso(20)))
    elif cmd == "/combinadas":
        enviar_largo("🎯 <b>COMBINADAS</b>\n" + "\n".join(f"• {x}" for x in (lineas_combinadas() or ["sin datos todavía"])))
    elif cmd == "/escudo":
        br, pico, dd = curva_bankroll()
        send_telegram(f"{texto_escudo()}\n• Bankroll ${br:,.2f} · pico ${pico:,.2f} · {dd:.1%} bajo el pico")
    elif cmd == "/vida":
        liquidar_resultados(force=True)
        enviar_largo("🌱 <b>VIDA DE LOS PATRONES</b> (entradas y días que sostiene cada patrón en Telegram)\n"
                     + "\n".join(f"• {esc(x)}" for x in lineas_vida()))
    elif cmd == "/carriles":               # V4.4
        liquidar_resultados(force=True)
        acel, ajuste = lineas_voz_carriles()
        perm = lineas_permanencia() if (CARRILES_ON and carriles) else []
        enviar_largo("🛤️ <b>CARRILES DEL ECOSISTEMA</b>\n"
                     + "🚀 <b>Acelerando</b>\n" + "\n".join(f"• {x}" for x in (acel or ["ninguno ahora mismo"]))
                     + "\n🔧 <b>En zona de ajuste</b>\n" + "\n".join(f"• {x}" for x in (ajuste or ["ninguno"]))
                     + "\n⏳ <b>Permanencia en Telegram</b>\n"
                     + "\n".join(f"• {esc(x)}" for x in (perm or ["ningún carril en Telegram ahora mismo"])))
    elif cmd == "/capae":
        enviar_largo("🧭 <b>CAPA E · ¿Quién gana y quién pierde?</b>\n" + "\n".join(f"• {x}" for x in lineas_capa_e()))
    elif cmd in ("/ayuda", "/start"):
        send_telegram("🌾 <b>Comandos</b>\n/voz — la voz del radar\n/reporte — voz + números\n/export — CSV para Google Sheets\n"
                      "/aprobar — aplicar propuestas o levantar el freno\n/rechazar — descartar propuestas\n"
                      "/importar — (con el archivo CSV adjunto) cargar tu experiencia previa\n"
                      "/fuentes — estado de las fuentes $0 de la Llave 2 (no gasta The Odds API ni OpenAI)\n"
                      "/carriles — carriles acelerando, en zona de ajuste y permanencia en Telegram\n"
                      "/anticipacion — 🔭 patrones del Descubridor · /creditos — consumo contra el plan de 5M\n"
                      "/props — qué player props traen Pinnacle, Circa y Hard Rock (prueba de 1 partido NBA)\n"
                      "/madurez — mapa 💵 Cosecha / ❄️ Invernal por liga y mercado\n"
                      "/promover LIGA MERCADO — pasa una vertical a 💵 · /laboratorio LIGA MERCADO — la pasa a 🔍\n"
                      "/auto LIGA MERCADO — la devuelve al mapa vivo automático\n"
                      "/capae — cómo va la Capa E 360° (lado directo y ángulo opuesto)\n"
                      "/vida — vida de cada patrón en 💵: CLV, M5, entradas, días y giros\n"
                      "/balance — balance integral del ecosistema (el mismo de las 4 AM)\n"
                      "/silencio on|off — Invernal silencioso (solo llega la 💵 Cosecha)\n"
                      f"/regla — progreso de cada patrón hacia {RM_TXT} (Regla Maestra 360°, incluye 🐺 Competidor B)\n"
                      "/motores — resultado con dinero real de cada motor\n"
                      "/pulso — cómo se mueve cada mercado esta semana\n"
                      "/motor filtros on|off (también libre, intermedia, combinaciones) — con dinero o en medición\n"
                      "/rentabilidad — cada sub-patrón con su neto en USD y su estado\n"
                      "/combinadas — récord de las combinadas · /escudo — estado del Escudo de Ganancias")


def tareas_fondo():
    if time.monotonic() - V36_STATE["last_bg"] < 60:
        return
    V36_STATE["last_bg"] = time.monotonic()
    try:
        meta_set("ultimo_latido", datetime.now(timezone.utc).isoformat(timespec="seconds"))
        foto_creditos()                       # V4.1: gobernador de créditos
    except Exception:
        pass
    try:
        procesar_citas()
    except Exception as e:
        print(f"[CITAS] {type(e).__name__}: {e}")
    try:
        if V39_STATE["espn_backfill"]:
            refrescar_espn()
    except Exception as e:
        print(f"[CAPA A] {type(e).__name__}: {e}")
    try:
        v45_cierre_rapido()                    # V4.5: con Cosecha pendiente, busca el marcador final cada 15 min
    except Exception as e:
        print(f"[CIERRE V4.5] {type(e).__name__}: {e}")
    try:
        liquidar_resultados()
    except Exception as e:
        print(f"[LIQUIDACIÓN] {type(e).__name__}: {e}")
    try:
        v45_reportar_cierres()                 # V4.5: CIERRE DE PARTIDO de cada 💵 apenas se liquida
    except Exception as e:
        print(f"[CIERRE V4.5] reporte: {type(e).__name__}: {e}")
    try:
        local = datetime.now(ET_TZ)
        hoy = local.strftime("%Y-%m-%d")
        if local.hour >= CIERRE_HOUR_ET and meta_get("ultimo_cierre") != hoy:
            meta_set("ultimo_cierre", hoy)
            try:
                res_resp = respaldar_disco(f"diario_{hoy}.db")
                print(f"[RESPALDO] {res_resp}")
                if res_resp.startswith("⚠️"):
                    v45_a_voz(res_resp)
            except Exception as e:
                print(f"[RESPALDO] {type(e).__name__}: {e}")
            liquidar_resultados(force=True)
            _, _, pisos = donde_empieza_la_cosecha()
            PISOS_DIA.clear()
            PISOS_DIA.update(pisos)
            generar_propuestas()
            aprendizaje_noche()          # V3.9.8: pisos dinámicos + mapa vivo + Capa E
            enviar_largo(balance_4am())  # V3.9.8 (regla 2): balance integral de la madrugada
            if V45_ON:
                enviar_largo(v45_voz("4:00 AM"))   # V4.5: aprendizaje, Anticipación, créditos y propuestas
            if EXPORT_NOCHE:
                # V3.9.3: el CSV con el CLV llega solo cada noche, después del cierre del día
                enviar_export("🌙 Cierre del día · CSV con CLV para cargar en Google Sheets")
        if local.hour >= REPORT_HOUR_ET and meta_get("ultimo_reporte") != hoy:
            meta_set("ultimo_reporte", hoy)
            liquidar_resultados(force=True)
            enviar_largo(construir_voz())
            enviar_largo(construir_reporte())
            if V45_ON:
                enviar_largo(v45_voz("9:00 AM"))
    except Exception as e:
        print(f"[VOZ/REPORTE] {type(e).__name__}: {e}")


def registrar_arranque():
    """Si el radar estuvo apagado más de 30 min, lo anota para decirlo en la voz."""
    ult = parse_iso(meta_get("ultimo_latido", "") or "")
    if ult:
        gap = (datetime.now(timezone.utc) - ult).total_seconds() / 3600
        if gap >= 0.5:
            meta_set("apagado_txt", f"Estuvo apagado ~{gap:.1f} h (último latido {ult.astimezone(ET_TZ).strftime('%d/%m %I:%M %p')} ET): en ese rato no vio señales.")



def heartbeat():
    global HEARTBEAT_MONO
    HEARTBEAT_MONO = time.monotonic()


def run_cycle(quota_alerted: dict) -> int:
    cycle_start = datetime.now(timezone.utc)
    prune_memory(cycle_start)
    mode_label, base_wait = get_schedule_profile(cycle_start)
    STATE["schedule_mode"] = mode_label
    cycle_hits = []
    activos = get_active_sports()
    has_near_game = False

    for sport in list(SPORTS):
        if STOP.is_set():
            break
        heartbeat()

        if sport not in activos:
            STATE["sports_skipped_free"] += 1
            continue

        now_mono = time.monotonic()
        if SMART_SCHEDULING and now_mono < SPORT_NEXT.get(sport, 0.0):
            cached = EVENT_CACHE.get(sport)
            if cached:
                now_tmp = datetime.now(timezone.utc)
                for ev in cached[1]:
                    dt = parse_iso(ev.get("commence_time", ""))
                    if dt and now_tmp < dt <= now_tmp + timedelta(hours=TURBO_HORIZON_H):
                        has_near_game = True
                        break
            STATE["sports_skipped_free"] += 1
            continue

        try:
            starts = get_upcoming_starts(sport, datetime.now(timezone.utc), is_turbo=(mode_label == "TURBO"))
            if not starts:
                STATE["sports_skipped_free"] += 1
                skip_wait = 600 if mode_label == "TURBO" else max(900, CHECK_INTERVAL)
                SPORT_NEXT[sport] = time.monotonic() + skip_wait - 15
                continue

            now_check = datetime.now(timezone.utc)
            hrs_to_next = (min(starts) - now_check).total_seconds() / 3600.0
            if hrs_to_next <= TURBO_HORIZON_H:
                has_near_game = True

            events = fetch_odds(sport, now_check)
            now_after = datetime.now(timezone.utc)
            for ev in events:
                heartbeat()
                try:
                    scan_event(sport, ev, now_after, cycle_hits)
                except Exception as ev_err:
                    STATE["last_error"] = f"{sport}/ev: {type(ev_err).__name__}: {ev_err}"
            events = ev = None                # V3.9.9.1: suelta la respuesta de /odds del deporte antes del siguiente

            if SMART_SCHEDULING:
                # V4.1: reloj por cercanía 24/7, estirado solo si el gobernador de créditos lo pide
                next_gap = gap_por_cercania(hrs_to_next, mode_label) * ritmo_creditos()[0]
                SPORT_NEXT[sport] = time.monotonic() + max(60, next_gap - 15)

        except urllib.error.HTTPError as e:
            STATE["last_error"] = f"{sport}: HTTP {e.code}"
            if e.code in (401, 403, 429):
                if not quota_alerted.get("sent"):
                    send_telegram(f"⛔ <b>The Odds API respondió HTTP {e.code}</b> (créditos o límite). Pausa protectora activada.")
                    quota_alerted["sent"] = True
                return CHECK_INTERVAL * 4
            print(f"[{sport}] HTTP {e.code}")
        except Exception as e:
            STATE["last_error"] = f"{sport}: {type(e).__name__}: {e}"
            print(f"[{sport}] Error en ciclo: {type(e).__name__}: {e}")
            SPORT_NEXT[sport] = time.monotonic() + 300     # V4.1: un deporte con error espera 5 min, no cada minuto

    quota_alerted["sent"] = False

    try:
        armar_combinadas()                    # V3.9.9: combinadas de la jornada (silencio hasta graduarse)
    except Exception as e:
        print(f"[COMBINADAS] {type(e).__name__}: {e}")
    visibles = [x for x in cycle_hits if not x.get("silencio")]     # V3.9.8: el resumen solo habla de lo que llegó
    if visibles:
        send_telegram(format_cycle_summary(visibles, mode_label))

    STATE["last_scan_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")

    proximos = [SPORT_NEXT[s] - time.monotonic() for s in SPORTS if s in SPORT_NEXT]
    if SMART_SCHEDULING and proximos:
        # V4.1: el ciclo despierta cuando le toca al deporte más cercano (cada deporte lleva su propio reloj)
        wait = int(max(60, min(max(base_wait, CHECK_INTERVAL), min(proximos) + 5)))
    elif mode_label == "TURBO" and not has_near_game:
        wait = CHECK_INTERVAL
    elif mode_label == "NORMAL" and has_near_game:
        wait = PEAK_INTERVAL                  # V3.9.9: hay partido cerca → ciclo de 8 min aunque no sea hora pico
    else:
        wait = base_wait

    if STATE["credits_left"] is not None and STATE["credits_left"] < MIN_CREDITS:
        wait = max(wait, CHECK_INTERVAL * 4)

    print(
        f"Ciclo OK [{mode_label}] | Próx: {wait // 60}m | Créditos: {STATE['credits_left']} (últ: {STATE['credits_last']}) | "
        f"Alertas: {STATE['alerts_sent']} (Alt: {STATE['alt_line_alerts']} | Vetadas RAG: {STATE['rag_blocked']}) | "
        f"CLV cerrados: {STATE['clv_captured']} (Prom: {STATE['clv_avg_pct']:+.2f}%) | "
        f"Casi: {STATE['near_misses']} | Viejas: {STATE['stale_rejected']} | Desfase: {STATE['skew_rejected']} | "
        f"Dispersión: {STATE['dispersion_rejected']} | Mismo mercado: {STATE['same_market_blocked']} | Saltados gratis: {STATE['sports_skipped_free']} | "
        f"Capa B: {capa_b_usadas_hoy()}/{CAPA_B_MAX_DIA} | RAM: {ram_mb()} MB | {texto_ritmo()}"
    )
    limpieza_ram()                            # V3.9.9.1: topes fijos + gc.collect() al cierre de cada ciclo
    return wait


# ---------------- V4.1: reloj por cercanía y gobernador de créditos ----------------

def gap_por_cercania(hrs_to_next: float, modo: str) -> int:
    """Segundos hasta el próximo escaneo de un deporte, según cuánto falta para su próximo partido (24/7)."""
    if hrs_to_next <= PRE_PARTIDO_H:
        return GAP_CALIENTE_PICO if modo == "TURBO" else GAP_CALIENTE
    gap = GAP_TIBIO if hrs_to_next <= GAP_TIBIO_H else GAP_LEJOS
    if V45_ON:
        local = datetime.now(ET_TZ)
        h = local.hour + local.minute / 60.0
        if LIGERA_INI_ET <= h < LIGERA_FIN_ET:
            gap = int(gap * LIGERA_FACTOR)         # V4.5: cadencia ligera de madrugada (lo cercano sigue en alta)
    return gap


RITMO_CACHE = {"ts": -1e9, "v": (1.0, None, None)}


def _dias_para_renovar() -> int:
    hoy = datetime.now(ET_TZ).date()
    try:
        fin = datetime.strptime(CREDITOS_RENUEVAN, "%Y-%m-%d").date()
    except ValueError:
        fin = (hoy.replace(day=28) + timedelta(days=4)).replace(day=1)   # día 1 del mes siguiente
    return max(1, (fin - hoy).days)


def foto_creditos():
    """Guarda en el disco una foto de los créditos cada 30 min (sobrevive reinicios; máx. ~60 fotos)."""
    left = STATE.get("credits_left")
    if left is None:
        return
    try:
        fotos = json.loads(meta_get("creditos_fotos") or "[]")
    except Exception:
        fotos = []
    ahora = time.time()
    if fotos and ahora - fotos[-1][0] < 1800:
        return
    fotos = [f for f in fotos if ahora - f[0] <= 30 * 3600] + [[ahora, int(left)]]
    meta_set("creditos_fotos", json.dumps(fotos))


ESTIRADO_ON = os.getenv("ESTIRADO_ON", "false").lower() == "true"   # V4.3.5: freno de estirado apagado


def ritmo_creditos():
    """(factor, gasto_24h, presupuesto_dia). V4.3.5: con ESTIRADO_ON=false el factor es siempre 1
    (sin estirar intervalos); el gasto y el presupuesto se siguen midiendo para el reporte."""
    if time.monotonic() - RITMO_CACHE["ts"] < 120:
        return RITMO_CACHE["v"]
    left = STATE.get("credits_left")
    factor, gasto, presupuesto = 1.0, None, None
    if left is not None:
        disponible = left - CREDITOS_RESERVA
        presupuesto = max(1.0, disponible / _dias_para_renovar())
        try:
            fotos = json.loads(meta_get("creditos_fotos") or "[]")
        except Exception:
            fotos = []
        ahora = time.time()
        previas = [f for f in fotos if ahora - f[0] >= 20 * 3600]
        if previas:
            t0, l0 = min(previas, key=lambda f: abs((ahora - f[0]) - 24 * 3600))
            horas = (ahora - t0) / 3600.0
            gasto = max(0.0, (l0 - left) * 24.0 / horas)     # si el plan renovó, l0 < left → gasto 0
            factor = min(RITMO_MAX, max(1.0, gasto / presupuesto))
        if disponible <= 0:
            factor = RITMO_MAX
    if not ESTIRADO_ON:
        factor = 1.0                                      # V4.3.5: TURBO sin freno de ahorro de créditos
    RITMO_CACHE.update(ts=time.monotonic(), v=(factor, gasto, presupuesto))
    return RITMO_CACHE["v"]


def texto_ritmo() -> str:
    f, gasto, presupuesto = ritmo_creditos()
    if presupuesto is None:
        return "Ritmo: sin dato de créditos"
    g = f"{gasto:,.0f}" if gasto is not None else "midiendo (24 h)"
    return f"Ritmo: 24h {g} de {presupuesto:,.0f}/día" + (f" · estirado x{f:.2f}" if f > 1.0 else "")


# ---------------- V3.9.9.1: memoria estable 24/7 ----------------

def _recortar_dict(d: dict, maximo: int):
    """Quita las entradas más viejas (orden de llegada) hasta dejar el dict en su tope."""
    sobran = len(d) - maximo
    if sobran > 0:
        for k in list(d.keys())[:sobran]:
            d.pop(k, None)


def ram_mb() -> int:
    """Memoria real que usa el proceso ahora (RSS), leída del sistema; sin librerías extra."""
    try:
        with open("/proc/self/status", "r", encoding="utf-8") as fh:
            for linea in fh:
                if linea.startswith("VmRSS:"):
                    return int(int(linea.split()[1]) / 1024)
    except Exception:
        pass
    try:
        import resource
        return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
    except Exception:
        return -1


def limpieza_ram():
    """Al cierre de cada ciclo: fotos de línea viejas fuera, cachés en su tope, deportes fuera de la lista fuera
    y gc.collect(). Nada de esto toca /var/data/v2: el disco sigue guardando todo."""
    try:
        limite = time.time() - LAST_P_HORAS * 3600
        for clave in [k for k, v in LAST_P.items() if v[2] < limite]:
            LAST_P.pop(clave, None)
            LAST_DP.pop(clave, None)
        if len(LAST_P) > LAST_P_MAX:
            for clave in sorted(LAST_P, key=lambda k: LAST_P[k][2])[:len(LAST_P) - LAST_P_MAX]:
                LAST_P.pop(clave, None)
                LAST_DP.pop(clave, None)
        for clave in [k for k in LAST_DP if k not in LAST_P]:
            LAST_DP.pop(clave, None)
        _recortar_dict(AUDIT_CACHE, AUDIT_CACHE_MAX)
        _recortar_dict(_MAPA_EQ, MAPA_EQ_MAX)
        for dep in list(RAG_SCORES):
            del RAG_SCORES[dep][:-RAG_SCORES_MAX]
        for dep in [k for k in EVENT_CACHE if k not in SPORTS]:
            EVENT_CACHE.pop(dep, None)
        prune_memory(datetime.now(timezone.utc))
    except Exception as e:
        print(f"[RAM] limpieza: {type(e).__name__}: {e}")
    gc.collect()


def monitored_wait(seconds: int):
    deadline = time.monotonic() + seconds
    while not STOP.is_set() and time.monotonic() < deadline:
        heartbeat()
        tareas_fondo()
        STOP.wait(min(10.0, max(0.5, deadline - time.monotonic())))


def scanner_loop():
    global API_BLOCK_UNTIL
    API_BLOCK_UNTIL = 0.0
    try:
        txt_respaldo = respaldar_disco("antes_de_V4.5.5.db")      # V4.5.5: primero la copia, después cualquier cambio
    except Exception as e:
        txt_respaldo = f"⚠️ el respaldo no se completó ({type(e).__name__}: {e})"
    print(f"[RESPALDO] {txt_respaldo}")
    init_db()
    try:
        v36_migrate()
        v37_migrate()
        v38_migrate()
        v382_migrate()
        v39_migrate()
        v393_migrate()
        v395_migrate()
        v398_migrate()
        v399_migrate()
        v42_migrate()
        v45_migrate()                         # V4.5
        v44_avisos = v44_migrate()
        if v44_avisos:
            guardar_aprendizaje_extra(v44_avisos)
        registrar_arranque()
    except Exception as e:
        print(f"[V3.6] migración: {type(e).__name__}: {e}")
    rehydrate_memory_from_db()
    try:
        # V3.9.9 (idea de Sandy): la Regla Maestra se aplica de inmediato sobre todo lo cerrado en /var/data/v2
        avisos = regla_maestra()
        if avisos:
            guardar_aprendizaje_extra(avisos)
            enviar_largo("⚖️ <b>REGLA MAESTRA · revisión retroactiva del disco</b>\n" + "\n".join(f"• {x}" for x in avisos))
        else:
            print(f"[REGLA MAESTRA] revisión retroactiva: ningún patrón cumple {RM_TXT} todavía "
                  f"(Ecosistema A y 🐺 Competidor B {modulo_estado('DOG')}).")
    except Exception as e:
        print(f"[REGLA MAESTRA] arranque: {type(e).__name__}: {e}")
    iniciar_capa_b()
    threading.Thread(target=lambda: refrescar_espn(force=True), daemon=True, name="espn").start()
    if V45_ON and DESC_ON and descubridor:
        threading.Thread(target=v45_bucle_descubridor, daemon=True, name="descubridor").start()   # V4.5
    mode_now, _ = get_schedule_profile(datetime.now(timezone.utc))
    saludo = (   # V4.3.8: el saludo de arranque se divide solo en bloques de hasta 3,800 caracteres
        f"🚀 <b>Real Harvest Radar V4.5 ÉLITE</b> activo · 🌾 La voz del radar\n"
        f"🌾 V4.5: de día solo 💵 Cosecha + CIERRE DE PARTIDO · ❄️ Invernal · 🔭 Descubridor "
        f"<b>{'ACTIVO' if (DESC_ON and descubridor) else 'NO DISPONIBLE'}</b> · Pinnacle + Circa · doble de-vig · "
        f"unidad <b>${escalera_monto('escudo'):,.0f} → ${escalera_monto('n1'):,.0f} → ${escalera_monto('n2'):,.0f} → "
        f"${escalera_monto('n3'):,.0f}</b> · capital real desde {CAPITAL_REAL_DESDE or 'el inicio del disco'}\n"
        f"🛤️ Carriles propios: Capa E opuesta Over ({modulo_estado('CAPAE_OP_OVER')}) · Under "
        f"({modulo_estado('CAPAE_OP_UNDER')}) · Flujo Totales ({modulo_estado('FLUJO_TOTALS')}) · Flujo Spreads "
        f"({modulo_estado('FLUJO_SPREADS')}) · 📚 Bloque NO por muestra ({modulo_estado('BIBNO')}) · 🎯 Combinadas por CLV "
        f"({modulo_estado('COMB_CRUZADA')}) · registro de carriles: <b>{'ACTIVO' if (CARRILES_ON and carriles) else 'NO DISPONIBLE'}</b>\n"
        f"⚡ Escalera V4.4: piso <b>${escalera_monto('escudo'):,.2f}</b> en toda 💵 · Doble Alineación <b>${escalera_monto('n1'):,.2f}</b> · "
        f"+ CLV {DA_CLV_N2:.1%} y ventaja {DA_VENT_N2:.1%} <b>${escalera_monto('n2'):,.2f}</b> · + CLV {DA_CLV_N3:.1%} y ventaja "
        f"{DA_VENT_N3:.1%} <b>${escalera_monto('n3'):,.2f}</b> (techo {TECHO_DA:.1%} solo para $75 y $100) · /carriles\n"
        f"🌱 Capa de Vida y Régimen de Patrones: <b>{texto_vida_arranque()}</b>\n"
        f"🛡️ Escudo manda: bajo el pico, Escalera en escalón Escudo y toda 💵 con tope {ESCUDO_PISO_PCT:.1%} · 🌊 Flujo con filtros de la Cosecha y una entrada por partido · 📚 bloque NO de la biblioteca: {bibno_texto()}\n"
        f"🏛️ Pilares Base en 💵: {', '.join(sorted(PILARES)) or 'ninguno (rotación estacional pura)'} · ⚖️ Regla Maestra: <b>{'ON' if REGLA_MAESTRA_ON else 'OFF'}</b> "
        f"(360°: sube con {RM_TXT} en el lado directo o en el ESPEJO · entra en Escudo y pasa a Nivel 1 tras su primer "
        f"acierto · hiberna con 1 fallo en Cosecha) · /regla\n"
        f"⚖️ Regla Maestra 360°: <b>{'ON' if RM360_ON else 'OFF'}</b> · decide el ascenso y el descenso de todas las verticales "
        f"(lado directo y 🪞 ESPEJO) y de los módulos · sube con {RM_TXT} · hiberna con 1 fallo en Cosecha\n"
        f"🪜 Escalera Firme de Cosecha Validada: <b>{'ON' if ESCALERA_ON else 'OFF'}</b> · Nivel 1 <b>${escalera_monto('n1'):,.2f}</b> · "
        f"Nivel 2 <b>${escalera_monto('n2'):,.2f}</b> (Doble Llave media o alta · ROI calibrado {ESCALERA_ROI_N2:.1%}+) · "
        f"Nivel 3 <b>${escalera_monto('n3'):,.2f}</b> (Doble Llave alta + colchón Capa A {CAPA_A_COLCHON:g}+ pts · ROI calibrado "
        f"{ESCALERA_ROI_N3:.1%}–{ESCALERA_ROI_TECHO - 0.001:.1%}) · 🛡️ Escudo <b>${escalera_monto('escudo'):,.2f}</b> tras "
        f"{ESCALERA_FALLOS} fallos seguidos (vuelve con 1 acierto)\n"
        f"💰 Exposición simultánea {EXPOSICION_MAX_PCT:.0%} (${bankroll_actual() * EXPOSICION_MAX_PCT:,.2f}) · tope firme "
        f"{MAX_EVENT_PCT:.0%} por partido · una 💵 por partido · {texto_escudo()}\n"
        f"🎯 Combinadas: <b>{'ON' if COMB_ON else 'OFF'}</b> (Cruzada {modulo_estado('COMB_CRUZADA')} · Interna "
        f"{modulo_estado('COMB_INTERNA')}) · 🌊 Flujo Puro: <b>{'ON' if FLUJO_ON else 'OFF'}</b> ({modulo_estado('FLUJO')}) · "
        f"NCAAB|H2H por calidad de precio: <b>{'ON' if H2H_LIBRE_ON else 'OFF'}</b>\n"
        f"Bankroll: <b>${bankroll_actual():,.2f}</b> (inicio ${BANKROLL_USD:,.2f}) · escalera sobre ${ESCALERA_BANKROLL:,.0f} · tope {MAX_EVENT_PCT:.0%} por partido\n"
        f"💵 Cosecha: 2.5%–4.9% · 5%+ → 🔍 con lado contrario en sombra · ML menor de +150 · sin spreads underdog ni de {SPREAD_MAX_COSECHA:g}+ · tope firme {MAX_EVENT_PCT:.0%} por partido (solo dinero real)\n"
        f"Alertas: 5 líneas para ejecutar + ID consecutivo (las actualizaciones responden a la señal original) · CSV con CLV cada noche · Kelly guía hasta {CAL_VIVO_MIN} cierres en vivo por grupo, luego mezcla por confianza (inversión mínima ${MIN_INVERSION_USD:,.2f}) · freno {FRENO_DD:.0%}\n"
        f"Cierre {CIERRE_HOUR_ET}:00 AM · Voz y reporte {REPORT_HOUR_ET}:00 AM ET · /voz /reporte /export /aprobar /importar\n"
        f"Biblioteca: {PINECONE_NAMESPACE} · lectura enfocada por deporte {RAG_MIN}-{RAG_MAX} · regla spreads +{SPREAD_GRANDE:g} sin Pinnacle → 🔍\n"
        f"🎯 Cierre: citas {CITA_MIN_1} y {CITA_MIN_2} min antes · CLV real vs Pinnacle/consenso sin margen\n"
        f"📏 Pisos dinámicos: <b>{'ON' if PISOS_AUTO_ON else 'OFF'}</b> · un paso por noche en el cierre · piso duro {PISO_DURO:.1%}\n"
        f"🧭 Capa E 360°: lado directo ({modulo_estado('CAPAE')}) y ángulo opuesto ({modulo_estado('CAPAE_OPUESTO')}) · "
        f"sube con {RM_TXT} · entra en Escudo · hiberna con 1 fallo · /capae\n"
        f"🔑 Llave 2: tope diario vigente <b>{CAPA_B_MAX_DIA}</b> consultas · 🔪 quirúrgica: solo frena con datos duros "
        f"(baja confirmada que el mercado no refleja, línea desfasada o rota, cuota vieja) · Capa A y factores generales = "
        f"contexto en la Capa D\n"
        f"🐺 Competidor B (underdogs {dec_a_am(DOG_CUOTA_MIN)} a {dec_a_am(DOG_CUOTA_MAX)} · ROI {DOG_ROI_MIN:.1%}+): "
        f"<b>{'ON' if DOG_ON else 'OFF'}</b> ({modulo_estado('DOG')}) · invernal silencioso en /var/data/v2 · sube con "
        f"{RM_TXT} · entra en Escudo · hiberna con 1 fallo\n"
        f"🔇 Invernal silencioso: <b>{'ON' if lab_silencioso() else 'OFF'}</b> · a Telegram llega la 💵 Cosecha; el 🔍 se mide en "
        f"/var/data/v2 y se gradúa solo · 🌙 balance integral a las {CIERRE_HOUR_ET}:00 AM · /balance /silencio\n"
        f"🧾 Alertas: <b>texto normal</b> en orden 1-10 (nivel · estado · hora · partido · mercado · monto · ejecución · técnico · Llave 2 · insignias)\n"
        f"🧩 fuentes.py: <b>{'ON' if FUENTES is not None else 'OFF'}</b> · la Llave 2 recibe datos directos y busca solo lo que falta · sin datos → SIN COBERTURA\n"
        f"🔑 Doble Llave: Capa A (ESPN) + Capa B ({CAPA_B_MODEL} + biblioteca rh-libros-v2 + búsqueda web, máx {CAPA_B_MAX_DIA}/día) → 💵💵 · "
        f"alternativas NCAAB ≤ {ALT_MAX_COSECHA:g} pts → 💵 (tope Micro) · 📐 Compuerta Alt-Line hasta Δ{ALT_MAX_COMPUERTA:g}: "
        f"<b>{'ABIERTA' if compuerta_alt_abierta() else f'en 🔍 ({RM_TXT})'}</b>\n"
        f"Una señal por partido y mercado: <b>{'ON' if ONE_PICK_PER_MARKET else 'OFF'}</b> (excepción desde <b>{SAME_MARKET_OVERRIDE_ROI:.0%}</b> ROI)\n"
        f"Objetivo: Hard Rock FL | De-vig: <b>{DEVIG_METHOD.upper()}</b> | Alt-Line: <b>{'ON' if ALT_LINE_ENABLED else 'OFF'}</b> | Filtro Biblioteca: <b>OBLIGATORIO</b>\n"
        f"CLV + Kelly Dinámico: <b>{'ON' if CLV_ENABLED else 'OFF'}</b> | Persistencia: <b>{esc((DATA_DIR.split() or [DATA_DIR])[0])}</b>\n"
        f"⏱️ Reloj por cercanía 24/7: ≤{PRE_PARTIDO_H:g} h <b>{GAP_CALIENTE_PICO // 60} min</b> en pico / "
        f"<b>{GAP_CALIENTE // 60} min</b> fuera de pico · ≤{GAP_TIBIO_H:g} h <b>{GAP_TIBIO // 60} min</b> · más lejos "
        f"<b>{GAP_LEJOS // 60} min</b> · gobernador de créditos (reserva {CREDITOS_RESERVA:,}) · {texto_ritmo()} (Modo: <b>{mode_now}</b>)\n"
        f"📰 Capa N (noticias antes de la biblioteca): <b>{'ON' if (NOTICIAS_PREVIAS_ON and FUENTES is not None) else 'OFF'}</b>\n"
        f"Escalones: 🌱 <b>{MIN_ROI:.1%}</b> | 🌾 <b>{BASE_ROI:.1%}</b> | ⚡ <b>{HIGH_ROI:.0%}</b> | 🔥 <b>{ELITE_ROI:.0%}+</b> | Tope guía: <b>{MAX_STAKE_PCT:.0%}</b> / partido <b>{MAX_EVENT_PCT:.0%}</b>"
    )
    if RENTA_PEDIDA:
        # V4.5.5: fuera del saludo las líneas de la escalera anterior ($75 y $100), que hoy tiene tope de 5%
        fuera = ("🚀", "🌾 V4.5", "⚡ Escalera", "🪜", "Bankroll:")
        saludo = "\n".join([
            "🚀 <b>Real Harvest Radar V4.5.5 ÉLITE</b> activo · 🌾 Modo Superproactivo 360°",
            f"🌾 Motores: <b>{'ACTIVOS' if RENTA_ON else 'EN PAUSA: falta el descubridor.py V4.5.5 (sin dinero)'}</b>"
            f" · dinero <b>{'ON' if (RENTA_ON and RENTA_DINERO) else 'OFF'}</b> · 1) 3 de 3 + 360° · "
            f"2) detección temprana {TEMPRANA_N} de {TEMPRANA_N} ({'ON' if TEMPRANA_ON else 'OFF'}) · 3) muestra de {RENTA_MIN_N}+ con "
            f"neto en USD positivo (deportes semanales 10+) · 4) ventana intermedia {INTER_N}+ · 5) descubrimiento libre "
            f"(<b>{'ON' if LIBRE_ON else 'OFF'}</b> · la suerte sola lo explica {LIBRE_AZAR:.0%} de las veces o menos) · 6) combinaciones "
            f"({'en medición' if motor_pausa('COMBINACIONES') else 'con dinero'}) · 7) filtros puros "
            f"({'en medición' if motor_pausa('FILTROS') else 'con dinero'})",
            f"💰 Monto: de ${escalera_monto('escudo'):,.0f} a {RENTA_TOPE:.0%} · bankroll <b>${bankroll_actual():,.2f}</b> · "
            f"CLV promedio negativo → monto mínimo · combinadas {'con dinero' if COMB_DINERO else 'en medición'}",
            f"🔗 Archivos V{VERSION_RADAR}: " + " · ".join(f"{n} {'✅' if ok_ else 'EN ESPERA de esta versión'}" for n, ok_ in (
                ("main", True), ("descubridor", RENTA_ON), ("carriles", bool(carriles)), ("vida_patrones", bool(vida)))),
            f"💾 Disco: {esc(txt_respaldo)} · /motores · /pulso · /rentabilidad · /carriles · /vida",
        ] + [x for x in saludo.split("\n") if not x.startswith(fuera)])
    enviar_largo(saludo)
    quota_alerted = {"sent": False}
    while not STOP.is_set():
        heartbeat()
        if not ODDS_API_KEY:
            print("Falta ODDS_API_KEY.")
            monitored_wait(60)
            continue
        try:
            wait = run_cycle(quota_alerted)
            STATE["status"] = "running"
        except Exception as e:
            STATE["status"] = "degraded"
            STATE["last_error"] = f"ciclo: {type(e).__name__}: {e}"
            print(f"Error general del ciclo: {type(e).__name__}: {e}")
            wait = 60
        monitored_wait(wait)


class HealthHandler(BaseHTTPRequestHandler):
    def _health_status(self):
        alive = SCANNER_THREAD is not None and SCANNER_THREAD.is_alive()
        hb_age = time.monotonic() - HEARTBEAT_MONO
        healthy = alive and (hb_age < WATCHDOG_SEC)
        return healthy, alive, round(hb_age, 1)

    def _send_json(self, status_code: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/health", "/healthz"):
            healthy, alive, hb_age = self._health_status()
            self._send_json(200 if healthy else 503, {
                **STATE,
                "scanner_alive": alive,
                "heartbeat_age_sec": hb_age,
            })
            return
        if path == "/stats":
            healthy, _, _ = self._health_status()
            datos = get_clv_stats_summary()
            try:
                datos["creditos_v45"] = v45_creditos()           # V4.5: proyección contra el plan de 5M
            except Exception:
                pass
            self._send_json(200 if healthy else 503, datos)
            return
        self.send_error(404)

    def do_HEAD(self):
        healthy, _, _ = self._health_status()
        self.send_response(200 if healthy else 503)
        self.end_headers()

    def log_message(self, *args):
        return


if __name__ == "__main__":
    SCANNER_THREAD = threading.Thread(target=scanner_loop, name="radar-scanner", daemon=True)
    SCANNER_THREAD.start()
    threading.Thread(target=bucle_comandos, name="radar-comandos", daemon=True).start()
    server = ThreadingHTTPServer(("0.0.0.0", PORT), HealthHandler)

    def handle_shutdown(*_):
        STOP.set()
        threading.Thread(target=server.shutdown, daemon=True).start()

    signal.signal(signal.SIGTERM, handle_shutdown)
    signal.signal(signal.SIGINT, handle_shutdown)

    try:
        server.serve_forever(poll_interval=0.5)
    finally:
        STOP.set()
        server.server_close()
        SCANNER_THREAD.join(timeout=20)
