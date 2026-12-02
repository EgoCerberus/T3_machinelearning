<div align="center">

# T3 Machine Learning

**Proyectos prácticos de aprendizaje automático con Python**

<a href="https://TU-APP.streamlit.app/"><img src="https://img.shields.io/badge/Random_Forest-Abrir_app-FF4B4B?logo=streamlit&logoColor=white" alt="Abrir app Random Forest"></a>
<a href="https://t3machinelearningfrontend-production.up.railway.app/"><img src="https://img.shields.io/badge/Tasador_de_viviendas-Abrir_app-0B7C77?logo=railway&logoColor=white" alt="Abrir tasador de viviendas"></a>
<a href="https://t3machinelearning-production.up.railway.app/docs"><img src="https://img.shields.io/badge/API-FastAPI_docs-009688?logo=fastapi&logoColor=white" alt="Documentación FastAPI"></a>
<a href="https://t3machinelearning-frontend.vercel.app/"><img src="https://img.shields.io/badge/Computer_Vision-Abrir_app-111111?logo=vercel&logoColor=white" alt="Abrir app Computer Vision"></a>

</div>

Proyecto del trimestre 3 de **Análisis y Desarrollo de Software** que reúne cuatro demos de machine learning: un clasificador Random Forest para apoyo al diagnóstico, un tasador de viviendas con regresión lineal, un chatbot para Telegram y un detector de rostros con visión por computador.

## Navegación

