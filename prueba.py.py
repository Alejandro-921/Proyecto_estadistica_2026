# =============================================================================
#  GUÍA DE LABORATORIO — ESTADÍSTICA DESCRIPTIVA
#  Instalación: pip install streamlit pandas numpy matplotlib
#  Ejecución:   streamlit run app.py
# =============================================================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ─────────────────────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Estadística Descriptiva · Lab",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# PALETA
# ─────────────────────────────────────────────────────────────────────────────
AZUL      = "#2563EB"
AZUL_SOFT = "#EFF6FF"
VERDE     = "#059669"
VERDE_SOFT= "#ECFDF5"
AMBAR     = "#D97706"
AMBAR_SOFT= "#FFFBEB"
ROJO      = "#DC2626"
ROJO_SOFT = "#FEF2F2"
VIOLETA   = "#7C3AED"
GRIS_BG   = "#F8FAFC"
GRIS_BORDE= "#E2E8F0"
TEXTO     = "#1E293B"
TEXTO_SUB = "#64748B"

PALETA_GRAFICOS = ["#2563EB", "#059669", "#D97706", "#DC2626", "#7C3AED"]
COLORES_ESTADO  = {"Aprobado": "#059669", "Reprobado": "#DC2626", "En curso": "#D97706"}

# ─────────────────────────────────────────────────────────────────────────────
# CSS GLOBAL
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: {TEXTO};
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background: #1E293B !important;
    border-right: none;
}}
section[data-testid="stSidebar"] * {{
    color: #CBD5E1 !important;
}}
section[data-testid="stSidebar"] .stRadio label {{
    font-size: 0.9rem !important;
    padding: 6px 0 !important;
}}

/* Fondo principal */
.main .block-container {{
    background: {GRIS_BG};
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}}

/* Tarjeta */
.card {{
    background: white;
    border: 1px solid {GRIS_BORDE};
    border-radius: 14px;
    padding: 24px 28px;
    margin-bottom: 20px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06), 0 4px 16px rgba(0,0,0,0.04);
}}

