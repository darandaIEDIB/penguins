# 🐧 Proyecto de Clasificación de Pingüinos (Palmer Archipelago)

Este proyecto implementa una solución de Machine Learning para clasificar especies de pingüinos (**Adelie**, **Chinstrap**, **Gentoo**) basándose en sus medidas físicas.

El sistema incluye el entrenamiento de múltiples modelos y una **API REST** desarrollada con Flask para realizar predicciones en tiempo real.

## 📋 Descripción del Dataset

Se utiliza el dataset *Palmer Archipelago (Antarctica) penguin data*.
Las variables de entrada utilizadas para la predicción son:

* **Variables Numéricas:**
    * `bill_length_mm`: Longitud del pico (mm).
    * `bill_depth_mm`: Profundidad del pico (mm).
    * `flipper_length_mm`: Longitud de la aleta (mm).
    * `body_mass_g`: Masa corporal (g).
* **Variables Categóricas:**
    * `island`: Isla de origen (Biscoe, Dream, Torgersen).
    * `sex`: Sexo (Male, Female).

## 🚀 Modelos Implementados

Se han entrenado y serializado los siguientes algoritmos de clasificación:
1.  **Regresión Logística** (`/predict-lr`)
2.  **Support Vector Machine (SVM)** (`/predict-svm`)
3.  **Árbol de Decisión** (`/predict-tree`)
4.  **K-Nearest Neighbors (KNN)** (`/predict-knn`)

## 🛠️ Estructura del Proyecto

```text
PENGUINS/
├── datasets/                        # Datos fuente
│   ├── penguins_lter.csv            # Dataset principal
│   └── penguins_lter_checker.csv    # Dataset de validación
│
├── models/                          # Modelos entrenados y serializados (.pck)
│   ├── penguin_rLogistic-model.pck  # Regresión Logística + Scaler + DV
│   ├── penguin_svm-model.pck        # Support Vector Machine
│   ├── penguin_tree-model.pck       # Árbol de Decisión
│   └── penguin_kNN-model.pck        # K-Nearest Neighbors
│
├── notebooks/                       # Entrenamiento y Análisis
│   ├── LogisticRegresion_PenguinsPalmer.ipynb
│   ├── SVM_PenguinsPalmer.ipynb
│   ├── DecisionTree_PenguinsPalmer.ipynb
│   └── kNearest_PenguinsPalmer.ipynb
│
├── requests/                        # Pruebas de la API
│   └── penguin-requests.ipynb       # Notebook para lanzar peticiones a la API
│
├── penguin_predict_app.py           # Aplicación principal (Servidor Flask)
├── penguin_predict_service.py       # Lógica de negocio (Preprocesamiento y Predicción)
├── penguin_environtment.yml         # Archivo de entorno (Conda)
└── README.md                        # Documentación del proyecto
```

## 📝 Nota

Este README ha sido elaborado con el apoyo de **Gemini**, como ayuda en la redacción y estructuración de la documentación.
