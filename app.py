import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

st.set_page_config(
    page_title="EstadísticaLab · Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

C = {
    "bg":         "#0D1117",
    "surface":    "#161B22",
    "surface2":   "#1C2333",
    "border":     "#30363D",
    "accent":     "#58A6FF",
    "accent2":    "#3FB950",
    "accent3":    "#FF7B72",
    "accent4":    "#D2A8FF",
    "accent5":    "#FFA657",
    "text":       "#E6EDF3",
    "text_sub":   "#8B949E",
    "text_dim":   "#484F58",
}

PALETA = [C["accent"], C["accent2"], C["accent5"], C["accent3"], C["accent4"]]
COLORES_ESTADO = {"Aprobado": C["accent2"], "Reprobado": C["accent3"], "En curso": C["accent5"]}

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght=400;500;600;700;800&family=JetBrains+Mono:wght=400;600&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif !important;
    background-color: {C['bg']} !important;
    color: {C['text']} !important;
}}

.stApp {{
    background: {C['bg']} !important;
}}
.main .block-container {{
    background: {C['bg']} !important;
    padding: 2rem 2.5rem 4rem !important;
    max-width: 1280px;
}}

section[data-testid="stSidebar"] {{
    background: {C['surface']} !important;
    border-right: 1px solid {C['border']} !important;
}}
section[data-testid="stSidebar"] > div {{
    padding: 0 !important;
}}

#MainMenu, footer, header {{ visibility: hidden; }}

div[data-testid="stRadio"] > label {{
    display: none;
}}
div[data-testid="stRadio"] > div {{
    gap: 2px !important;
}}
div[data-testid="stRadio"] > div > label {{
    border-radius: 8px !important;
    padding: 10px 16px !important;
    transition: all 0.2s ease !important;
    cursor: pointer !important;
    border: none !important;
}}
div[data-testid="stRadio"] > div > label:hover {{
    background: {C['surface2']} !important;
}}

.stDataFrame {{
    border-radius: 10px !important;
    overflow: hidden !important;
    border: 1px solid {C['border']} !important;
}}
iframe {{
    border-radius: 10px !important;
}}

[data-testid="stFileUploader"] {{
    background: {C['surface2']} !important;
    border: 1px dashed {C['border']} !important;
    border-radius: 10px !important;
}}

.stSlider > div > div > div > div {{
    background: {C['accent']} !important;
}}

.stToggle > label > div[data-testid="stMarkdownContainer"] {{
    color: {C['text_sub']} !important;
    font-size: 0.82rem !important;
}}

::-webkit-scrollbar {{ width: 6px; height: 6px; }}
::-webkit-scrollbar-track {{ background: {C['bg']}; }}
::-webkit-scrollbar-thumb {{ background: {C['border']}; border-radius: 3px; }}

@keyframes fadeUp {{
    from {{ opacity: 0; transform: translateY(18px); }}
    to   {{ opacity: 1; transform: translateY(0); }}
}}
@keyframes fadeIn {{
    from {{ opacity: 0; }}
    to   {{ opacity: 1; }}
}}

.anim-fadeup  {{ animation: fadeUp 0.5s ease both; }}
.anim-fadein  {{ animation: fadeIn 0.4s ease both; }}
.anim-delay-1 {{ animation-delay: 0.1s; }}
.anim-delay-2 {{ animation-delay: 0.2s; }}
.anim-delay-3 {{ animation-delay: 0.3s; }}
.anim-delay-4 {{ animation-delay: 0.4s; }}
.anim-delay-5 {{ animation-delay: 0.5s; }}

.card {{
    background: {C['surface']};
    border: 1px solid {C['border']};
    border-radius: 14px;
    padding: 22px 24px;
    margin-bottom: 16px;
    animation: fadeUp 0.45s ease both;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}}
.card:hover {{
    border-color: {C['accent']}44;
    box-shadow: 0 0 24px {C['accent']}11;
}}

.kpi-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 12px;
    margin-bottom: 20px;
}}
.kpi {{
    background: {C['surface']};
    border: 1px solid {C['border']};
    border-radius: 12px;
    padding: 18px 16px;
    text-align: center;
    animation: fadeUp 0.4s ease both;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    position: relative;
    overflow: hidden;
}}
.kpi::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--kpi-color, {C['accent']}), transparent);
}}
.kpi:hover {{
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(0,0,0,0.3);
}}
.kpi-icon  {{ font-size: 1.4rem; margin-bottom: 6px; }}
.kpi-value {{
    font-size: 1.9rem;
    font-weight: 800;
    color: var(--kpi-color, {C['accent']});
    font-family: 'JetBrains Mono', monospace;
    line-height: 1;
}}
.kpi-label {{
    font-size: 0.72rem;
    color: {C['text_sub']};
    margin-top: 6px;
    font-weight: 500;
    letter-spacing: 0.03em;
}}
.kpi-formula {{
    font-size: 0.64rem;
    color: {C['text_dim']};
    margin-top: 3px;
    font-family: 'JetBrains Mono', monospace;
}}

