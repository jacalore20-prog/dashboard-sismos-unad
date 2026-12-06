# Análisis de Eventos Sísmicos Significativos (1965–2016)

Dashboard interactivo desarrollado en **Streamlit** para comunicar los resultados del análisis exploratorio de datos (EDA) de la Tarea 3 a una audiencia no técnica.

## Descripción del proyecto

Este proyecto transforma el análisis exploratorio realizado sobre los registros históricos de sismos en una herramienta visual e interactiva orientada a tomadores de decisiones y público general. En lugar de presentar código o tablas extensas, permite filtrar los datos por tipo de evento, rango de magnitud y rango de años para explorar el comportamiento sísmico de manera intuitiva.

Se utilizó el dataset **Significant Earthquakes, 1965–2016** (fuente: Servicio Geológico de Estados Unidos – USGS, disponible en Kaggle), compuesto por **23,412 registros** y **21 variables**. Su elección responde a la relevancia de comprender la distribución temporal, profundidad y magnitud de los eventos sísmicos significativos a nivel global.

El dashboard integra métricas dinámicas, tabla filtrable, cuatro visualizaciones adaptadas del análisis previo, la validación estadística en lenguaje sencillo y una narrativa analítica enfocada en hallazgos prácticos.

## Dashboard publicado

* **Enlace en Streamlit Community Cloud:** [https://dashboard-sismos-unad-dutmmshu33v4krpezqmhdp.streamlit.app/](https://dashboard-sismos-unad-dutmmshu33v4krpezqmhdp.streamlit.app/)

## Captura de pantalla

![Captura del dashboard en Streamlit](captura_dashboard.png)

## Hallazgos principales del EDA

* **Predominio de terremotos naturales:** El 99.2 % de los registros (`23,232` eventos) corresponde a terremotos, frente a `175` explosiones nucleares, `4` explosiones y `1` estallido de roca.
* **Magnitud concentrada y eventos extremos:** La magnitud promedio es de `5.88` (desviación estándar `0.42`), con la mayoría de eventos entre `5.6` y `6.0`, y `1,475` eventos atípicos superiores a `6.6` (hasta `9.1`).
* **Predominio de sismos superficiales:** La mayoría de los eventos ocurre a profundidades menores a `70` km (`18,692` registros), sin una relación lineal directa entre profundidad y magnitud.
* **Comparación estadística entre grupos:** La prueba *t* de Welch entre terremotos y explosiones nucleares (`t = 1.57`, `p = 0.1187`) no mostró evidencia suficiente de una diferencia significativa en sus magnitudes medias.
* **Tendencia temporal:** El número anual de registros aumentó de forma general hasta alcanzar un máximo de `712` eventos en `2011`, lo cual también refleja mejoras históricas en la red de monitoreo sísmico.

## Instalación y ejecución local

1. Clona este repositorio o descarga los archivos:
   ```bash
   git clone https://github.com/jacalore20-prog/dashboard-sismos-unad.git
   cd dashboard-sismos-unad
   ```
2. Instala las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecuta la aplicación con Streamlit:
   ```bash
   streamlit run app.py
   ```
4. Abre tu navegador en `http://localhost:8501`.

## Datos académicos

* **Estudiante:** Jan Carlos López Reales
* **Curso:** Programación para el análisis de datos (Código 203008069)
* **Programa:** Especialización en Ciencia de Datos y Analítica
* **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Fecha:** Diciembre de 2026
