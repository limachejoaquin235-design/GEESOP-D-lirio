# -*- coding: utf-8 -*-
"""D’LIRIO Lencería · Dashboard Lean 2025 (Streamlit).
Ejecutar:  streamlit run app.py   (deja logo_dlirio.png junto a este archivo)"""
import base64, os
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="D’LIRIO · Dashboard Lean 2025", page_icon="🌹", layout="wide")

# ───────────── Paleta (rojos oscuros y claros, tomados del logo) ─────────────
BRAND, DK1, DK2, MID, LT1, LT2, LT3 = "#C51D2C", "#5C0F1B", "#8B1526", "#C2253A", "#E8707A", "#F5B5BA", "#FDE4E6"
SEMA = {"VERDE": "#2E7D4F", "AMARILLO": "#D99A00", "ROJO": MID}
ICON = {"VERDE": "🟢", "AMARILLO": "🟡", "ROJO": "🔴"}

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO_B64 = ""
for n in ("logo_dlirio.png", "logo.png"):
    p = os.path.join(HERE, n)
    if os.path.exists(p):
        LOGO_B64 = base64.b64encode(open(p, "rb").read()).decode()
        break
LOGO_IMG = f'<img src="data:image/png;base64,{LOGO_B64}" alt="D’LIRIO Lencería">' if LOGO_B64 else "<h2>D’LIRIO</h2>"