.badge {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 3px 10px;
    border-radius: 999px;
    margin-bottom: 8px;
    border: 1px solid;
}}

.sec-title {{
    font-size: 1.5rem;
    font-weight: 800;
    color: {C['text']};
    margin: 4px 0 4px;
    line-height: 1.2;
    animation: fadeUp 0.4s ease both;
}}
.sec-sub {{
    font-size: 0.85rem;
    color: {C['text_sub']};
    margin-bottom: 22px;
    animation: fadeUp 0.4s 0.1s ease both;
}}

.info-box {{
    background: {C['accent']}15;
    border: 1px solid {C['accent']}40;
    border-radius: 10px;
    padding: 12px 16px;
    font-size: 0.83rem;
    color: {C['accent']};
    margin-bottom: 18px;
    animation: fadeIn 0.5s ease both;
}}

.divider {{
    border: none;
    border-top: 1px solid {C['border']};
    margin: 24px 0;
}}

.graph-card {{
    background: {C['surface']};
    border: 1px solid {C['border']};
    border-radius: 14px;
    padding: 16px;
    animation: fadeUp 0.5s ease both;
    transition: border-color 0.25s, box-shadow 0.25s;
}}
.graph-card:hover {{
    border-color: {C['accent']}55;
    box-shadow: 0 0 30px {C['accent']}0D;
}}
.graph-label {{
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: {C['text_sub']};
    margin-bottom: 10px;
}}

