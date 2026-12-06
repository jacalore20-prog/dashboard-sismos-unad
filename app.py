from pathlib import Path
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Dashboard - Significant Earthquakes 1965–2016",
    layout="wide"
)

st.title("Análisis de Eventos Sísmicos Significativos (1965–2016)")
st.markdown(
    "**Dataset:** *Significant Earthquakes, 1965–2016* (Fuente: USGS – Servicio Geológico de Estados Unidos / Kaggle). "
    "Este panel interactivo presenta los principales resultados del análisis exploratorio para facilitar su consulta por audiencias no técnicas."
)


@st.cache_data
def cargar_datos() -> pd.DataFrame:
    ruta_csv = Path(__file__).parent / "database.csv"
    df = pd.read_csv(ruta_csv)
    fechas = pd.to_datetime(df["Date"], format="mixed", utc=True, errors="coerce")
    df["Year"] = fechas.dt.year
    df["Nivel de profundidad"] = pd.cut(
        df["Depth"],
        bins=[-0.01, 70, 300, float("inf")],
        labels=["Superficial (< 70 km)", "Intermedio (70–300 km)", "Profundo (> 300 km)"]
    )
    return df


def mostrar_grafico(fig: plt.Figure) -> None:
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


df = cargar_datos()

# --- Sidebar: Filtros interactivos ---
with st.sidebar:
    st.header("Filtros")

    tipos_disponibles = sorted(df["Type"].dropna().unique().tolist())
    tipos_seleccionados = st.multiselect(
        "Tipo de evento:",
        options=tipos_disponibles,
        default=tipos_disponibles,
        help="Selecciona uno o varios tipos de evento sísmico para incluir en el análisis."
    )

    mag_min = float(df["Magnitude"].min())
    mag_max = float(df["Magnitude"].max())
    rango_magnitud = st.slider(
        "Rango de magnitud:",
        min_value=mag_min,
        max_value=mag_max,
        value=(mag_min, mag_max),
        step=0.1,
        help="Filtra los eventos según la fuerza registrada en la escala de magnitud."
    )

    anio_min = int(df["Year"].min())
    anio_max = int(df["Year"].max())
    rango_anios = st.slider(
        "Rango de años:",
        min_value=anio_min,
        max_value=anio_max,
        value=(anio_min, anio_max),
        step=1,
        help="Delimita el periodo histórico que deseas visualizar."
    )

# Aplicar filtros
df_filtrado = df[
    (df["Type"].isin(tipos_seleccionados)) &
    (df["Magnitude"].between(rango_magnitud[0], rango_magnitud[1])) &
    (df["Year"].between(rango_anios[0], rango_anios[1]))
]

with st.sidebar:
    st.divider()
    st.caption(f"Registros activos: **{len(df_filtrado):,}** de {len(df):,}")

# --- Sección 1: Exploración de datos ---
st.header("1. Exploración de datos")

total_registros = len(df_filtrado)
media_magnitud = df_filtrado["Magnitude"].mean() if total_registros > 0 else 0.0
std_magnitud = df_filtrado["Magnitude"].std() if total_registros > 1 else 0.0
media_profundidad = df_filtrado["Depth"].mean() if total_registros > 0 else 0.0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Registros seleccionados", f"{total_registros:,}")
col2.metric("Magnitud promedio", f"{media_magnitud:.2f}")
col3.metric("Desviación estándar (Magnitud)", f"{std_magnitud:.2f}")
col4.metric("Profundidad promedio (km)", f"{media_profundidad:.2f}")

if total_registros == 0:
    st.warning("No hay registros que coincidan con los filtros seleccionados. Ajusta los filtros en el panel lateral.")
else:
    columnas_vista = ["Date", "Year", "Type", "Magnitude", "Depth", "Latitude", "Longitude", "Status"]
    st.dataframe(df_filtrado[columnas_vista], use_container_width=True, height=300)

    # --- Sección 2: Visualizaciones ---
    st.header("2. Visualizaciones")

    col_g1, col_g2 = st.columns(2)

    with col_g1:
        st.subheader("Frecuencia de eventos por tipo")
        frecuencia_tipo = df_filtrado["Type"].value_counts()
        fig1, ax1 = plt.subplots(figsize=(7, 4))
        sns.barplot(
            x=frecuencia_tipo.index,
            y=frecuencia_tipo.values,
            hue=frecuencia_tipo.index,
            palette="Blues_d",
            legend=False,
            ax=ax1
        )
        ax1.set_title("Frecuencia de eventos sísmicos por tipo")
        ax1.set_xlabel("Tipo de evento")
        ax1.set_ylabel("Cantidad de registros")
        ax1.tick_params(axis="x", rotation=15)
        mostrar_grafico(fig1)

    with col_g2:
        st.subheader("Distribución de la magnitud")
        fig2, ax2 = plt.subplots(figsize=(7, 4))
        sns.boxplot(x=df_filtrado["Magnitude"], color="#4C72B0", ax=ax2)
        ax2.set_title("Distribución de la magnitud de los eventos sísmicos")
        ax2.set_xlabel("Magnitud")
        mostrar_grafico(fig2)

    col_g3, col_g4 = st.columns(2)

    with col_g3:
        st.subheader("Relación entre profundidad y magnitud")
        fig3, ax3 = plt.subplots(figsize=(7, 4))
        sns.scatterplot(data=df_filtrado, x="Depth", y="Magnitude", alpha=0.4, ax=ax3)
        ax3.set_title("Relación entre profundidad y magnitud")
        ax3.set_xlabel("Profundidad (km)")
        ax3.set_ylabel("Magnitud")
        mostrar_grafico(fig3)

    with col_g4:
        st.subheader("Evolución anual de eventos registrados")
        eventos_anuales = df_filtrado.groupby("Year").size()
        fig4, ax4 = plt.subplots(figsize=(7, 4))
        ax4.plot(eventos_anuales.index, eventos_anuales.values, marker="o", linewidth=1.5, color="#2B5B84")
        ax4.set_title("Cantidad de eventos sísmicos registrados por año")
        ax4.set_xlabel("Año")
        ax4.set_ylabel("Cantidad de eventos")
        ax4.grid(True, alpha=0.3)
        mostrar_grafico(fig4)