- [Random Forest](#random-forest)
- [Regresión lineal](#regresión-lineal)
- [Chatbot](#chatbot)
- [Computer Vision](#computer-vision)
- [Despliegues](#despliegues)
- [Ejecutar Random Forest localmente](#ejecutar-random-forest-localmente)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Autor](#autor)

## Random Forest

Clasificador interactivo construido con Streamlit. Recibe 34 variables clínicas (signos vitales, factores de riesgo y síntomas) y calcula la probabilidad de cinco diagnósticos: infarto, neumonía, gripe, ansiedad y gastroenteritis.

El flujo genera un dataset sintético de 5.000 registros, entrena un `RandomForestClassifier` de 200 árboles con un 70 % de los datos para entrenamiento y un 30 % para prueba, y guarda el modelo en `models/`.

**[Abrir la app Random Forest](https://TU-APP.streamlit.app/)** · [Ver el código de la app](ml_models/random_forest/3.Predecir_enfermedad.py)

<details>
<summary>Pasos de generación y entrenamiento</summary>

1. `1.Crear_dataset.py` crea `data/dataset_medico_ampliado.csv`.
2. `2.Entrenar_modelo.py` evalúa el modelo y guarda `models/modelo_random_forest_ampliado.pkl`.
3. `3.Predecir_enfermedad.py` carga el modelo y muestra el formulario interactivo.

</details>

## Regresión lineal

Tasador de viviendas dividido en dos servicios: una interfaz Django que presenta el formulario y una API FastAPI que ejecuta el modelo. La API recibe el área en metros cuadrados y devuelve un valor estimado en pesos colombianos (COP).

**[Abrir el tasador](https://t3machinelearningfrontend-production.up.railway.app/)** · [Documentación de la API](https://t3machinelearning-production.up.railway.app/docs) · [Estado de la API](https://t3machinelearning-production.up.railway.app/)

Ejemplo de petición a la API:

```bash
curl -X POST https://t3machinelearning-production.up.railway.app/predict \
  -H "Content-Type: application/json" \
  -d '{"AreaM2": 85.5}'
```

## Chatbot

Bot básico para Telegram hecho con `pyTelegramBotAPI`. Responde a los comandos `/start` y `/help` con un saludo y repite cualquier otro mensaje de texto que reciba.

Para ejecutarlo localmente, crea el archivo `ml_models/chatbot/.env` con el token que te entrega BotFather (hay un ejemplo en `.env.example`) y ejecuta:

```powershell
cd ml_models/chatbot
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python bot.py
```

El proceso debe permanecer activo para que el bot responda. No publiques el archivo `.env` ni el token.

**[Abrir el bot en Telegram](https://t.me/TU_BOT)**

## Computer Vision

Aplicación web para detectar rostros en imágenes y en vivo con la cámara. El backend usa FastAPI y OpenCV con un clasificador Haar en cascada. La interfaz, en HTML y JavaScript, permite cargar imágenes JPG, PNG o WEBP y analizar el video de la cámara cada fracción de segundo.

**[Abrir la app Computer Vision](https://t3machinelearning-frontend.vercel.app/)** · [Estado del backend](https://t3-computer-vision.onrender.com/health) · [Documentación de la API](https://t3-computer-vision.onrender.com/docs)

El frontend está desplegado en Vercel y el backend en Render. El plan gratuito de Render se suspende por inactividad, así que la primera petición puede tardar cerca de un minuto en responder.

Para ejecutarlo localmente:

```powershell
# Terminal 1: backend
cd ml_models/computer_vision/backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Terminal 2: frontend
cd ml_models/computer_vision/frontend
python -m http.server 8080
```

Abre [http://localhost:8080](http://localhost:8080). Cuando la página corre en `localhost`, usa automáticamente el backend local. El notebook `main.ipynb` contiene el prototipo inicial con OpenCV.

## Despliegues

| Proyecto | Plataforma | Enlace |
|---|---|---|
| Clasificador Random Forest | Streamlit Community Cloud | [Aplicación](https://TU-APP.streamlit.app/) |
| Tasador de viviendas, interfaz | Railway | [t3machinelearningfrontend-production.up.railway.app](https://t3machinelearningfrontend-production.up.railway.app/) |
| Tasador de viviendas, API | Railway | [FastAPI `/docs`](https://t3machinelearning-production.up.railway.app/docs) |
| Chatbot de Telegram | Ejecución local | Requiere mantener el proceso activo |
| Computer Vision, frontend | Vercel | [Aplicación](https://t3machinelearning-frontend.vercel.app/) |
| Computer Vision, backend | Render | [FastAPI `/docs`](https://t3-computer-vision.onrender.com/docs) |

## Ejecutar Random Forest localmente

Desde la raíz del repositorio, en PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r ml_models/random_forest/requirements.txt
python ml_models/random_forest/1.Crear_dataset.py
python ml_models/random_forest/2.Entrenar_modelo.py
streamlit run ml_models/random_forest/3.Predecir_enfermedad.py
```

La app local estará en [http://localhost:8501](http://localhost:8501). Para detener el servidor, pulsa `Ctrl+C` en la terminal.

<details>
<summary>Dependencias principales</summary>

- Streamlit para la interfaz.
- pandas y NumPy para los datos.
- scikit-learn para entrenar y evaluar el clasificador.
- joblib para guardar y cargar el modelo.
- Plotly para visualizar las probabilidades.

</details>

## Estructura del repositorio

```text
.
├── data_load/                         # Notebooks para cargar datos (Excel, CSV, API, web scraping)
│   └── data/
├── ml_models/
│   ├── chatbot/                       # Chatbot de Telegram
│   │   ├── bot.py
│   │   ├── requirements.txt
│   │   └── .env.example
│   ├── computer_vision/               # Detector de rostros
│   │   ├── backend/                   # API FastAPI y OpenCV (Render)
│   │   │   ├── main.py
│   │   │   ├── requirements.txt
│   │   │   └── haarcascade_frontalface_default.xml
│   │   ├── frontend/                  # Interfaz web (Vercel)
│   │   │   └── index.html
│   │   ├── main.ipynb                 # Prototipo en notebook
│   │   └── faces.webp
│   ├── linear_regression/
│   │   ├── backend/model/             # API FastAPI y modelo de regresión (Railway)
│   │   └── frontend/                  # Interfaz Django (Railway)
│   └── random_forest/
│       ├── data/                      # Dataset generado
│       ├── models/                    # Modelo Random Forest entrenado
│       ├── 1.Crear_dataset.py
│       ├── 2.Entrenar_modelo.py
│       ├── 3.Predecir_enfermedad.py
│       └── requirements.txt
└── README.md
```

> **Nota:** Random Forest usa datos sintéticos para demostrar el flujo técnico. No es una herramienta clínica ni sustituye la evaluación de un profesional de salud. Del mismo modo, el valor del tasador es una estimación y no reemplaza un avalúo profesional.

## Autor

**Yeison Eduardo Escobar Preciado**
Análisis y Desarrollo de Software