.sb-logo {{
    padding: 28px 20px 16px;
    border-bottom: 1px solid {C['border']};
    margin-bottom: 8px;
}}
.sb-logo-title {{ font-size: 1rem; font-weight: 800; color: {C['text']}; margin-top: 8px; line-height: 1.2; }}
.sb-logo-sub   {{ font-size: 0.72rem; color: {C['text_sub']}; margin-top: 3px; }}
.sb-section    {{ font-size: 0.65rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: {C['text_dim']}; padding: 14px 20px 6px; }}
.sb-divider    {{ border: none; border-top: 1px solid {C['border']}; margin: 10px 16px; }}
</style>
""", unsafe_allow_html=True)

def badge(txt, color):
    st.markdown(
        f'<div class="badge" style="color:{color}; border-color:{color}44; background:{color}11;">{txt}</div>',
        unsafe_allow_html=True
    )

def sec_title(t, sub=""):
    st.markdown(f'<div class="sec-title">{t}</div>', unsafe_allow_html=True)
    if sub: st.markdown(f'<div class="sec-sub">{sub}</div>', unsafe_allow_html=True)

def info(txt):
    st.markdown(f'<div class="info-box">💡 {txt}</div>', unsafe_allow_html=True)

def kpi_html(items):
    html = '<div class="kpi-grid">'
    for icon, val, label, formula, color, delay in items:
        html += f'''
        <div class="kpi anim-delay-{delay}" style="--kpi-color:{color};">
            <div class="kpi-icon">{icon}</div>
            <div class="kpi-value">{val}</div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-formula">{formula}</div>
        </div>'''
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

def setup_ax(ax, xlabel="", ylabel="", title=""):
    ax.set_facecolor(C["surface2"])
    for sp in ["top","right"]: ax.spines[sp].set_visible(False)
    for sp in ["left","bottom"]: ax.spines[sp].set_color(C["border"])
    ax.tick_params(colors=C["text_sub"], labelsize=8)
    ax.yaxis.grid(True, color=C["border"], linewidth=0.7, linestyle="--")
    ax.set_axisbelow(True)
    if xlabel: ax.set_xlabel(xlabel, fontsize=8, color=C["text_sub"])
    if ylabel: ax.set_ylabel(ylabel, fontsize=8, color=C["text_sub"])
    if title:  ax.set_title(title, fontsize=9.5, fontweight="bold", color=C["text"], pad=10)

def render(fig, label=""):
    if label:
        st.markdown(f'<div class="graph-label">{label}</div>', unsafe_allow_html=True)
    fig.patch.set_facecolor(C["surface"])
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

@st.cache_data
def generar_datos(n, seed=42):
    np.random.seed(seed)
    return pd.DataFrame({
        "Carrera": np.random.choice(
            ["Ing. Sistemas","Contabilidad","Derecho","Medicina","Economía"],
            size=n, p=[0.30,0.25,0.20,0.15,0.10]),
        "Estado_Aprobacion": np.random.choice(
            ["Aprobado","Reprobado","En curso"],
            size=n, p=[0.60,0.25,0.15]),
        "Materias_Aprobadas": np.random.choice(range(1,11), size=n),
        "Edad": np.random.randint(17, 36, size=n),
    })

with st.sidebar:
    st.markdown(f"""
    <div class="sb-logo">
        <div class="sb-logo-icon">📊</div>
        <div class="sb-logo-title">Estadística<br>Descriptiva</div>
        <div class="sb-logo-sub">Guía de Laboratorio · Python</div>
    </div>
    <div class="sb-section">Navegación</div>
    """, unsafe_allow_html=True)

    fase = st.radio("", [
        "📁  Fase 1 — Datos",
        "🔤  Fase 2 — Cualitativas",
        "🔢  Fase 3 — Discretas",
        "📐  Fase 4 — Sturges",
        "📈  Fase 5 — Gráficos",
    ], label_visibility="collapsed")

    st.markdown(f'<hr class="sb-divider"><div class="sb-section">Fuente de datos</div>', unsafe_allow_html=True)
    archivo = st.file_uploader("Subir CSV", type=["csv"], label_visibility="collapsed")
    n_demo  = st.slider("Estudiantes (demo)", 50, 500, 120, 10)
    st.markdown(f'<hr class="sb-divider">', unsafe_allow_html=True)

if archivo:
    df = pd.read_csv(archivo)
    fuente_txt = f"CSV cargado · {len(df)} registros"
else:
    df = generar_datos(n_demo)
    fuente_txt = f"Datos demo · {n_demo} estudiantes"

freq_carrera     = df["Carrera"].value_counts()
freq_rel_carrera = df["Carrera"].value_counts(normalize=True).round(4) * 100
freq_estado      = df["Estado_Aprobacion"].value_counts()
freq_rel_estado  = df["Estado_Aprobacion"].value_counts(normalize=True).round(4) * 100
freq_materias    = df["Materias_Aprobadas"].value_counts().sort_index()
freq_rel_mat     = (freq_materias / len(df) * 100).round(2)
freq_acum_mat    = freq_materias.cumsum()
freq_rel_acum_mat= freq_rel_mat.cumsum().round(2)

datos    = df["Edad"]
n_datos  = len(datos)
k        = int(np.ceil(1 + np.log2(n_datos)))
rango    = int(datos.max() - datos.min())
amplitud = int(np.ceil(rango / k))
lim_inf  = int(datos.min())
bins     = [lim_inf + i * amplitud for i in range(k + 1)]

df_w = df.copy()
df_w["Clase_Edad"] = pd.cut(df_w["Edad"], bins=bins, right=False, include_lowest=True)
bins_intervals = df_w["Clase_Edad"].cat.categories

ta = df_w.groupby("Clase_Edad", observed=False).agg(fi=("Edad","count")).reset_index()
ta["Marca_Clase"] = ta["Clase_Edad"].apply(lambda x: round((x.left+x.right)/2, 1))
ta["hi (%)"]      = (ta["fi"] / n_datos * 100).round(2)
ta["Fi"]          = ta["fi"].cumsum()
ta["Hi (%)"]      = ta["hi (%)"].cumsum().round(2)

marcas = ta["Marca_Clase"].values
fi_arr = ta["fi"].values
Fi_arr = ta["Fi"].values

st.markdown(f"""
<div class="anim-fadeup" style="display:flex; align-items:center; gap:14px; margin-bottom:28px;">
    <div style="font-size:2.4rem;">📊</div>
    <div>
        <div style="font-size:1.55rem; font-weight:800; color:{C['text']}; line-height:1.15;">
            Guía de Laboratorio
        </div>
        <div style="font-size:0.8rem; color:{C['text_sub']}; margin-top:3px;">
            Estadística Descriptiva &nbsp;·&nbsp; {fuente_txt}
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

