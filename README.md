# Clasificación de Residuos Reciclables

Pipeline de procesamiento de imágenes y machine learning para clasificación automática de residuos reciclables, con aplicación web y extensión opcional a hardware embebido (ESP32-CAM).

**Curso:** EL5313 – Procesamiento de Imágenes Digitales
**Universidad:** UTEC
**Ciclo:** 2026-1

## Arquitectura del proyecto

```
Imagen → Preprocesamiento → Segmentación → Features → Clasificador → Clase
                                                ↓
                                           Métricas
```

## Estructura

```
residuos-classifier/
├── data/              # Datasets (no versionados, ver data/README.md)
├── src/               # Código fuente modular
│   ├── preprocessing/ # CLAHE, denoising, corrección color
│   ├── segmentation/  # Otsu, GrabCut, morfología
│   ├── features/      # Color, forma, textura, keypoints
│   ├── classifiers/   # SVM, RF, k-NN, CNN
│   └── utils/         # Métricas, visualización
├── notebooks/         # Análisis exploratorio y experimentos
├── webapp/            # Aplicación web (FastAPI + HTML/JS)
├── experiments/       # Resultados de experimentos
├── tests/             # Tests unitarios
└── docs/              # Documentación y diagramas
```

## Setup

### 1. Crear entorno virtual

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Descargar dataset

Ver instrucciones en `data/README.md`.

### 4. Verificar instalación

```bash
python -c "import cv2, sklearn, skimage; print('OK')"
```

## Uso

### Entrenar modelo

```bash
python src/classifiers/train_svm.py
```

### Correr la web app

```bash
cd webapp/backend
uvicorn main:app --reload
```

Luego abrir http://localhost:8000

### Correr notebooks

```bash
jupyter notebook notebooks/
```

## Pipeline detallado

Ver `docs/pipeline.md` para descripción completa de cada etapa.

## Métricas objetivo

- Accuracy > 75% con pipeline clásico
- F1-score macro > 0.70
- Tiempo de inferencia CPU < 500ms

## Autores

- César (líder técnico)
- [Compañero]

## Licencia

MIT