st.markdown(f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&display=swap');
html,body,.stApp,[class*="css"]{{font-family:'Jost',sans-serif;}}
.stApp{{background:#FDF3F3;color:{DK1};}}
h1,h2,h3{{color:{DK2};font-weight:500;}}
.hero{{background:{BRAND};border-radius:16px;display:flex;gap:2rem;align-items:center;padding:1.2rem 2rem;color:#fff;margin-bottom:1rem;flex-wrap:wrap}}
.hero img{{width:260px;max-width:100%;border-radius:8px}}
.hero h1{{color:#fff;font-weight:300;font-size:2.3rem;margin:0 0 .3rem}}
.hero p{{margin:0;opacity:.92;font-size:1.05rem}}
.hero .tag{{display:inline-block;margin-top:.8rem;padding:.25rem .9rem;border:1px solid #ffffff99;border-radius:99px}}
.kr{{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:.7rem;margin:.4rem 0 1rem}}
.kc{{background:#fff;border:1px solid {LT2};border-left:6px solid {MID};border-radius:12px;padding:.65rem .9rem;transition:transform .2s,box-shadow .2s}}
.kc:hover{{transform:translateY(-3px);box-shadow:0 8px 18px #8b152630}}
.kc span{{display:block;color:#8A5A60;font-size:.82rem}}
.kc b{{display:block;font-size:1.5rem;font-weight:600;color:{DK2}}}
.kc i{{font-style:normal;font-size:.8rem;color:#8A5A60}}
.box{{background:linear-gradient(120deg,{DK1},{MID});color:#fff;border-radius:14px;padding:.9rem 1.2rem;margin:.3rem 0 1rem}}
.box b{{font-weight:600}}
.stTabs [data-baseweb="tab-list"]{{gap:.4rem}}
.stTabs [data-baseweb="tab"]{{background:#fff;border:1px solid {LT2};border-radius:99px;padding:.3rem 1.1rem;color:{DK1}}}
.stTabs [aria-selected="true"]{{background:{DK2};color:#fff;border-color:{DK2}}}
.stTabs [data-baseweb="tab-highlight"],.stTabs [data-baseweb="tab-border"]{{display:none}}
[data-testid="stSidebar"]{{background:{LT3}}}
table.tb{{width:100%;border-collapse:collapse;font-size:.92rem;background:#fff;border-radius:10px;overflow:hidden}}
table.tb th{{background:{DK2};color:#fff;padding:.5rem .6rem;text-align:left;font-weight:500}}
table.tb td{{padding:.45rem .6rem;border-bottom:1px solid {LT3}}}
table.tb tr:nth-child(even) td{{background:#FFF8F8}}
</style>""", unsafe_allow_html=True)

# ───────────── Datos (Panel_de_Control_DLirio.xlsx) ─────────────
MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Setiembre", "Octubre", "Noviembre", "Diciembre"]
PROD = [431, 431, 431, 529, 663, 464, 498, 581, 626, 464, 663, 928]
DEF = [92, 84, 89, 96, 89, 70, 84, 74, 77, 87, 81, 105]
VEN = [3893.02, 3893.02, 3893.02, 4779.17, 5990.56, 4191.15, 4578.75, 5371.97, 5668.10, 4191.15, 5990.56, 8382.30]
COS = [2725.11, 2725.11, 2725.11, 3345.42, 4193.39, 2933.81, 3205.13, 3760.38, 3967.67, 2933.81, 4193.39, 5867.61]
GASTO = 850.0
DM = pd.DataFrame({"Mes": MESES, "Producción": PROD, "Defectos": DEF, "Ventas": VEN, "Costo de fabricación": COS})
DM["Utilidad bruta"] = DM["Ventas"] - DM["Costo de fabricación"]
DM["Utilidad operativa"] = DM["Utilidad bruta"] - GASTO
DM["Tasa de defectos"] = DM["Defectos"] / DM["Producción"] * 100
PRODUCTOS = {"Brasieres": (1727, 275, 8.24, 5.768), "Tangas": (1439, 329, 4.31, 3.017), "Conjuntos": (3543, 424, 11.40, 7.98)}
COSTOS = {"Costo de fabricación": 42575.94, "Administración": 5400.0, "Servicios básicos": 2160.0, "Mantenimiento": 1200.0, "Empaque y distribución": 1440.0}
PERDIDAS = {"Prendas reprocesables": 1520.39, "Prendas irrecuperables": 894.35}

OBJ = [
    dict(id="O1", sn="O1 Estandarizado", nombre="Trabajo estandarizado", tool="Trabajo estandarizado + Ciclo PHVA", causa="Máquina: tensión del hilo / ajuste de puntada inadecuados", inv=500, antes=362.21, desp=144.88, rec=60),
    dict(id="O2", sn="O2 SOP y catálogo", nombre="SOP y catálogo visual", tool="Estandarización de procesos (SOP-CAL-02 + catálogo visual)", causa="Medición: defectos que no se detectan oportunamente", inv=700, antes=482.95, desp=169.03, rec=90),
    dict(id="O3", sn="O3 SMED y TPM", nombre="SMED y TPM", tool="SMED y TPM (cambio de modelo y mantenimiento autónomo)", causa="Método: variación en la forma de ejecutar la costura", inv=350, antes=362.21, desp=162.99, rec=90),
    dict(id="O4", sn="O4 Six Sigma", nombre="Six Sigma y Poka-Yoke", tool="Six Sigma (DMAIC) + guía Poka-Yoke", causa="Mano de obra: diferencias en manipulación y alineación de piezas", inv=1300, antes=724.42, desp=217.33, rec=120),
    dict(id="O5", sn="O5 Jidoka", nombre="Jidoka y control de materiales", tool="Gestión visual / Jidoka", causa="Materiales: variación de telas, elásticos o encajes", inv=600, antes=482.95, desp=193.18, rec=90),
]
# (objetivo, indicador, unidad, antes, después, meta, sentido, formato)
KPI = [
    (0, "Tiempo total de proceso por lote", "min/lote", 774, 706, 706, "Menor", "num"),
    (0, "Proporción de prendas defectuosas", "%", .05, .0343, .04, "Menor", "pct"),
    (0, "Elástico bien colocado", "%", .95, .9848, .95, "Mayor", "pct"),
    (0, "Cumplimiento del plan de producción", "%", .95, .9371, .95, "Mayor", "pct"),
    (1, "Eficacia de inspección de calidad (EIC)", "%", .7343, .9608, .951, "Mayor", "pct"),
    (1, "Defectos escapados al mercado", "und/año", 76, 2, 0, "Menor", "num"),
    (1, "Proporción de defectos en línea (p)", "%", .0426, .034, .033, "Menor", "pct"),
    (1, "Efectividad de inspectores (blind test)", "%", .70, .9667, .95, "Mayor", "pct"),
    (2, "Tiempo de paro por cambio de modelo (total)", "min/ciclo", 347, 125.8, 156.15, "Menor", "num"),
    (2, "Paro por cambio de modelo – Brasier", "min/ciclo", 114, 41.5, 51.3, "Menor", "num"),
    (2, "Paro por cambio de modelo – Tanga", "min/ciclo", 85, 30.9, 38.25, "Menor", "num"),
    (2, "Paro por cambio de modelo – Conjunto", "min/ciclo", 148, 53.4, 66.6, "Menor", "num"),
    (3, "Porcentaje de prendas defectuosas", "%", .15, .041, .045, "Menor", "pct"),
    (3, "Costo operativo anual del problema", "S/", 1200, 568, 568, "Menor", "num"),
    (3, "Desviación estándar de alineación", "mm", .847, .4, .4, "Menor", "num"),
    (4, "Lotes de materiales no conformes", "%", .1532, .1034, .10, "Menor", "pct"),
    (4, "Costo anual del problema de materiales", "S/", 482.95, 193.18, 193.18, "Menor", "num"),
]
INVD = {
    0: [("Diagnóstico y levantamiento de parámetros de costura", 130), ("Procedimientos de trabajo estandarizado", 100), ("Implementación y validación piloto", 100), ("Instructivos visuales", 90), ("Capacitación y evaluación del personal", 80)],
    1: [("Catálogos visuales", 180), ("SOP de inspección", 150), ("Capacitación de inspectores", 140), ("Materiales y herramientas de inspección", 130), ("Formatos de registro y trazabilidad", 100)],
    2: [("Kits de herramientas y organizadores", 100), ("Diagnóstico de cambios de modelo", 90), ("Señalización y controles visuales", 60), ("Elementos de preparación y ajuste", 50), ("Capacitación y piloto SMED", 50)],
    3: [("Fabricación de guía y posicionamiento", 400), ("Diseño técnico de la guía Poka-Yoke", 300), ("Instalación y calibración", 180), ("Validación de muestras y pruebas", 170), ("Capacitación y estandarización de uso", 150), ("Contingencia de implementación", 100)],
    4: [("Herramientas para inspección de materiales", 180), ("Zona de recepción y separación", 120), ("Etiquetas y señalización", 90), ("Formatos de trazabilidad", 80), ("Pruebas piloto de verificación", 70), ("Capacitación del personal", 60)],
}
ESC = {"Pesimista": 0.7, "Esperado": 1.0, "Optimista": 1.2}

# ───────────── Cálculo financiero (misma lógica que la hoja Calc) ─────────────
def irr(fl):
    f = lambda r: sum(c / (1 + r) ** i for i, c in enumerate(fl))
    lo, hi = -0.95, 10.0
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
    return (lo + hi) / 2

def fin(inv, bruto, rec, f, cok):
    ah = bruto * f; ne = ah - rec; fa = (1 - (1 + cok) ** -5) / cok
    fl = [-inv] + [ne] * 5
    return dict(inv=inv, ahorro=ah, rec=rec, neto=ne, flujo=fl, tir=irr(fl),
                van=-inv + sum(ne / (1 + cok) ** t for t in range(1, 6)),
                bc=ah * fa / (inv + rec * fa), pri=inv / ne * 12 if ne > 0 else None, roi=(ne * 5 - inv) / inv)

def calc_all(f, cok):
    r = [fin(o["inv"], o["antes"] - o["desp"], o["rec"], f, cok) for o in OBJ]
    r.append(fin(sum(o["inv"] for o in OBJ), sum(o["antes"] - o["desp"] for o in OBJ), sum(o["rec"] for o in OBJ), f, cok))
    return r  # índice 5 = total

def cumpl(a, d, m, s, despues):
    if s == "Menor":
        if not despues: return 1 if a <= m else (0 if m == 0 else m / a)
        return 1 if d <= m else (max(0, 1 - d / a) if m == 0 else m / d)
    if not despues: return 1 if a >= m else a / m
    return 1 if d >= m else d / m

def sema_c(c): return "VERDE" if c >= 1 else "AMARILLO" if c >= .9 else "ROJO"
def sema_van(v): return "VERDE" if v > 0 else "ROJO"
def sema_tir(t, cok): return "ROJO" if t is None else "VERDE" if t >= cok else "AMARILLO" if t >= cok - .02 else "ROJO"
def sema_bc(b): return "VERDE" if b >= 1.05 else "AMARILLO" if b >= 1 else "ROJO"
def sema_pri(p): return "ROJO" if p is None else "VERDE" if p <= 30 else "AMARILLO" if p <= 48 else "ROJO"
def sema_roi(r): return "VERDE" if r >= .5 else "AMARILLO" if r >= 0 else "ROJO"

# ───────────── Utilidades de presentación ─────────────
money = lambda x: f"S/ {x:,.2f}"
pct = lambda x, d=2: "n.d." if x is None else f"{x * 100:.{d}f} %"
def num(v): return f"{v:,.0f}" if float(v).is_integer() else f"{v:,.2f}".rstrip("0").rstrip(".")
def vfmt(v, fm): return f"{v * 100:.2f} %" if fm == "pct" else num(v)

def cards(items):
    h = ""
    for l, v, sub, s in items:
        c = SEMA.get(s, MID)
        h += f'<div class="kc" style="border-left-color:{c}"><span>{l}</span><b>{v}</b><i>{ICON.get(s, "")} {sub}</i></div>'
    st.markdown(f'<div class="kr">{h}</div>', unsafe_allow_html=True)

def table(df):
    st.markdown(df.to_html(index=False, classes="tb", border=0, escape=False), unsafe_allow_html=True)

_V = tuple(int(x) for x in st.__version__.split(".")[:2] if x.isdigit())
def show(fig, key):
    fig.update_layout(margin=dict(l=10, r=10, t=50, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      font=dict(family="Jost, sans-serif", color=DK1), title_font=dict(size=15, color=DK2), legend=dict(orientation="h", y=-0.18))
    fig.update_xaxes(gridcolor=LT3, zeroline=False); fig.update_yaxes(gridcolor=LT3, zeroline=False)
    try:
        if _V >= (1, 52): st.plotly_chart(fig, width="stretch", key=key)
        else: st.plotly_chart(fig, use_container_width=True, key=key)
    except TypeError:
        st.plotly_chart(fig, use_container_width=True, key=key)

# ───────────── Barra lateral ─────────────
with st.sidebar:
    st.markdown(f'<div style="background:{BRAND};border-radius:12px;padding:.4rem">{LOGO_IMG}</div>', unsafe_allow_html=True)
    st.markdown("### Controles")
    esc = st.selectbox("Escenario de ahorro", list(ESC), index=1, help="Pesimista 70 % · Esperado 100 % · Optimista 120 % del ahorro bruto")
    cok = st.slider("COK (tasa de descuento)", 8, 25, 14, format="%d %%") / 100
    sit = st.radio("Situación del proceso", ["ANTES", "DESPUÉS"], index=1, horizontal=True)
    st.caption("Con COK 14 % y escenario Esperado se reproducen los VAN y TIR del panel de control (base 2025, horizonte de 5 años).")
F = ESC[esc]
R = calc_all(F, cok); T = R[5]

st.markdown(f"""<div class="hero">{LOGO_IMG}<div><h1>Dashboard Lean 2025</h1>
<p>Cinco objetivos para reducir prendas defectuosas y desperdicios operativos en la confección de ropa interior.</p>
<span class="tag">Tangas · Brasieres · Conjuntos</span></div></div>""", unsafe_allow_html=True)

t1, t2, t3, t4, t5 = st.tabs(["Resumen", "Situación 2025", "Objetivos", "Comparativa", "Conclusiones"])

# ═════════ 1 · RESUMEN ═════════
with t1:
    st.markdown(f'<div class="box">Escenario <b>{esc}</b> · COK <b>{cok:.0%}</b> · 5 años · Inversión conjunta <b>{money(T["inv"])}</b> para ahorrar <b>{money(T["ahorro"])}</b> al año.</div>', unsafe_allow_html=True)
    cards([("Inversión inicial", money(T["inv"]), "5 objetivos", None), ("Beneficio neto anual", money(T["neto"]), "ahorro − recurrentes", sema_van(T["neto"])),
           ("VAN", money(T["van"]), "VAN > 0", sema_van(T["van"])), ("TIR", pct(T["tir"]), f"vs COK {cok:.0%}", sema_tir(T["tir"], cok)),
           ("Beneficio / Costo", f'{T["bc"]:.2f}', "B/C ≥ 1.05", sema_bc(T["bc"])), ("PRI", "n.d." if T["pri"] is None else f'{T["pri"]:.1f} meses', "≤ 30 verde", sema_pri(T["pri"])),
           ("ROI 5 años", pct(T["roi"]), "≥ 50 % verde", sema_roi(T["roi"]))])
    c1, c2 = st.columns([1, 1.4])
    first = [next(i for i, k in enumerate(KPI) if k[0] == j) for j in range(5)]
    cum = [cumpl(KPI[i][3], KPI[i][4], KPI[i][5], KPI[i][6], sit == "DESPUÉS") for i in first]
    avg = sum(cum) / 5
    g = go.Figure(go.Indicator(mode="gauge+number", value=min(avg, 1) * 100, number=dict(suffix=" %", valueformat=".1f"),
                               title=dict(text=f"Cumplimiento de metas · {sit}"),
                               gauge=dict(axis=dict(range=[0, 100]), bar=dict(color=DK2), bgcolor=LT3,
                                          steps=[dict(range=[0, 90], color=LT2), dict(range=[90, 100], color=LT1)])))
    with c1: show(g, "g_gauge")
    b = go.Figure([go.Bar(name="ANTES", x=[o["id"] for o in OBJ], y=[o["antes"] for o in OBJ], marker_color=DK1),
                   go.Bar(name="DESPUÉS", x=[o["id"] for o in OBJ], y=[o["desp"] for o in OBJ], marker_color=LT1)])
    b.update_layout(barmode="group", title="Costo anual del problema por objetivo (S/)")
    with c2: show(b, "g_costos")
    c3, c4 = st.columns(2)
    w = go.Figure(go.Waterfall(x=["Ahorro bruto", "Costos recurrentes", "Beneficio neto"], measure=["relative", "relative", "total"],
                               y=[T["ahorro"], -T["rec"], T["neto"]], connector=dict(line=dict(color=LT2)),
                               increasing=dict(marker=dict(color=LT1)), decreasing=dict(marker=dict(color=DK1)), totals=dict(marker=dict(color=DK2))))
    w.update_layout(title="Del ahorro bruto al beneficio neto (S/ por año)")
    with c3: show(w, "g_wf")
    ac, ds, a, d_ = [], [], 0, 0
    for t, c in enumerate(T["flujo"]):
        a += c; d_ += c / (1 + cok) ** t; ac.append(a); ds.append(d_)
    fl = go.Figure([go.Scatter(x=[f"Año {i}" for i in range(6)], y=ac, name="Acumulado", mode="lines+markers", line=dict(color=DK2, width=3)),
                    go.Scatter(x=[f"Año {i}" for i in range(6)], y=ds, name="Acumulado descontado", mode="lines+markers", line=dict(color=LT1, width=3, dash="dot"))])
    fl.add_hline(y=0, line_color=DK1, line_width=1); fl.update_layout(title="Flujo de caja consolidado (S/)")
    with c4: show(fl, "g_flujo")

# ═════════ 2 · SITUACIÓN 2025 ═════════
with t2:
    tp, td = sum(PROD), sum(DEF); uo = DM["Utilidad operativa"].sum()
    cards([("Producción 2025", f"{tp:,}", "prendas", None), ("Defectuosas", f"{td:,}", f"{td / tp:.2%} de la producción", "ROJO"),
           ("Ventas", money(sum(VEN)), "ingresos anuales", None), ("Utilidad bruta", money(DM["Utilidad bruta"].sum()), "ventas − fabricación", None),
           ("Utilidad operativa", money(uo), f"margen {uo / sum(VEN):.2%}", "VERDE")])
    st.subheader("Producción y defectos por producto")
    sel = st.radio("Producto", ["Todos"] + list(PRODUCTOS), horizontal=True, label_visibility="collapsed")
    L = PRODUCTOS if sel == "Todos" else {sel: PRODUCTOS[sel]}
    pt, pd_ = sum(v[0] for v in L.values()), sum(v[1] for v in L.values())
    a, b = st.columns(2)
    dn = go.Figure(go.Pie(labels=["Conformes", "Defectuosas"], values=[pt - pd_, pd_], hole=.6, marker=dict(colors=[LT1, DK1]), textinfo="label+percent"))
    dn.update_layout(title=f"{sel}: {pt:,} prendas · {pd_ / pt:.2%} defectuosas")
    with a: show(dn, "g_dn")
    bp = go.Figure(go.Bar(x=list(PRODUCTOS), y=[v[1] / v[0] * 100 for v in PRODUCTOS.values()],
                          marker_color=[DK2 if sel in ("Todos", k) else LT2 for k in PRODUCTOS], text=[f"{v[1] / v[0]:.2%}" for v in PRODUCTOS.values()]))
    bp.update_layout(title="% de defectos por producto"); 
    with b: show(bp, "g_bp")
    if sel != "Todos":
        v = PRODUCTOS[sel]; cards([("Precio de venta", money(v[2]), "por unidad", None), ("Costo de fabricación", money(v[3]), "por unidad", None), ("Margen bruto unitario", money(v[2] - v[3]), f"{(v[2] - v[3]) / v[2]:.1%} del precio", "VERDE")])
    st.subheader("Evolución mensual")
    met = st.selectbox("Indicador mensual", ["Ventas", "Costo de fabricación", "Utilidad bruta", "Utilidad operativa", "Producción", "Defectos", "Tasa de defectos"])
    s = DM[met]; mx = s.max()
    bm = go.Figure(go.Bar(x=DM["Mes"], y=s, marker_color=[DK1 if x == mx else LT1 for x in s]))
    bm.update_layout(title=f"{met} por mes (el mes más alto en rojo oscuro)"); show(bm, "g_mes")
    st.subheader("Evaluación trimestral")
    DM["T"] = ["T" + str(i // 3 + 1) for i in range(12)]
    Q = DM.groupby("T")[["Producción", "Defectos", "Ventas", "Utilidad operativa"]].sum()
    Q["Tasa"] = Q["Defectos"] / Q["Producción"] * 100
    qf = go.Figure([go.Bar(x=Q.index, y=Q["Utilidad operativa"], name="Utilidad operativa (S/)", marker_color=LT1),
                    go.Scatter(x=Q.index, y=Q["Tasa"], name="Tasa de defectos (%)", yaxis="y2", mode="lines+markers", line=dict(color=DK1, width=3))])
    qf.update_layout(title="Utilidad operativa y tasa de defectos por trimestre", yaxis2=dict(overlaying="y", side="right", showgrid=False, ticksuffix=" %"))
    show(qf, "g_q")
    st.subheader("Diagnóstico de costos")
    a, b = st.columns(2)
    cf = go.Figure(go.Pie(labels=list(COSTOS), values=list(COSTOS.values()), hole=.55, marker=dict(colors=[DK1, DK2, MID, LT1, LT2])))
    cf.update_layout(title=f"Costo anual total: {money(sum(COSTOS.values()))}")
    with a: show(cf, "g_cf")
    pf = go.Figure(go.Bar(y=list(PERDIDAS), x=list(PERDIDAS.values()), orientation="h", marker_color=[LT1, DK1], text=[money(v) for v in PERDIDAS.values()]))
    pf.update_layout(title=f"Pérdidas por calidad: {money(sum(PERDIDAS.values()))}")
    with b: show(pf, "g_pf")

# ═════════ 3 · OBJETIVOS ═════════
with t3:
    ix = st.radio("Objetivo", range(5), format_func=lambda i: OBJ[i]["sn"], horizontal=True, label_visibility="collapsed")
    o, r = OBJ[ix], R[ix]
    costo_sit = o["antes"] if sit == "ANTES" else o["desp"]
    st.markdown(f'<div class="box"><b>{o["id"]} · {o["nombre"]}</b><br>Herramienta: {o["tool"]}<br>Causa abordada → {o["causa"]}</div>', unsafe_allow_html=True)
    cards([("Inversión", money(r["inv"]), "inicial", None), ("Costo anual del problema", money(costo_sit), f"situación {sit}", None),
           ("Ahorro bruto anual", money(r["ahorro"]), esc, None), ("Beneficio neto anual", money(r["neto"]), "tras costos recurrentes", sema_van(r["neto"])),
           ("VAN", money(r["van"]), "VAN > 0", sema_van(r["van"])), ("TIR", pct(r["tir"]), f"vs COK {cok:.0%}", sema_tir(r["tir"], cok)),
           ("B/C", f'{r["bc"]:.2f}', "≥ 1.05 verde", sema_bc(r["bc"])), ("PRI", "n.d." if r["pri"] is None else f'{r["pri"]:.1f} meses', "≤ 30 verde", sema_pri(r["pri"])),
           ("ROI 5 años", pct(r["roi"]), "≥ 50 % verde", sema_roi(r["roi"]))])
    ks = [k for k in KPI if k[0] == ix]
    rows, labs, ca, cd = [], [], [], []
    for k in ks:
        c0, c1_ = cumpl(k[3], k[4], k[5], k[6], False), cumpl(k[3], k[4], k[5], k[6], True)
        rows.append({"Indicador": k[1], "Unidad": k[2], "ANTES": vfmt(k[3], k[7]), "DESPUÉS": vfmt(k[4], k[7]), "Meta": vfmt(k[5], k[7]),
                     "Cumpl. DESPUÉS": f"{c1_:.1%}", "Estado": f"{ICON[sema_c(c1_)]} {sema_c(c1_)}"})
        labs.append(k[1]); ca.append(c0 * 100); cd.append(c1_ * 100)
    st.subheader("Indicadores técnicos: antes vs después")
    table(pd.DataFrame(rows))
    kf = go.Figure([go.Bar(name="ANTES", y=labs, x=ca, orientation="h", marker_color=DK1), go.Bar(name="DESPUÉS", y=labs, x=cd, orientation="h", marker_color=LT1)])
    kf.add_vline(x=100, line_dash="dash", line_color=DK2); kf.update_layout(barmode="group", title="Cumplimiento de la meta (%)", height=120 + 80 * len(ks), xaxis=dict(range=[0, 110]))
    show(kf, f"g_kpi{ix}")
    a, b = st.columns(2)
    P = sorted(INVD[ix], key=lambda x: -x[1]); tot = sum(x[1] for x in P)
    cu, acc = [], 0
    for x in P: acc += x[1]; cu.append(acc / tot)
    pr = go.Figure([go.Bar(x=[x[0] for x in P], y=[x[1] for x in P], name="Monto (S/)", marker_color=DK2),
                    go.Scatter(x=[x[0] for x in P], y=cu, name="% acumulado", yaxis="y2", mode="lines+markers", line=dict(color=LT1, width=3))])
    pr.update_layout(title="Pareto de la inversión por partida", yaxis2=dict(overlaying="y", side="right", range=[0, 1.05], tickformat=".0%", showgrid=False), xaxis=dict(showticklabels=False))
    with a: show(pr, f"g_par{ix}")
    modo = st.radio("Flujo de caja", ["Neto anual", "Acumulado", "Acumulado descontado"], horizontal=True)
    fl_ = r["flujo"]
    if modo == "Acumulado": yy = [sum(fl_[:i + 1]) for i in range(6)]
    elif modo == "Acumulado descontado": yy = [sum(fl_[t] / (1 + cok) ** t for t in range(i + 1)) for i in range(6)]
    else: yy = fl_
    ff = go.Figure(go.Bar(x=[f"Año {i}" for i in range(6)], y=yy, marker_color=[DK1 if v < 0 else LT1 for v in yy]))
    ff.update_layout(title=f"Flujo de caja · {modo.lower()} (S/)")
    with b: show(ff, f"g_fl{ix}")
    ev = go.Figure(go.Bar(x=list(ESC), y=[calc_all(f, cok)[ix]["van"] for f in ESC.values()], marker_color=[LT2, DK2, LT1],
                          text=[money(calc_all(f, cok)[ix]["van"]) for f in ESC.values()]))
    ev.add_hline(y=0, line_color=DK1); ev.update_layout(title="VAN por escenario de ahorro")
    show(ev, f"g_esc{ix}")

# ═════════ 4 · COMPARATIVA ═════════
with t4:
    D = pd.DataFrame([dict(Objetivo=o["sn"], inv=r["inv"], ahorro=r["ahorro"], neto=r["neto"], van=r["van"], tir=r["tir"], bc=r["bc"], pri=r["pri"], roi=r["roi"],
                           red=(o["antes"] - o["desp"]) / o["antes"]) for o, r in zip(OBJ, R)])
    for _c in ("tir", "pri"):
        D[_c] = pd.to_numeric(D[_c])
    M = {"VAN (S/)": ("van", money, 1), "TIR": ("tir", pct, 1), "Beneficio / Costo": ("bc", lambda x: f"{x:.2f}", 1), "ROI 5 años": ("roi", pct, 1),
         "PRI en meses (menor es mejor)": ("pri", lambda x: f"{x:.1f}", -1), "Inversión (menor es mejor)": ("inv", money, -1),
         "Beneficio neto anual (S/)": ("neto", money, 1), "Reducción del costo del problema": ("red", pct, 1)}
    mk = st.selectbox("Ordenar los objetivos por", list(M))
    k, fm, sg = M[mk]
    S = D.sort_values(k, ascending=(sg == -1)).reset_index(drop=True)
    st.markdown(f'<div class="box"><b>{S.loc[0, "Objetivo"]}</b> lidera en {mk.split(" (")[0]}: <b>{fm(S.loc[0, k])}</b> · último lugar: {S.loc[4, "Objetivo"]} ({fm(S.loc[4, k])})</div>', unsafe_allow_html=True)
    br = go.Figure(go.Bar(y=S["Objetivo"][::-1], x=S[k][::-1], orientation="h", marker_color=[LT2, LT1, MID, DK2, DK1], text=[fm(v) for v in S[k][::-1]]))
    br.update_layout(title=f"Ranking por {mk}"); show(br, "g_rank")
    a, b = st.columns(2)
    sc = go.Figure(go.Scatter(x=D["inv"], y=D["van"], mode="markers+text", text=D["Objetivo"], textposition="top center",
                              marker=dict(size=[max(x, 30) / 6 for x in D["neto"]], color=D["tir"], colorscale=[[0, LT2], [1, DK1]], showscale=True, colorbar=dict(title="TIR", tickformat=".0%"))))
    sc.add_hline(y=0, line_color=DK1); sc.update_layout(title="Inversión vs VAN (tamaño = beneficio neto)", xaxis_title="Inversión (S/)", yaxis_title="VAN (S/)")
    with a: show(sc, "g_sc")
    ax = [("VAN", "van", 1), ("TIR", "tir", 1), ("B/C", "bc", 1), ("ROI", "roi", 1), ("Rapidez (PRI)", "pri", -1), ("Reducción", "red", 1)]
    pick = st.multiselect("Objetivos en el radar", list(D["Objetivo"]), default=list(D["Objetivo"]))
    rd = go.Figure()
    for i, row in D.iterrows():
        if row["Objetivo"] not in pick: continue
        vals = []
        for _, kk, s_ in ax:
            col = D[kk].astype(float); lo, hi = col.min(), col.max()
            x = 0.5 if hi == lo else (row[kk] - lo) / (hi - lo)
            vals.append(x if s_ == 1 else 1 - x)
        rd.add_trace(go.Scatterpolar(r=vals + vals[:1], theta=[a_[0] for a_ in ax] + [ax[0][0]], name=row["Objetivo"], fill="toself", opacity=.55, line=dict(color=[DK1, DK2, MID, LT1, LT2][i])))
    rd.update_layout(title="Perfil relativo (1 = mejor de los cinco)", polar=dict(radialaxis=dict(range=[0, 1], showticklabels=False)))
    with b: show(rd, "g_rd")
    hm = [[calc_all(f, cok)[i]["van"] for f in ESC.values()] for i in range(5)]
    hf = go.Figure(go.Heatmap(z=hm, x=list(ESC), y=D["Objetivo"], colorscale=[[0, LT3], [1, DK1]], text=[[money(v) for v in row_] for row_ in hm], texttemplate="%{text}", showscale=False))
    hf.update_layout(title="VAN por objetivo y escenario de ahorro"); show(hf, "g_hm")
    st.subheader("Cara a cara")
    x1, x2 = st.columns(2)
    A = x1.selectbox("Objetivo A", list(D["Objetivo"]), index=0); B = x2.selectbox("Objetivo B", list(D["Objetivo"]), index=3)
    ra, rb = D[D["Objetivo"] == A].iloc[0], D[D["Objetivo"] == B].iloc[0]
    rows = []
    for lab, (kk, ff_, s_) in M.items():
        va, vb = ra[kk], rb[kk]; win = 0 if va == vb or va is None or vb is None else (1 if (va - vb) * s_ > 0 else 2)
        rows.append({"Indicador": lab, A: ("🏆 " if win == 1 else "") + ff_(va), B: ("🏆 " if win == 2 else "") + ff_(vb)})
    table(pd.DataFrame(rows))

# ═════════ 5 · CONCLUSIONES ═════════
with t5:
    st.markdown(f'<div class="box">En 2025 se produjeron <b>6,709</b> prendas y <b>1,028</b> salieron defectuosas (<b>15.32 %</b>). Las pérdidas por reprocesos e irrecuperables suman <b>S/ 2,414.74</b>. Con los cinco objetivos, el escenario esperado da VAN <b>S/ 248.56</b> y TIR <b>16.96 %</b> frente a un COK de 14 %: es viable, pero con poco margen.</div>', unsafe_allow_html=True)
    table(pd.DataFrame([
        ["O1 · Trabajo estandarizado", "Tiempo por lote", "774 min", "706 min", "↓ 8.8 %"], ["O2 · SOP y catálogo visual", "Eficacia de inspección", "73.43 %", "96.08 %", "↑ 22.65 pp"],
        ["O3 · SMED y TPM", "Paro por cambio de modelo", "347 min", "125.8 min", "↓ 63.75 %"], ["O4 · Six Sigma y Poka-Yoke", "Defectos de alineación", "15.0 %", "4.1 %", "↓ 10.9 pp"],
        ["O5 · Jidoka y control de materiales", "Lotes no conformes", "15.32 %", "10.34 %", "↓ 4.98 pp"]], columns=["Objetivo", "Indicador principal", "Antes", "Después", "Lectura"]))
    CR = [("O1 · Trabajo estandarizado", "Mejora el tiempo por lote y los defectos, pero el cumplimiento del plan (93.71 %) queda bajo la meta de 95 %.", "Fichas técnicas visibles por operación; verificar parámetros de costura al inicio de cada lote; revisar cada semana la brecha del plan de producción."),
          ("O2 · SOP y catálogo visual", "La eficacia de inspección sube a 96.08 %, pero aún escapan 2 defectos al mercado y los defectos en línea (3.40 %) superan la meta de 3.30 %.", "Actualizar el catálogo con fotos y criterios de aceptación; verificaciones cruzadas; analizar cada defecto que llegue a etapas posteriores."),
          ("O3 · SMED y TPM", "El paro por cambio de modelo baja a 125.8 min, por debajo de la meta de 156.15 min; su sostenibilidad depende de mantener las rutinas.", "Separar tareas internas y externas; preparar herramientas antes del cambio; calendario de mantenimiento preventivo y registro de minutos de paro."),
          ("O4 · Six Sigma y Poka-Yoke", "Los defectos de alineación bajan a 4.1 % (meta 4.5 %). Es el resultado de una muestra de 1,000 prendas, no la tasa anual global.", "Verificar la calibración de la guía; registrar muestras antes y después; mantener separado el piloto de los indicadores anuales."),
          ("O5 · Jidoka y control de materiales", "Los lotes no conformes bajan a 10.34 %, todavía sobre la meta de 10 %.", "Criterios de aceptación para telas, elásticos y encajes; identificar lotes retenidos; registros de proveedor, lote e inspección.")]
    for t, c, rc in CR:
        with st.expander(t):
            st.markdown(f"**Conclusión.** {c}"); st.markdown(f"**Recomendación.** {rc}")
    st.info("Seguimiento transversal: un responsable por objetivo, revisión mensual de KPI, y acciones correctivas con fecha y responsable. Antes de presentar los ahorros como logrados, confirma la ejecución con registros operativos y mediciones posteriores.")
