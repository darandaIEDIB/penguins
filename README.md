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
├── models/                     # Archivos serializados (.pck)
│   ├── penguin_rLogistic-model.pck
│   ├── penguin_svm-model.pck
│   ├── penguin_tree-model.pck
│   └── penguin_kNN-model.pck
├── penguins_lter.csv           # Dataset original
├── main.ipynb                  # Notebook de entrenamiento y análisis
├── penguin_predict_app.py      # Punto de entrada de la API (Flask)
├── penguin_predict_service.py  # Lógica de preprocesamiento y predicción
└── README.md                   # Documentación
```

## 📝 Nota

Este README ha sido elaborado con el apoyo de **Gemini**, como ayuda en la redacción y estructuración de la documentación.