# --- Sección 3: Validación estadística ---
st.header("3. Validación estadística")
st.markdown(
    """
    En el análisis previo (Tarea 3) se comparó la magnitud promedio de los **terremotos naturales** (`23,232` eventos, promedio de **5.88**)
    frente a las **explosiones nucleares** registradas (`175` eventos, promedio de **5.85**), utilizando una prueba de comparación de medias
    (prueba *t* de Welch, resultado: `t = 1.57`, `valor p = 0.1187`).

    **¿Qué significa este resultado en términos sencillos?**  
    Aunque los terremotos tienen un promedio apenas superior, esa diferencia es tan pequeña que puede deberse simplemente al azar.
    Con los datos disponibles, **no hay evidencia suficiente para afirmar que un grupo tenga mayor magnitud que el otro**.
    """
)

# --- Sección 4: Hallazgos (Narrativa analítica para audiencia no técnica) ---
st.header("4. Hallazgos")
st.markdown(
    """
    **¿Qué analicé?**  
    Se revisó el registro histórico de **23,412 eventos sísmicos significativos** ocurridos en todo el mundo entre **1965 y 2016**,
    recopilados por el Servicio Geológico de Estados Unidos (USGS). El objetivo fue entender qué tipos de eventos se registran con mayor
    frecuencia, qué tan fuertes suelen ser, a qué profundidad ocurren y cómo ha cambiado su registro con el paso de los años.

    **¿Qué encontré?**  
    Casi todos los registros (**99.2 %**, es decir, `23,232` eventos) corresponden a terremotos naturales, mientras que las explosiones
    nucleares y otros eventos representan menos del 1 %. La mayoría de los sismos tiene una fuerza cercana a `5.88` (concentrada entre
    `5.6` y `6.0`), aunque existen `1,475` eventos mucho más intensos que superan `6.6` y alcanzan hasta `9.1`. Además, la gran mayoría
    ocurre cerca de la superficie (menos de `70` km de profundidad), y la fuerza de un sismo no depende directamente de qué tan profundo
    se origine. Por último, la cantidad de eventos registrados por año fue aumentando con el tiempo hasta llegar a su punto más alto en **2011** (`712` eventos).

    **Cobertura de las estaciones de monitoreo:** En los registros donde hay información de estaciones sísmicas, cuando un sismo es medido por un mayor
    número de estaciones para calcular su profundidad, normalmente también es medido por más estaciones para estimar su fuerza. Esto no significa que una
    medición cause la otra, sino que ambas reflejan la cobertura general de la red de monitoreo en el momento del evento.

    **¿Qué significa?**  
    Para la gestión del riesgo, esto significa que la atención debe centrarse en sismos superficiales —que son los más frecuentes y los que
    suelen sentirse con mayor intensidad en las ciudades— y en prepararse para eventos poco frecuentes pero muy destructivos. Asimismo,
    el aumento de registros en los últimos años no implica necesariamente que la Tierra tiemble más, sino que hoy existen más estaciones y
    mejores instrumentos para detectar y reportar los sismos.

    **¿Qué se recomendaría?**  
    Priorizar planes de prevención, construcción sismorresistente y alerta temprana en regiones con historial de sismos superficiales y de
    alta intensidad. También se recomienda priorizar el registro completo de estaciones en futuros eventos, ya que más de dos terceras partes
    del historial no cuentan con este dato.
    """
)

if total_registros > 0:
    col_h1, col_h2 = st.columns(2)

    with col_h1:
        conteo_prof = (
            df_filtrado["Nivel de profundidad"]
            .dropna()
            .value_counts()
            .reindex(
                ["Superficial (< 70 km)", "Intermedio (70–300 km)", "Profundo (> 300 km)"],
                fill_value=0
            )
        )
        fig_h1, ax_h1 = plt.subplots(figsize=(7, 4))
        sns.barplot(
            x=conteo_prof.index,
            y=conteo_prof.values,
            hue=conteo_prof.index,
            palette="Set2",
            legend=False,
            ax=ax_h1
        )
        ax_h1.set_title("La mayoría de los sismos ocurre cerca de la superficie")
        ax_h1.set_xlabel("Nivel de profundidad")
        ax_h1.set_ylabel("Cantidad de eventos")
        mostrar_grafico(fig_h1)

    with col_h2:
        fig_h2, ax_h2 = plt.subplots(figsize=(7, 4))
        sns.histplot(df_filtrado["Magnitude"], bins=20, color="#2B5B84", ax=ax_h2)
        ax_h2.axvline(media_magnitud, color="#D9534F", linestyle="--", linewidth=1.8, label=f"Promedio: {media_magnitud:.2f}")
        ax_h2.set_title("La mayoría de los eventos tiene fuerza entre 5.5 y 6.0")
        ax_h2.set_xlabel("Fuerza del sismo (Magnitud)")
        ax_h2.set_ylabel("Cantidad de eventos")
        ax_h2.legend()
        mostrar_grafico(fig_h2)