/* Badge de fase */
.fase-badge {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 10px;
}}
.badge-azul  {{ background:{AZUL_SOFT};  color:{AZUL};  }}
.badge-verde {{ background:{VERDE_SOFT}; color:{VERDE}; }}
.badge-ambar {{ background:{AMBAR_SOFT}; color:{AMBAR}; }}
.badge-rojo  {{ background:{ROJO_SOFT};  color:{ROJO};  }}
.badge-viol  {{ background:#F5F3FF;       color:{VIOLETA}; }}

/* Título de sección */
.sec-title {{
    font-size: 1.45rem;
    font-weight: 800;
    color: {TEXTO};
    margin: 0 0 4px 0;
    line-height: 1.2;
}}
.sec-sub {{
    font-size: 0.88rem;
    color: {TEXTO_SUB};
    margin-bottom: 20px;
}}

/* KPI card */
.kpi-wrap {{
    display: flex;
    gap: 14px;
    flex-wrap: wrap;
    margin-bottom: 20px;
}}
.kpi {{
    flex: 1;
    min-width: 130px;
    background: white;
    border: 1px solid {GRIS_BORDE};
    border-radius: 12px;
    padding: 16px 18px;
    text-align: center;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}}
.kpi-value {{
    font-size: 1.9rem;
    font-weight: 800;
    color: {AZUL};
    font-family: 'JetBrains Mono', monospace;
    line-height: 1;
}}
.kpi-label {{
    font-size: 0.75rem;
    color: {TEXTO_SUB};
    margin-top: 6px;
    font-weight: 500;
}}
.kpi-formula {{
    font-size: 0.68rem;
    color: #94A3B8;
    margin-top: 3px;
    font-family: 'JetBrains Mono', monospace;
}}

/* Info box */
.info-box {{
    background: {AZUL_SOFT};
    border-left: 4px solid {AZUL};
    border-radius: 0 8px 8px 0;
    padding: 12px 16px;
    font-size: 0.85rem;
    color: {AZUL};
    margin-bottom: 16px;
}}

/* Code block personalizado */
.code-block {{
    background: #1E293B;
    color: #7DD3FC;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem;
    border-radius: 10px;
    padding: 16px 20px;
    line-height: 1.7;
    margin: 10px 0;
    overflow-x: auto;
}}
.code-comment {{ color: #475569; }}
.code-cmd     {{ color: #BAE6FD; }}

/* Step card (Fase 0) */
.step {{
    display: flex;
    gap: 14px;
    align-items: flex-start;
    margin-bottom: 18px;
}}
.step-num {{
    width: 32px; height: 32px;
    background: {AZUL};
    color: white;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-weight: 800; font-size: 0.9rem;
    flex-shrink: 0;
    margin-top: 2px;
}}
.step-content {{ flex: 1; }}
.step-title {{ font-weight: 700; font-size: 0.95rem; margin-bottom: 4px; }}
.step-desc  {{ font-size: 0.82rem; color: {TEXTO_SUB}; }}

/* Divider suave */
.soft-divider {{
    border: none;
    border-top: 1px solid {GRIS_BORDE};
    margin: 28px 0;
}}

/* Header logo */
.app-header {{
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 28px;
}}
.app-icon {{
    font-size: 2.4rem;
    line-height: 1;
}}
.app-title {{
    font-size: 1.6rem;
    font-weight: 800;
    color: {TEXTO};
    line-height: 1.15;
}}
.app-subtitle {{
    font-size: 0.82rem;
    color: {TEXTO_SUB};
    font-weight: 500;
}}

/* Ocultar footer Streamlit */
footer {{ visibility: hidden; }}
#MainMenu {{ visibility: hidden; }}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def card(content_fn, *args, **kwargs):
    st.markdown('<div class="card">', unsafe_allow_html=True)
    content_fn(*args, **kwargs)
    st.markdown('</div>', unsafe_allow_html=True)

def badge(texto, color="azul"):
    st.markdown(f'<div class="fase-badge badge-{color}">{texto}</div>', unsafe_allow_html=True)

def sec_title(titulo, subtitulo=""):
    st.markdown(f'<p class="sec-title">{titulo}</p>', unsafe_allow_html=True)
    if subtitulo:
        st.markdown(f'<p class="sec-sub">{subtitulo}</p>', unsafe_allow_html=True)

def info(texto):
    st.markdown(f'<div class="info-box">💡 {texto}</div>', unsafe_allow_html=True)

def kpis(items):
    html = '<div class="kpi-wrap">'
    for val, label, formula in items:
        html += f'''<div class="kpi">
            <div class="kpi-value">{val}</div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-formula">{formula}</div>
        </div>'''
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

def fig_style(ax, title="", xlabel="", ylabel=""):
    ax.set_facecolor("#FAFBFC")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(GRIS_BORDE)
    ax.spines["bottom"].set_color(GRIS_BORDE)
    ax.tick_params(colors=TEXTO_SUB, labelsize=8)
    ax.yaxis.grid(True, color=GRIS_BORDE, linewidth=0.8)
    ax.set_axisbelow(True)
    if title:   ax.set_title(title, fontsize=10, fontweight="bold", color=TEXTO, pad=10)
    if xlabel:  ax.set_xlabel(xlabel, fontsize=8, color=TEXTO_SUB)
    if ylabel:  ax.set_ylabel(ylabel, fontsize=8, color=TEXTO_SUB)

def render_fig(fig):
    fig.patch.set_facecolor("white")
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# ─────────────────────────────────────────────────────────────────────────────
# DATOS
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data
def generar_datos(n, seed=42):
    np.random.seed(seed)
    return pd.DataFrame({
        "Carrera": np.random.choice(
            ["Ing. Sistemas", "Contabilidad", "Derecho", "Medicina", "Economía"],
            size=n, p=[0.30, 0.25, 0.20, 0.15, 0.10]
        ),
        "Estado_Aprobacion": np.random.choice(
            ["Aprobado", "Reprobado", "En curso"],
            size=n, p=[0.60, 0.25, 0.15]
        ),
        "Materias_Aprobadas": np.random.choice(range(1, 11), size=n),
        "Edad": np.random.randint(17, 36, size=n),
    })


# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding: 20px 4px 10px; text-align:center;">
        <div style="font-size:2.2rem;">📊</div>
        <div style="font-size:1rem; font-weight:800; color:white; margin-top:6px;">
            Estadística<br>Descriptiva
        </div>
        <div style="font-size:0.72rem; color:#94A3B8; margin-top:4px;">
            Guía de Laboratorio · Python
        </div>
    </div>
    <hr style="border-color:#334155; margin:14px 0 20px;">
    """, unsafe_allow_html=True)

    fase = st.radio(
        "Navegar a:",
        [
            "⚙️  Fase 0 — Configuración",
            "📁  Fase 1 — Datos",
            "🔤  Fase 2 — Cualitativas",
            "🔢  Fase 3 — Discretas",
            "📐  Fase 4 — Sturges",
            "📈  Fase 5 — Gráficos",
        ],
        label_visibility="collapsed",
    )

    st.markdown("<hr style='border-color:#334155; margin:20px 0 14px;'>", unsafe_allow_html=True)

    # Controles globales
    st.markdown("<div style='font-size:0.75rem; color:#94A3B8; font-weight:700; letter-spacing:.06em; text-transform:uppercase; margin-bottom:8px;'>Datos de prueba</div>", unsafe_allow_html=True)
    archivo = st.file_uploader("Subir CSV", type=["csv"], label_visibility="collapsed")
    n_demo  = st.slider("N° estudiantes (demo)", 50, 500, 120, 10)

    st.markdown("<div style='font-size:0.75rem; color:#94A3B8; font-weight:700; letter-spacing:.06em; text-transform:uppercase; margin:16px 0 8px;'>Apariencia gráficos</div>", unsafe_allow_html=True)
    tema_oscuro = st.toggle("Gráficos oscuros", value=False)


# ─────────────────────────────────────────────────────────────────────────────
# CARGAR DATOS
# ─────────────────────────────────────────────────────────────────────────────
if archivo:
    df = pd.read_csv(archivo)
    fuente = f"CSV cargado · {len(df)} registros"
else:
    df = generar_datos(n_demo)
    fuente = f"Datos demo · {n_demo} estudiantes"

# Ajuste tema gráficos
if tema_oscuro:
    plt.style.use("dark_background")
    BG_FIG = "#1E293B"; BG_AX = "#0F172A"; COLOR_GRID = "#334155"
    TEXTO_G = "white"; TEXTO_SUB_G = "#94A3B8"
else:
    plt.style.use("default")
    BG_FIG = "white"; BG_AX = "#FAFBFC"; COLOR_GRID = GRIS_BORDE
    TEXTO_G = TEXTO; TEXTO_SUB_G = TEXTO_SUB

def fig_style(ax, title="", xlabel="", ylabel=""):
    ax.set_facecolor(BG_AX)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(COLOR_GRID)
    ax.spines["bottom"].set_color(COLOR_GRID)
    ax.tick_params(colors=TEXTO_SUB_G, labelsize=8)
    ax.yaxis.grid(True, color=COLOR_GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    if title:  ax.set_title(title, fontsize=10, fontweight="bold", color=TEXTO_G, pad=10)
    if xlabel: ax.set_xlabel(xlabel, fontsize=8, color=TEXTO_SUB_G)
    if ylabel: ax.set_ylabel(ylabel, fontsize=8, color=TEXTO_SUB_G)


# ─────────────────────────────────────────────────────────────────────────────
# CÁLCULOS GLOBALES (necesarios en varias fases)
# ─────────────────────────────────────────────────────────────────────────────
freq_carrera     = df["Carrera"].value_counts()
freq_rel_carrera = df["Carrera"].value_counts(normalize=True).round(4) * 100
freq_estado      = df["Estado_Aprobacion"].value_counts()
freq_rel_estado  = df["Estado_Aprobacion"].value_counts(normalize=True).round(4) * 100
freq_materias    = df["Materias_Aprobadas"].value_counts().sort_index()

datos    = df["Edad"]
n_datos  = len(datos)
k        = int(np.ceil(1 + np.log2(n_datos)))
rango    = int(datos.max() - datos.min())
amplitud = int(np.ceil(rango / k))
lim_inf  = int(datos.min())
bins     = [lim_inf + i * amplitud for i in range(k + 1)]

df_work = df.copy()
df_work["Clase_Edad"] = pd.cut(df_work["Edad"], bins=bins, right=False, include_lowest=True)
bins_intervals = df_work["Clase_Edad"].cat.categories

tabla_agrupada = df_work.groupby("Clase_Edad", observed=False).agg(fi=("Edad","count")).reset_index()
tabla_agrupada["Marca_Clase"] = tabla_agrupada["Clase_Edad"].apply(lambda x: round((x.left+x.right)/2,1))
tabla_agrupada["hi (%)"] = (tabla_agrupada["fi"] / n_datos * 100).round(2)
tabla_agrupada["Fi"]     = tabla_agrupada["fi"].cumsum()
tabla_agrupada["Hi (%)"] = tabla_agrupada["hi (%)"].cumsum().round(2)

marcas = tabla_agrupada["Marca_Clase"].values
fi_arr = tabla_agrupada["fi"].values
Fi_arr = tabla_agrupada["Fi"].values


# ─────────────────────────────────────────────────────────────────────────────
# HEADER PRINCIPAL
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="app-header">
    <div class="app-icon">📊</div>
    <div>
        <div class="app-title">Guía de Laboratorio</div>
        <div class="app-subtitle">Estadística Descriptiva &nbsp;·&nbsp; Python + Streamlit &nbsp;·&nbsp; {fuente}</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
# FASE 0
# ═════════════════════════════════════════════════════════════════════════════
if "Fase 0" in fase:
    badge("⚙️ Fase 0", "azul")
    sec_title("Configuración del Entorno", "Prepara tu entorno de desarrollo antes de comenzar")

    st.markdown('<div class="card">', unsafe_allow_html=True)

    pasos = [
        ("1", "Crear el entorno virtual",
         "Aísla las dependencias del proyecto del resto del sistema.",
         "python -m venv venv"),
        ("2", "Activar el entorno",
         "Windows (PowerShell): <code>.\\venv\\Scripts\\Activate.ps1</code><br>Linux / macOS: <code>source venv/bin/activate</code>",
         None),
        ("3", "Instalar dependencias",
         "Instala las librerías necesarias dentro del entorno activo.",
         "pip install streamlit pandas numpy matplotlib"),
        ("4", "Ejecutar la aplicación",
         "Lanza el servidor local de Streamlit.",
         "streamlit run app.py"),
    ]

    for num, titulo, desc, cmd in pasos:
        st.markdown(f"""
        <div class="step">
            <div class="step-num">{num}</div>
            <div class="step-content">
                <div class="step-title">{titulo}</div>
                <div class="step-desc">{desc}</div>
                {"" if not cmd else f'<div class="code-block"><span class="code-cmd">{cmd}</span></div>'}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
    info("Una vez activo el entorno, verás el prefijo <strong>(venv)</strong> al inicio de tu terminal.")


# ═════════════════════════════════════════════════════════════════════════════
# FASE 1
# ═════════════════════════════════════════════════════════════════════════════
elif "Fase 1" in fase:
    badge("📁 Fase 1", "azul")
    sec_title("Preparación e Ingesta de Datos", "Carga tu CSV o explora los datos de demostración")

    # KPIs rápidos
    aprobados = int((df["Estado_Aprobacion"] == "Aprobado").sum())
    pct_apro  = round(aprobados / len(df) * 100, 1)
    edad_prom = round(df["Edad"].mean(), 1)
    mat_prom  = round(df["Materias_Aprobadas"].mean(), 1)

    kpis([
        (len(df),     "Total estudiantes", "n registros"),
        (len(df.columns), "Variables",     "columnas CSV"),
        (f"{pct_apro}%", "Tasa aprobación", f"{aprobados} aprobados"),
        (edad_prom,   "Edad promedio",     "años"),
        (mat_prom,    "Materias prom.",    "aprobadas"),
    ])

    info("Puedes subir tu propio CSV desde el panel lateral. Las columnas requeridas son: <strong>Carrera, Estado_Aprobacion, Materias_Aprobadas, Edad</strong>.")

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="step-title">Vista previa del dataset (primeras 10 filas)</p>', unsafe_allow_html=True)
    st.dataframe(
        df.head(10).style.set_properties(**{
            "font-size": "0.82rem",
        }),
        use_container_width=True,
        hide_index=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<p class="step-title">Tipos de datos</p>', unsafe_allow_html=True)
        st.dataframe(df.dtypes.rename("Tipo").reset_index().rename(columns={"index":"Columna"}),
                     use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)
    with col_b:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<p class="step-title">Estadísticas descriptivas rápidas</p>', unsafe_allow_html=True)
        st.dataframe(df.describe().round(2), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
# FASE 2
# ═════════════════════════════════════════════════════════════════════════════
elif "Fase 2" in fase:
    badge("🔤 Fase 2", "verde")
    sec_title("Variables Cualitativas (Nominales)", "Análisis de frecuencias por conteo y agregación")

    info("Para variables cualitativas usamos <strong>conteo</strong> — contamos cuántas veces aparece cada categoría.")

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<p class="step-title" style="margin-bottom:14px;">📚 Carrera</p>', unsafe_allow_html=True)
        tabla_c = pd.DataFrame({
            "fi": freq_carrera,
            "hi (%)": freq_rel_carrera.round(2),
        })
        st.dataframe(tabla_c.style.bar(subset=["fi"], color="#BFDBFE")
                     .format({"hi (%)": "{:.2f}"}),
                     use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<p class="step-title" style="margin-bottom:14px;">✅ Estado de Aprobación</p>', unsafe_allow_html=True)
        tabla_e = pd.DataFrame({
            "fi": freq_estado,
            "hi (%)": freq_rel_estado.round(2),
        })
        st.dataframe(tabla_e.style.bar(subset=["fi"], color="#BBF7D0")
                     .format({"hi (%)": "{:.2f}"}),
                     use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Gráfico inline fase 2
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="step-title" style="margin-bottom:16px;">Visualización rápida — Distribución por Carrera</p>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(9, 3.5))
    fig.patch.set_facecolor(BG_FIG)
    cats = freq_carrera.index.tolist()
    bars = ax.barh(cats[::-1], freq_carrera.values[::-1],
                   color=PALETA_GRAFICOS, edgecolor="none", height=0.55)
    for bar in bars:
        w = bar.get_width()
        ax.text(w + 0.4, bar.get_y() + bar.get_height()/2,
                f"{int(w)}", va="center", fontsize=9, fontweight="600", color=TEXTO_G)
    fig_style(ax, xlabel="Frecuencia absoluta (fi)")
    ax.xaxis.grid(True, color=COLOR_GRID, linewidth=0.8)
    ax.yaxis.grid(False)
    render_fig(fig)
    st.markdown('</div>', unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
# FASE 3
# ═════════════════════════════════════════════════════════════════════════════
elif "Fase 3" in fase:
    badge("🔢 Fase 3", "ambar")
    sec_title("Variables Cuantitativas Discretas", "Tabla completa de frecuencias — Materias Aprobadas")

    info("Las variables discretas toman valores enteros contables. Calculamos fi, hi, Fi y Hi para análisis completo.")

    freq_rel    = (freq_materias / len(df) * 100).round(2)
    freq_acum   = freq_materias.cumsum()
    freq_r_acum = freq_rel.cumsum().round(2)

    tabla_m = pd.DataFrame({
        "fi  (Frec. Absoluta)":         freq_materias,
        "hi % (Frec. Relativa)":        freq_rel,
        "Fi  (Frec. Abs. Acumulada)":   freq_acum,
        "Hi % (Frec. Rel. Acumulada)":  freq_r_acum,
    })

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.dataframe(
        tabla_m.style
            .bar(subset=["fi  (Frec. Absoluta)"],        color="#FEF3C7")
            .bar(subset=["Fi  (Frec. Abs. Acumulada)"],  color="#DBEAFE")
            .format({
                "hi % (Frec. Relativa)":       "{:.2f}%",
                "Hi % (Frec. Rel. Acumulada)": "{:.2f}%",
            }),
        use_container_width=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # Miniatura gráfico bastón
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="step-title" style="margin-bottom:16px;">Gráfico de Bastón — Materias Aprobadas</p>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(9, 3.5))
    fig.patch.set_facecolor(BG_FIG)
    x_v = freq_materias.index; y_v = freq_materias.values
    ax.vlines(x_v, 0, y_v, color=AMBAR, linewidth=3, zorder=2)
    ax.plot(x_v, y_v, "o", color=AMBAR, markersize=10, zorder=3,
            markerfacecolor=BG_FIG, markeredgewidth=2.5)
    fig_style(ax, xlabel="N° Materias Aprobadas", ylabel="fi")
    ax.set_xticks(x_v)
    render_fig(fig)
    st.markdown('</div>', unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
# FASE 4
# ═════════════════════════════════════════════════════════════════════════════
elif "Fase 4" in fase:
    badge("📐 Fase 4", "rojo")
    sec_title("Datos Agrupados — Regla de Sturges", "Variable cuantitativa continua: Edad")

    info("La <strong>Regla de Sturges</strong> determina el número óptimo de clases para agrupar datos continuos: <strong>k = 1 + log₂(n)</strong>")

    kpis([
        (n_datos,    "n — Total datos",    "registros"),
        (k,          "k — Clases",         "1 + log₂(n)"),
        (rango,      "Rango",              "máx − mín"),
        (amplitud,   "Amplitud (c)",       "⌈Rango / k⌉"),
        (lim_inf,    "Límite inferior",    "mín edad"),
    ])

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<p class="step-title" style="margin-bottom:16px;">Tabla de Frecuencias Agrupadas</p>', unsafe_allow_html=True)
    tabla_show = tabla_agrupada.copy()
    tabla_show["Clase_Edad"] = tabla_show["Clase_Edad"].astype(str)
    st.dataframe(
        tabla_show.style
            .bar(subset=["fi"],    color="#FEE2E2")
            .bar(subset=["Fi"],    color="#DBEAFE")
            .format({"hi (%)": "{:.2f}%", "Hi (%)": "{:.2f}%"}),
        use_container_width=True, hide_index=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
# FASE 5
# ═════════════════════════════════════════════════════════════════════════════
elif "Fase 5" in fase:
    badge("📈 Fase 5", "viol")
    sec_title("Visualización de Datos", "Los 6 gráficos del laboratorio — Matplotlib")

    # ── Fila 1 ──────────────────────────────────────────────────────────────
    st.markdown("#### Fila 1 — Variables Cualitativas y Discretas")
    c1, c2, c3 = st.columns(3)

    # G1: Barras
    with c1:
        st.markdown('<div class="card" style="padding:16px;">', unsafe_allow_html=True)
        st.caption("📊 Gráfico de Barras · Carrera")
        fig, ax = plt.subplots(figsize=(4.5, 3.8))
        fig.patch.set_facecolor(BG_FIG)
        cats = freq_carrera.index.tolist()
        b = ax.bar(cats, freq_carrera.values,
                   color=PALETA_GRAFICOS, edgecolor="none", width=0.6)
        for bar in b:
            h = bar.get_height()
            ax.text(bar.get_x()+bar.get_width()/2, h+0.3, str(int(h)),
                    ha="center", va="bottom", fontsize=8, fontweight="700", color=TEXTO_G)
        fig_style(ax, ylabel="fi")
        ax.set_xticklabels(cats, rotation=30, ha="right", fontsize=7, color=TEXTO_SUB_G)
        render_fig(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    # G2: Bastón
    with c2:
        st.markdown('<div class="card" style="padding:16px;">', unsafe_allow_html=True)
        st.caption("📊 Gráfico de Bastón · Materias Aprobadas")
        fig, ax = plt.subplots(figsize=(4.5, 3.8))
        fig.patch.set_facecolor(BG_FIG)
        x_v = freq_materias.index; y_v = freq_materias.values
        ax.vlines(x_v, 0, y_v, color=VIOLETA, linewidth=2.5)
        ax.plot(x_v, y_v, "o", color=VIOLETA, markersize=9, zorder=5,
                markerfacecolor=BG_FIG, markeredgewidth=2.5)
        fig_style(ax, xlabel="N° Materias", ylabel="fi")
        ax.set_xticks(x_v)
        render_fig(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    # G3: Histograma + Polígono
    with c3:
        st.markdown('<div class="card" style="padding:16px;">', unsafe_allow_html=True)
        st.caption("📊 Histograma + Polígono · Edad")
        fig, ax = plt.subplots(figsize=(4.5, 3.8))
        fig.patch.set_facecolor(BG_FIG)
        ax.bar(marcas, fi_arr, width=amplitud*0.92,
               color=AMBAR, alpha=0.85, edgecolor=BG_FIG, linewidth=1.2, label="Histograma")
        mx = np.concatenate([[marcas[0]-amplitud], marcas, [marcas[-1]+amplitud]])
        fx = np.concatenate([[0], fi_arr, [0]])
        ax.plot(mx, fx, "o-", color=ROJO, linewidth=2, markersize=5,
                markerfacecolor=BG_FIG, markeredgewidth=2, label="Polígono", zorder=5)
        fig_style(ax, xlabel="Edad (Marca de Clase)", ylabel="fi")
        ax.legend(fontsize=7, framealpha=0.8)
        render_fig(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)

    # ── Fila 2 ──────────────────────────────────────────────────────────────
    st.markdown("#### Fila 2 — Frecuencias Acumuladas y Distribución")
    c4, c5, c6 = st.columns(3)

    # G4: Ojiva
    with c4:
        st.markdown('<div class="card" style="padding:16px;">', unsafe_allow_html=True)
        st.caption("📊 Ojiva · Frecuencia Acumulada — Edad")
        fig, ax = plt.subplots(figsize=(4.5, 3.8))
        fig.patch.set_facecolor(BG_FIG)
        lim_s     = [float(iv.right) for iv in bins_intervals]
        lim_s_ext = [float(bins_intervals[0].left)] + lim_s
        Fi_ext    = np.concatenate([[0], Fi_arr])
        ax.fill_between(lim_s_ext, Fi_ext, alpha=0.12, color=AZUL)
        ax.plot(lim_s_ext, Fi_ext, "o-", color=AZUL, linewidth=2.2,
                markersize=7, markerfacecolor=BG_FIG, markeredgewidth=2.5, zorder=5)
        fig_style(ax, xlabel="Límite superior", ylabel="Fi acumulada")
        render_fig(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    # G5: Torta
    with c5:
        st.markdown('<div class="card" style="padding:16px;">', unsafe_allow_html=True)
        st.caption("📊 Gráfico de Torta · Carrera")
        fig, ax = plt.subplots(figsize=(4.5, 3.8))
        fig.patch.set_facecolor(BG_FIG)
        wedges, texts, autotexts = ax.pie(
            freq_rel_carrera.values,
            labels=freq_rel_carrera.index.tolist(),
            autopct="%1.1f%%",
            colors=PALETA_GRAFICOS,
            startangle=140,
            pctdistance=0.75,
            wedgeprops={"edgecolor": BG_FIG, "linewidth": 2},
        )
        for t in texts:     t.set_fontsize(7); t.set_color(TEXTO_G)
        for a in autotexts: a.set_fontsize(7); a.set_fontweight("bold"); a.set_color("white")
        render_fig(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    # G6: Barras apiladas
    with c6:
        st.markdown('<div class="card" style="padding:16px;">', unsafe_allow_html=True)
        st.caption("📊 Barras Apiladas · Estado por Carrera")
        fig, ax = plt.subplots(figsize=(4.5, 3.8))
        fig.patch.set_facecolor(BG_FIG)
        tc     = pd.crosstab(df["Carrera"], df["Estado_Aprobacion"])
        tc_pct = tc.div(tc.sum(axis=1), axis=0) * 100
        bottom = np.zeros(len(tc_pct))
        for col in tc_pct.columns:
            ax.bar(tc_pct.index, tc_pct[col], bottom=bottom,
                   label=col, color=COLORES_ESTADO.get(col, "gray"),
                   edgecolor=BG_FIG, linewidth=1)
            bottom += tc_pct[col].values
        fig_style(ax, ylabel="%")
        ax.set_xticklabels(tc_pct.index, rotation=30, ha="right", fontsize=7, color=TEXTO_SUB_G)
        ax.legend(fontsize=7, framealpha=0.8,
                  handles=[mpatches.Patch(color=v, label=k) for k,v in COLORES_ESTADO.items()])
        render_fig(fig)
        st.markdown('</div>', unsafe_allow_html=True)

    # Banner final
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, {AZUL} 0%, {VIOLETA} 100%);
                border-radius: 14px; padding: 24px 28px; text-align:center; margin-top:10px;">
        <div style="font-size:1.5rem; margin-bottom:6px;">🎉</div>
        <div style="font-size:1.1rem; font-weight:800; color:white;">¡Laboratorio completado!</div>
        <div style="font-size:0.82rem; color:rgba(255,255,255,0.75); margin-top:4px;">
            Estadística Descriptiva · Python + Streamlit
        </div>
    </div>
    """, unsafe_allow_html=True)