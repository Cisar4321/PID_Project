# Webapp — Clasificador de Residuos

Aplicación web para subir imágenes y clasificarlas usando el modelo entrenado.

## Setup

### 1. Entrena un modelo primero

Desde la raíz del proyecto:

```bash
python -m src.classifiers.train_svm --max_per_class 200 --grid_search
```

### 2. Copia el modelo a la webapp

```bash
mkdir -p webapp/backend/models
cp experiments/results/svm_model.joblib webapp/backend/models/best_model.joblib
```

### 3. Levanta el servidor

```bash
cd webapp/backend
uvicorn main:app --reload --port 8000
```

### 4. Abre en navegador

http://localhost:8000

## Endpoints

- `GET /` — frontend HTML
- `GET /health` — status del servidor
- `POST /classify` — clasifica imagen (multipart/form-data con campo `file`)

## Estructura

```
webapp/
├── backend/
│   ├── main.py           # FastAPI app
│   └── models/           # modelos entrenados (no versionados)
└── frontend/
    ├── index.html
    └── static/
        ├── style.css
        └── app.js
```

## Deploy

### Render / Railway / HF Spaces

Agregar `Procfile`:
```
web: uvicorn webapp.backend.main:app --host 0.0.0.0 --port $PORT
```

### Docker

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "webapp.backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t residuos-classifier .
docker run -p 8000:8000 residuos-classifier
```
