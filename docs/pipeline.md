# Pipeline Técnico Detallado

```
Input: imagen RGB (cualquier tamaño)
  ↓
[1] Resize a 224×224
  ↓
[2] Balance de blancos (gray world)
  ↓
[3] Denoising (bilateral filter)
  ↓
[4] Realce de contraste (CLAHE en canal L de Lab)
  ↓
[5] Segmentación (Otsu sobre canal S de HSV)
  ↓
[6] Limpieza morfológica (apertura + cierre + fill holes)
  ↓
[7] Extracción de features
     ├── Color (27 moments + 256 histogram = 283 dim)
     ├── Forma (7 Hu + 7 contour = 14 dim)
     ├── Textura (30 LBP + 24 GLCM + 1764 HOG = 1818 dim)
     └── Keypoints BoVW-SIFT (100 dim) [opcional]
  ↓
[8] StandardScaler
  ↓
[9] Clasificador (SVM / RF / k-NN)
  ↓
Output: clase + probabilidades
```

## Dimensiones por familia de features

| Familia | Componentes | Dim |
|---|---|---|
| Color moments | 3 espacios × 3 canales × 3 momentos | 27 |
| Color histogram | HSV 16×4×4 | 256 |
| Hu moments | 7 invariantes | 7 |
| Contour | área, perímetro, aspect, extent, solidity, circularity, eccentricity | 7 |
| LBP multi-escala | 3 radios × (8r+2) bins | 30 |
| GLCM | 6 props × 4 ángulos | 24 |
| HOG | depende de parámetros | ~1764 |
| **Total (sin BoVW)** | | **~2115** |
| BoVW-SIFT | diccionario K=100 | 100 |
| **Total (con BoVW)** | | **~2215** |

## Hiperparámetros por defecto

### Preprocesamiento
- CLAHE: `clip_limit=3.0`, `tile_size=(8,8)`, canal L
- Bilateral: `d=9`, `sigma_color=75`, `sigma_space=75`
- Gaussiano: `kernel_size=5`
- Mediana: `kernel_size=5`

### Segmentación
- Otsu-HSV sobre canal S
- Apertura/cierre con kernel elíptico 5×5

### Features
- LBP uniforme, radios (1,2,3)
- GLCM distancia 1, ángulos (0°, 45°, 90°, 135°), 16 niveles de gris
- HOG: pixels_per_cell=(16,16), cells_per_block=(2,2), orientations=9
- BoVW: K=100 clusters

### Clasificadores
- SVM RBF: `C=10`, `gamma='scale'`
- RF: `n_estimators=200`, `class_weight='balanced'`
- k-NN: `n_neighbors=5`, `weights='uniform'`

## Decisiones de diseño

### ¿Por qué CLAHE en canal L y no en RGB?
Aplicar CLAHE directamente a los 3 canales RGB rompe la coherencia de color (puede introducir tonalidades irreales). Trabajar en Lab y aplicar solo al canal L (luminancia) mejora el contraste preservando la información cromática — que es crítica para esta tarea.

### ¿Por qué Otsu sobre S en vez de gris?
Los objetos (residuos) suelen ser más saturados que el fondo típico (mesas, paredes). Otsu sobre S encuentra mejor el threshold que Otsu sobre luminancia, donde el objeto puede tener sombras que complican la separación.

### ¿Por qué tantas familias de features?
Cada familia captura aspectos complementarios:
- **Color**: distingue plástico rojo vs vidrio verde (trivial pero efectivo)
- **Textura**: distingue papel (suave) vs cartón (rugoso)
- **Forma**: distingue botella (alargada) vs lata (circular en top view)
- **Keypoints**: capta detalles locales como logos, etiquetas

### ¿Por qué StandardScaler?
SVM y k-NN son sensibles a la escala. Las features tienen rangos muy distintos (histograma ∈ [0,1] vs HOG ∈ ℝ⁺). El scaler normaliza cada feature a media 0, std 1.

### ¿Por qué comparar con CNN?
Para honestidad intelectual: si una CNN entrenada 10 minutos supera nuestro pipeline con 2000 features y grid search, vale la pena saberlo y discutirlo. La comparativa es parte del aprendizaje.

## Optimizaciones posibles (futuro)

1. **Feature selection** (SelectKBest, RFE) para reducir dimensionalidad
2. **PCA** para visualizar separabilidad
3. **Class weights** más elaborados que "balanced"
4. **Data augmentation** (rotación, flip, crop) ya que dataset es limitado
5. **Ensemble** (voting/stacking) de los 3 clasificadores clásicos
6. **Feature fusion** ponderada por F1 individual por familia
