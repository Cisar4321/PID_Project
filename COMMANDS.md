# Comandos Rápidos — Cheat Sheet

## Setup inicial

```bash
# 1. Crear entorno virtual
python -m venv venv

# 2. Activar (Windows)
venv\Scripts\activate
# 2. Activar (Linux/Mac)
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Verificar
python setup_check.py
```

## Descargar dataset

```bash
# Configurar API Key de Kaggle primero (ver data/README.md)
kaggle datasets download -d mostafaabla/garbage-classification -p data/raw/
cd data/raw && unzip garbage-classification.zip && cd ../..
```

## Correr notebooks

```bash
jupyter notebook notebooks/
# o en VS Code, abrir el .ipynb y seleccionar el kernel del venv
```

**Orden sugerido:**
1. `01_eda.ipynb` — explorar el dataset
2. `02_preprocessing.ipynb` — probar filtros
3. `03_train_compare.ipynb` — entrenar y comparar modelos
4. `04_ablation_study.ipynb` — análisis de contribución

## Entrenar modelos (CLI)

```bash
# SVM con grid search (modo rápido con 200 imgs/clase)
python -m src.classifiers.train_svm --max_per_class 200 --grid_search

# Random Forest
python -m src.classifiers.train_rf --max_per_class 200

# k-NN
python -m src.classifiers.train_knn --max_per_class 200 --grid_search

# CNN (requiere tensorflow)
python -m src.classifiers.train_cnn --epochs 10
```

## Correr webapp

```bash
# Copiar el mejor modelo al lugar esperado
mkdir -p webapp/backend/models
cp experiments/results/svm_model.joblib webapp/backend/models/best_model.joblib

# Levantar server
cd webapp/backend
uvicorn main:app --reload --port 8000

# Abrir en navegador
# http://localhost:8000
```

## Tests

```bash
pytest tests/ -v
```

## Git (setup inicial del repo)

```bash
git init
git add .
git commit -m "Initial scaffold"
git branch -M main
git remote add origin https://github.com/Cisar4321/residuos-classifier.git
git push -u origin main
```

## Tareas frecuentes

### Entrenar rápido para iterar
```bash
python -m src.classifiers.train_svm --max_per_class 50 --no_segmentation
```

### Entrenar completo (tarda)
```bash
python -m src.classifiers.train_svm --grid_search
```

### Evaluar en test set
Ver notebook `03_train_compare.ipynb`, última celda.

## Estructura de outputs

```
experiments/results/
├── svm_model.joblib
├── rf_model.joblib
├── knn_model.joblib
├── ablation_results.csv
├── ablation_study.png
└── confusion_matrix_*.png
```

## Troubleshooting

**Error: `ModuleNotFoundError: No module named 'src'`**
- Asegúrate de correr desde la raíz del proyecto
- O exporta: `export PYTHONPATH=$PWD` (Linux/Mac) o `set PYTHONPATH=%cd%` (Windows)

**Error: `cv2.error` con GrabCut**
- Puede ser imagen muy pequeña. Usa `--no_segmentation` para saltarlo

**OOM al extraer features**
- Usa `--max_per_class 100` para probar primero
- Luego incrementa gradualmente

**FastAPI no encuentra el modelo**
- Verifica que `webapp/backend/models/best_model.joblib` existe
- Entrena un modelo primero
