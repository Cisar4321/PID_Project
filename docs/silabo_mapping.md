# Mapeo del Proyecto al Sílabo EL5313

Referencia directa entre los temas del curso y su implementación en el código.

| Tema sílabo | Subtema | Módulo del proyecto | Funciones clave |
|---|---|---|---|
| 5.1 Fundamentos | 5.1.1-5.1.4 | `src/utils/io.py` | `load_image`, `load_dataset` |
| 5.2 Transformaciones intensidad | 5.2.1 Funciones básicas | `src/preprocessing/clahe.py` | `contrast_stretching` |
| | 5.2.2 Histograma | `src/preprocessing/clahe.py` | `apply_clahe`, `histogram_equalization` |
| | 5.2.3 Filtros suavizado | `src/preprocessing/denoising.py` | `gaussian_filter`, `median_filter`, `bilateral_filter` |
| | 5.2.4 Filtros mejora | `src/preprocessing/denoising.py` | (aplicable en ablation) |
| 5.3 Dominio frecuencia | 5.3.1 DFT 2D | Notebook 02 | (opcional: filtros frecuenciales) |
| 5.4 Restauración | 5.4.2 Degradación | `src/preprocessing/denoising.py` | `add_noise` (inyecta degradaciones) |
| 5.5 Color | 5.5.1-5.5.2 | `src/preprocessing/color_correction.py` | `convert_color_space`, `gray_world_balance` |
| | 5.5.4 Segmentación color | `src/segmentation/thresholding.py` | `otsu_hsv` |
| 5.6 Compresión | 5.6.3 DCT | (opcional, análisis impacto en accuracy) | — |
| 5.7 Wavelets | 5.7.5 Wavelet 2D | `src/features/texture.py` | (opcional) |
| 5.8 Morfología | 5.8.2 Operadores | `src/segmentation/morphology.py` | `opening`, `closing`, `erosion`, `dilation` |
| | 5.8.4 Top-hat | `src/segmentation/morphology.py` | `top_hat`, `black_hat` |
| 5.9 Segmentación | 5.9.1 Umbrales | `src/segmentation/thresholding.py` | `otsu_gray`, `adaptive_threshold` |
| | 5.9.2 Bordes | (aplicable en features) | — |
| | 5.9.3 Regiones | `src/segmentation/grabcut.py` | `auto_grabcut` |
| 5.10 Features | 5.10.3 SIFT | `src/features/keypoints.py` | `BoVWExtractor` |
| | 5.10.4 HOG | `src/features/texture.py` | `hog_features` |
| 5.11 Video | 5.11.3 Flujo óptico | Extensión ESP32-CAM post-curso | — |
| 5.12 Pattern recognition | 5.12.1 ML | `src/classifiers/train_*.py` | SVM, RF, k-NN |
| | 5.12.3 Deep Learning | `src/classifiers/train_cnn.py` | MobileNetV2 transfer learning |

## Justificación por tema (para el informe final)

### Bloque 1: Preprocesamiento (5.2, 5.5)
El dataset tiene imágenes de diversas cámaras con condiciones de iluminación variables. Aplicamos:
- **Balance de blancos (gray world)** para neutralizar dominantes de color del ambiente
- **CLAHE sobre canal L de Lab** porque Lab separa luminancia de color; aplicar CLAHE solo a L preserva los colores del objeto
- **Filtro bilateral** para reducir ruido preservando bordes (clave para segmentación posterior)

### Bloque 2: Segmentación (5.8, 5.9)
Necesitamos aislar el residuo del fondo para que las features de color no se contaminen:
- **Otsu sobre canal S de HSV**: los objetos de interés suelen tener saturación más alta que el fondo
- **Operaciones morfológicas** (apertura + cierre + fill holes) para limpiar artefactos
- **GrabCut** como alternativa más robusta pero más costosa

### Bloque 3: Features (5.5, 5.10)
Tres familias complementarias:
- **Color (5.5)**: momentos en RGB/HSV/Lab + histograma 3D HSV cuantizado
- **Forma (5.10)**: Hu moments (invariantes) + descriptores de contorno
- **Textura (5.10)**: LBP multi-escala, GLCM, HOG
- **Keypoints (5.10)**: Bag of Visual Words con SIFT

### Bloque 4: Clasificación (5.12)
- **k-NN**: baseline simple
- **SVM RBF**: buen rendimiento con features mixtas, permite kernels
- **Random Forest**: ofrece feature importance (interpretabilidad)
- **CNN (MobileNetV2)**: comparativa honesta con enfoque moderno

### Análisis (resultado esperado)
El **ablation study** (notebook 04) muestra cuánto aporta cada bloque. La **matriz de confusión** permite analizar qué clases confunde el modelo y por qué (ej. vidrio transparente vs plástico transparente).

## Checklist de cobertura para el informe

- [x] 5.1 Fundamentos (representación, muestreo)
- [x] 5.2 Transformaciones de intensidad + filtrado espacial
- [x] 5.4 Elementos de restauración (degradación sintética para robustez)
- [x] 5.5 Color (múltiples espacios)
- [x] 5.8 Morfología
- [x] 5.9 Segmentación
- [x] 5.10 Features (HOG, SIFT)
- [x] 5.12 ML + Deep Learning
- [ ] 5.3 DFT (opcional, enriquece el análisis)
- [ ] 5.7 Wavelets (opcional)
- [ ] 5.11 Video (cubierto en extensión ESP32-CAM post-curso)
