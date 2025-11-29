# 📘 PRACT3 — Análisis y Visualización de Cardiotocografía (CTG)

Este repositorio contiene la implementación y pruebas del módulo **`ctg_viz`**, un conjunto de funciones diseñadas para realizar análisis exploratorio y visualización de datos de **Cardiotocografía (CTG)**.  
Incluye cuadernos de trabajo, datos, el módulo desarrollado y todos los archivos necesarios para reproducir los análisis.

---




---

## 🎯 Objetivo del proyecto

- Implementar un módulo personalizado para la visualización de datos cardiotocográficos.  
- Realizar análisis exploratorio del dataset **CTG**, incluyendo variables claves como LBE, AC, FM, UC, etc.  
- Comparar los valores de estas variables entre las clases **NSP** (1 = Normal, 2 = Suspect, 3 = Pathologic).  
- Generar visualizaciones como histogramas, KDE plots, boxplots y gráficos categóricos.  
- Probar y validar el módulo mediante cuadernos Jupyter.

---

## 🧩 Contenido principal

### 🟦 1. Módulo `ctg_viz`

Contiene funciones para:

- Histogramas de todas las variables numéricas  
- Gráficos de densidad (KDE) por clase  
- Boxplots comparativos entre categorías  
- Countplots para variables categóricas  
- Visualizaciones de apoyo para EDA  

Estas funciones están diseñadas específicamente para trabajar con el dataset CTG.

---

### 📓 2. Cuadernos Jupyter

#### ✔ `pract3_JJVV.ipynb`
Incluye la **primera parte de la práctica**, con análisis exploratorio, estadísticas descriptivas y comprensión del dataset.

#### ✔ `pruebas_ctg_viz.ipynb`
Notebook dedicado exclusivamente a **probar las funciones del módulo `ctg_viz`**, generando todos los gráficos implementados.

---

## 📊 Dataset

El archivo **CTG.csv** contiene datos de cardiotocografía con variables clínicas como:

- **LBE** (Baseline fetal heart rate)  
- **AC**, **FM**, **UC**, **DL**, **DS**, **DP**, **ASTV**, **MSTV**, entre otras  
- **NSP** como clase objetivo:
  - 1 = Normal  
  - 2 = Suspect  
  - 3 = Pathologic  

---

## 📦 Instalación de dependencias

Instala todas las librerías necesarias ejecutando:

```bash
pip install -r requirements.txt




## 📂 Estructura del repositorio

PRACT3/
│
├── ctg_viz/ # Módulo principal con funciones de visualización
│ ├── init.py
│ ├── ... (funciones de graficación)
│
│
├── test/ # Carpeta reservada para pruebas unitarias
│
│
├── pract3_JJVV.ipynb # Parte 1 de la práctica (análisis general)
├── pruebas_ctg_viz.ipynb # Reporte  de las libreria ctg_viz utilizando 4 funciones claves
│
│
├── requirements.txt # Dependencias necesarias para ejecutar el proyecto
│
├── setup.py # Script para instalación del paquete ctg_viz
│
└── README.md # Este archivo