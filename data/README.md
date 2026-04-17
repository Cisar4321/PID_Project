# Datasets

Los datasets no se versionan en Git. Descarga manual.

## Dataset principal: Garbage Classification (12 clases)

**Link:** https://www.kaggle.com/datasets/mostafaabla/garbage-classification

15,515 imágenes en 12 clases:
- battery, biological, brown-glass, cardboard, clothes, green-glass
- metal, paper, plastic, shoes, trash, white-glass

### Descarga con Kaggle API

```bash
pip install kaggle
kaggle datasets download -d mostafaabla/garbage-classification -p data/raw/
cd data/raw
unzip garbage-classification.zip
```

## Dataset alternativo: TrashNet (6 clases, más ligero)

**Link:** https://www.kaggle.com/datasets/feyzazkefe/trashnet

2,527 imágenes en 6 clases: cardboard, glass, metal, paper, plastic, trash.

```bash
kaggle datasets download -d feyzazkefe/trashnet -p data/raw/
cd data/raw
unzip trashnet.zip
```

## Estructura esperada

```
data/
├── raw/
│   └── garbage-classification/
│       ├── battery/
│       ├── biological/
│       ├── brown-glass/
│       └── ...
└── processed/
    ├── train/
    ├── val/
    └── test/
```

## Split de datos

Correr el script de split una vez descargado:

```bash
python src/utils/split_data.py --dataset garbage-classification --ratio 0.7 0.15 0.15
```