if "Fase 1" in fase:
    badge("📁  Fase 1", C["accent"])
    sec_title("Preparación e Ingesta de Datos", "Carga tu CSV o explora los datos de demostración generados automáticamente")

    aprobados = int((df["Estado_Aprobacion"]=="Aprobado").sum())
    kpi_html([
        ("👥", len(df),                           "Total estudiantes",   "n registros",          C["accent"],  1),
        ("✅", f"{round(aprobados/len(df)*100,1)}%","Tasa aprobación",  f"{aprobados} aprobados",C["accent2"], 2),
        ("📅", round(df["Edad"].mean(),1),        "Edad promedio",      "años",                  C["accent5"], 3),
        ("📚", round(df["Materias_Aprobadas"].mean(),1),"Materias prom.","aprobadas",            C["accent4"], 4),
        ("🎓", df["Carrera"].nunique(),           "Carreras",           "categorías",            C["accent3"], 5),
    ])

    info("Puedes subir tu propio CSV desde el panel lateral. Columnas requeridas: <strong>Carrera, Estado_Aprobacion, Materias_Aprobadas, Edad</strong>.")

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f'<div style="font-size:0.75rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.06em; text-transform:uppercase; margin-bottom:12px;">Vista previa del dataset · primeras 10 filas</div>', unsafe_allow_html=True)
    st.dataframe(df.head(10), use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f'<div style="font-size:0.75rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.06em; text-transform:uppercase; margin-bottom:10px;">Tipos de datos</div>', unsafe_allow_html=True)
        st.dataframe(df.dtypes.rename("Tipo").reset_index().rename(columns={"index":"Columna"}), use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)
    with col_b:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f'<div style="font-size:0.75rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.06em; text-transform:uppercase; margin-bottom:10px;">Estadísticas rápidas</div>', unsafe_allow_html=True)
        st.dataframe(df.describe().round(2), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

elif "Fase 2" in fase:
    badge("🔤  Fase 2", C["accent2"])
    sec_title("Variables Cualitativas (Nominales)", "Método de conteo — frecuencias absolutas y relativas por categoría")

    info("Las variables cualitativas se analizan contando cuántas veces aparece cada categoría. Usamos <strong>value_counts()</strong> de pandas.")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f'<div style="font-size:0.75rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.06em; text-transform:uppercase; margin-bottom:12px;">📚 Carrera</div>', unsafe_allow_html=True)
        tabla_c = pd.DataFrame({"fi": freq_carrera, "hi (%)": freq_rel_carrera.round(2)})
        st.dataframe(tabla_c.style.bar(subset=["fi"], color=C["accent"]+"44").format({"hi (%)":"{:.2f}%"}), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    with col_b:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f'<div style="font-size:0.75rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.06em; text-transform:uppercase; margin-bottom:12px;">✅ Estado de Aprobación</div>', unsafe_allow_html=True)
        tabla_e = pd.DataFrame({"fi": freq_estado, "hi (%)": freq_rel_estado.round(2)})
        st.dataframe(tabla_e.style.bar(subset=["fi"], color=C["accent2"]+"44").format({"hi (%)":"{:.2f}%"}), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f'<div style="font-size:0.75rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.06em; text-transform:uppercase; margin-bottom:12px;">Distribución visual — Carrera</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(9, 3.2))
    cats = freq_carrera.index.tolist()[::-1]
    vals = freq_carrera.values[::-1]
    bars = ax.barh(cats, vals, color=PALETA[:len(cats)], height=0.5, edgecolor="none")
    for i, (bar, v) in enumerate(zip(bars, vals)):
        ax.text(v + 0.3, bar.get_y()+bar.get_height()/2,
                f"{int(v)}", va="center", fontsize=9, fontweight="700", color=C["text"])
    setup_ax(ax, xlabel="Frecuencia Absoluta (fi)")
    ax.xaxis.grid(True, color=C["border"], linewidth=0.7, linestyle="--")
    ax.yaxis.grid(False)
    ax.set_xlim(0, max(vals)*1.15)
    render(fig)
    st.markdown('</div>', unsafe_allow_html=True)

elif "Fase 3" in fase:
    badge("🔢  Fase 3", C["accent5"])
    sec_title("Variables Cuantitativas Discretas", "Tabla completa de frecuencias — N° de Materias Aprobadas")

    info("Cuando la variable toma pocos valores distintos (enteros contables), aplicamos la lógica de <strong>acumulación</strong> para calcular fi, hi, Fi y Hi.")

    tabla_m = pd.DataFrame({
        "fi": freq_materias,
        "hi (%)": freq_rel_mat,
        "Fi": freq_acum_mat,
        "Hi (%)": freq_rel_acum_mat,
    })

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f'<div style="font-size:0.75rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.06em; text-transform:uppercase; margin-bottom:12px;">Tabla de frecuencias — Materias Aprobadas</div>', unsafe_allow_html=True)
    st.dataframe(
        tabla_m.style \
            .bar(subset=["fi"],  color=C["accent5"]+"44") \
            .bar(subset=["Fi"],  color=C["accent"]+"33") \
            .format({"hi (%)": "{:.2f}%", "Hi (%)": "{:.2f}%"}),
        use_container_width=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f'<div style="font-size:0.75rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.06em; text-transform:uppercase; margin-bottom:12px;">Gráfico de Bastón — Materias Aprobadas</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(9, 3.5))
    x_v = freq_materias.index; y_v = freq_materias.values
    ax.vlines(x_v, 0, y_v, color=C["accent5"], linewidth=3, zorder=2)
    ax.plot(x_v, y_v, "o", color=C["accent5"], markersize=11, zorder=3,
            markerfacecolor=C["surface2"], markeredgewidth=2.8)
    for xi, yi in zip(x_v, y_v):
        ax.text(xi, yi+0.25, str(yi), ha="center", fontsize=8, fontweight="700", color=C["text"])
    setup_ax(ax, xlabel="N° Materias Aprobadas", ylabel="fi")
    ax.set_xticks(x_v)
    render(fig)
    st.markdown('</div>', unsafe_allow_html=True)

elif "Fase 4" in fase:
    badge("📐  Fase 4", C["accent3"])
    sec_title("Datos Agrupados — Regla de Sturges", "Variable cuantitativa continua: Edad")

    info("La <strong>Regla de Sturges</strong> determina el número óptimo de clases para datos continuos: <strong>k = 1 + log₂(n)</strong>")

    kpi_html([
        ("📦", n_datos,   "n — Total datos",  "registros",    C["accent"],  1),
        ("🔢", k,         "k — Clases",        "1 + log₂(n)", C["accent3"], 2),
        ("↔️", rango,     "Rango",             "máx − mín",   C["accent5"], 3),
        ("📏", amplitud,  "Amplitud (c)",      "⌈Rango / k⌉", C["accent2"], 4),
        ("📍", lim_inf,   "Límite inferior",   "mín edad",    C["accent4"], 5),
    ])

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f'<div style="font-size:0.75rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.06em; text-transform:uppercase; margin-bottom:12px;">Tabla de frecuencias agrupadas — Edad</div>', unsafe_allow_html=True)
    ta_show = ta.copy()
    ta_show["Clase_Edad"] = ta_show["Clase_Edad"].astype(str)
    st.dataframe(
        ta_show.style \
            .bar(subset=["fi"], color=C["accent3"]+"44") \
            .bar(subset=["Fi"], color=C["accent"]+"33") \
            .format({"hi (%)": "{:.2f}%", "Hi (%)": "{:.2f}%"}),
        use_container_width=True, hide_index=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

elif "Fase 5" in fase:
    badge("📈  Fase 5", C["accent4"])
    sec_title("Visualización de Datos", "Los 6 gráficos del laboratorio")

    st.markdown(f'<div style="font-size:0.72rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.08em; text-transform:uppercase; margin:0 0 12px;">Fila 1 — Cualitativas y Discretas</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown('<div class="graph-card anim-delay-1">', unsafe_allow_html=True)
        st.markdown(f'<div class="graph-label">Barras · Carrera</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(4.5, 3.6))
        cats = freq_carrera.index.tolist()
        b = ax.bar(cats, freq_carrera.values, color=PALETA, edgecolor="none", width=0.6)
        for bar in b:
            h = bar.get_height()
            ax.text(bar.get_x()+bar.get_width()/2, h+0.2, str(int(h)),
                    ha="center", va="bottom", fontsize=8, fontweight="700", color=C["text"])
        setup_ax(ax, ylabel="fi")
        ax.set_xticklabels(cats, rotation=30, ha="right", fontsize=7, color=C["text_sub"])
        render(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="graph-card anim-delay-2">', unsafe_allow_html=True)
        st.markdown(f'<div class="graph-label">Bastón · Materias Aprobadas</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(4.5, 3.6))
        x_v = freq_materias.index; y_v = freq_materias.values
        ax.vlines(x_v, 0, y_v, color=C["accent4"], linewidth=2.8)
        ax.plot(x_v, y_v, "o", color=C["accent4"], markersize=10,
                markerfacecolor=C["surface2"], markeredgewidth=2.5, zorder=5)
        setup_ax(ax, xlabel="N° Materias", ylabel="fi")
        ax.set_xticks(x_v)
        render(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    with c3:
        st.markdown('<div class="graph-card anim-delay-3">', unsafe_allow_html=True)
        st.markdown(f'<div class="graph-label">Histograma + Polígono · Edad</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(4.5, 3.6))
        ax.bar(marcas, fi_arr, width=amplitud*0.9, color=C["accent5"],
               alpha=0.85, edgecolor=C["surface"], linewidth=1.2, label="Histograma")
        mx = np.concatenate([[marcas[0]-amplitud], marcas, [marcas[-1]+amplitud]])
        fx = np.concatenate([[0], fi_arr, [0]])
        ax.plot(mx, fx, "o-", color=C["accent3"], lw=2, ms=5,
                markerfacecolor=C["surface2"], markeredgewidth=2, label="Polígono", zorder=5)
        setup_ax(ax, xlabel="Edad (Marca de Clase)", ylabel="fi")
        ax.legend(fontsize=7, framealpha=0.3, labelcolor=C["text"])
        render(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(f'<hr class="divider">', unsafe_allow_html=True)

    st.markdown(f'<div style="font-size:0.72rem; font-weight:700; color:{C["text_sub"]}; letter-spacing:.08em; text-transform:uppercase; margin:0 0 12px;">Fila 2 — Acumuladas y Distribución</div>', unsafe_allow_html=True)
    c4, c5, c6 = st.columns(3)

    with c4:
        st.markdown('<div class="graph-card anim-delay-1">', unsafe_allow_html=True)
        st.markdown(f'<div class="graph-label">Ojiva · Fi Acumulada — Edad</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(4.5, 3.6))
        lim_s     = [float(iv.right) for iv in bins_intervals]
        lim_s_ext = [float(bins_intervals[0].left)] + lim_s
        Fi_ext    = np.concatenate([[0], Fi_arr])
        ax.fill_between(lim_s_ext, Fi_ext, alpha=0.18, color=C["accent"])
        ax.plot(lim_s_ext, Fi_ext, "o-", color=C["accent"], lw=2.2, ms=7,
                markerfacecolor=C["surface2"], markeredgewidth=2.5, zorder=5)
        setup_ax(ax, xlabel="Límite superior", ylabel="Fi")
        render(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    with c5:
        st.markdown('<div class="graph-card anim-delay-2">', unsafe_allow_html=True)
        st.markdown(f'<div class="graph-label">Torta · Frec. Relativa — Carrera</div>', unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(4.5, 3.6))
        wedges, texts, autotexts = ax.pie(
            freq_rel_carrera.values,
            labels=freq_rel_carrera.index.tolist(),
            autopct="%1.1f%%",
            colors=PALETA,
            startangle=140,
            pctdistance=0.75,
            wedgeprops={"edgecolor": C["surface"], "linewidth": 2},
        )
        for t in texts:     t.set_fontsize(7);  t.set_color(C["text"])
        for a in autotexts: a.set_fontsize(7);  a.set_weight("bold"); a.set_color(C["bg"])
        fig.patch.set_facecolor(C["surface"])
        plt.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    with c6:
        st.markdown('<div class="graph-card anim-delay-3">', unsafe_allow_html=True)
        st.markdown(f'<div class="graph-label">Barras Apiladas · Estado por Carrera</div>', unsafe_allow_html=True)
        
        df_df = df.groupby(["Carrera", "Estado_Aprobacion"]).size().unstack(fill_value=0)
        carreras_ordenadas = freq_carrera.index.tolist()
        df_df = df_df.reindex(carreras_ordenadas)
        
        fig, ax = plt.subplots(figsize=(4.5, 3.6))
        bottom = np.zeros(len(df_df))
        
        for estado, color in COLORES_ESTADO.items():
            if estado in df_df.columns:
                vals = df_df[estado].values
                ax.bar(df_df.index, vals, bottom=bottom, label=estado, color=color, width=0.55, edgecolor="none")
                bottom += vals
                
        setup_ax(ax, ylabel="Estudiantes")
        ax.set_xticklabels(df_df.index, rotation=30, ha="right", fontsize=7, color=C["text_sub"])
        ax.legend(fontsize=7, framealpha=0.3, labelcolor=C["text"])
        render(fig)
        st.markdown('</div>', unsafe_allow_html=True)