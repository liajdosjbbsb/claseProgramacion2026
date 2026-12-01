# Informe de trabajo: frass de mosca y respuesta del maíz

**Proyecto:** Agroecología  
**Libro de datos:** `Experimentos_Maiz_Agave.xlsx`  
**Fecha:** 1 de diciembre de 2026

## 1. Objetivo

El proyecto busca evaluar si el frass (excremento de mosca) ayuda a recuperar suelo dañado y cómo cambia la respuesta según el tipo y la dosis de frass. El experimento contempla maíz y agave, diferentes proporciones de suelo donante y frass húmedo, seco y autoclavado.

Es importante distinguir entre **calidad del suelo** y **respuesta de la planta**. Para afirmar que cambió la calidad del suelo se necesitan mediciones directas del suelo. Las variables de crecimiento y SPAD de las plantas son indicadores indirectos de respuesta; por sí solas no demuestran recuperación del suelo.

## 2. Entorno y acceso al archivo

Se verificó Python 3.13 y la disponibilidad de `pandas`, `numpy`, `scipy` y `plotnine`; las cuatro bibliotecas estaban instaladas.

Se intentó abrir el Excel en LibreOffice desde la terminal, pero este entorno no tiene pantalla gráfica. Para poder consultar los datos se creó `vista_previa.html` con las primeras 20 filas de cada hoja de datos. Se omitió la hoja que contiene información personal del equipo.

## 3. Hojas del libro de Excel

El libro tiene siete hojas:

- **`Agroecología`:** integrantes y datos personales del equipo; no se incluyó en la vista previa.
- **`Meta`:** hoja de apoyo, sin una tabla de datos reconocible en la lectura inicial.
- **`01_Tratamientos`:** diseño de tratamientos, cultivo, proporción de suelo donante, tipo y concentración de frass, réplicas e identificadores.
- **`02_Suelos`:** proporciones y cantidades para preparar mezclas de suelo.
- **`03_Maiz_Growth`:** seguimiento de crecimiento del maíz en varias fechas. En la revisión inicial, 463 de 504 filas tenían altura registrada en M5.
- **`04_Maiz_Development_SPAD`:** etapas de desarrollo y lecturas SPAD del maíz.
- **`05_Maiz_Harvest`:** hoja preparada para datos de cosecha. En la revisión inicial, las columnas de biomasa seca estaban vacías.

## 4. Concentraciones presentes en el diseño

En `02_Suelos`, la columna `Concentración_Suelos_%` registra **0%, 2.5%, 5%, 10% y 20%**. En `01_Tratamientos`, `Concentración Suelo Donante %` incluye además **100%**. Por lo tanto, las proporciones de suelo donante contempladas son **0%, 2.5%, 5%, 10%, 20% y 100%**.

La concentración de frass se registra por separado. En el diseño aparecen dosis de **1%, 2%, 5%, 10%, 20% y, en algunas condiciones, 100%**, además de los controles sin frass. No todas las dosis están presentes en todas las proporciones de suelo donante.

## 5. Interpretación de las hojas 4 y 5

### Hoja 4: desarrollo y SPAD

`04_Maiz_Development_SPAD` tiene 506 filas; cada planta real se identifica mediante `ID`. Las columnas `V1_date` a `V6_date` registran fechas de etapas del desarrollo. En algunas celdas las fechas aparecen como `AAAAMMDD`; por ejemplo, `20261107` corresponde al 7 de noviembre de 2026.

`SPAD_Leaf2_M1` a `SPAD_Leaf2_M5` son lecturas de la segunda hoja y `SPAD_Leaf2_Average` contiene el promedio. Se encontraron **459 promedios SPAD** registrados. La mayoría de las observaciones con etapa informada se encontraban en V2 o V3. Las columnas SPAD de la tercera hoja estaban vacías. El promedio general registrado de SPAD de la segunda hoja fue 7.8.

SPAD se trata aquí como indicador asociado al verdor de la hoja. Antes de interpretar valores absolutos como estado nutricional o clorofila, conviene confirmar la escala, el instrumento y el protocolo de lectura.

### Hoja 5: cosecha

`05_Maiz_Harvest` tiene campos para etapa, altura, SPAD, longitud y masa de raíces, masa de la parte aérea, área y grosor de hojas y biomasa fresca y seca. En la revisión inicial, los resultados de cosecha y biomasa seca aún no estaban registrados. La biomasa seca de raíz y parte aérea será útil para comparar la respuesta de las plantas entre tratamientos.

## 6. Cruce de identificadores y comparación SPAD contra controles

Se relacionaron los IDs de la hoja 4 con las columnas `R1` a `R6` de `01_Tratamientos`. Se encontraron **504 IDs de plantas de maíz con tratamiento asignado**. Dos filas extra de la hoja SPAD, con identificadores `Percentage` y `Current`, no corresponden a plantas y se excluyeron.

Para la comparación se usó `SPAD_Leaf2_Average`. Cada tratamiento se comparó con el control sin frass (`1.Control`) correspondiente a la **misma concentración de suelo donante**. El control de cada proporción tiene entre cinco y seis lecturas válidas. La diferencia usada fue:

> **Diferencia SPAD = promedio SPAD del tratamiento − promedio SPAD del control correspondiente**

Una diferencia positiva significa que el promedio observado fue mayor al del control; una negativa, menor. Se generó un resumen descriptivo de **78 combinaciones de suelo, tipo y dosis de frass** con datos SPAD. No se calcularon pruebas de significancia ni intervalos para las diferencias de tratamientos contra controles.

La mayor diferencia positiva del resumen fue para **10% de suelo donante y 20% de frass seco**: media de 21.52 SPAD frente a 4.65 en el control, diferencia de **+16.87 SPAD**. También se observaron diferencias positivas para 20% de frass seco con 20% y 5% de suelo donante, de +13.41 y +13.07, respectivamente. Algunas dosis bajas de frass húmedo quedaron por debajo del control; por ejemplo, 1% de frass húmedo con 5% de suelo donante tuvo una diferencia de −0.95.

Estos resultados son descriptivos y preliminares. Son una respuesta de planta, no una demostración de aumento en materia orgánica ni de mejora general del suelo.

## 7. Gráficas producidas

### 7.1 SPAD contra control equivalente

`analisis_spad/comparacion_SPAD_vs_control.png` muestra la diferencia media de SPAD respecto al control equivalente, separada por proporción de suelo donante, tipo de frass y dosis. La línea horizontal en cero representa igualdad con el control. Valores sobre cero indican mayor promedio SPAD que el control correspondiente.

### 7.2 Puntos por réplica según dosis

`analisis_spad/puntos_SPAD_por_dosis.png` muestra las lecturas SPAD individuales disponibles frente a la dosis de frass, separadas por proporción de suelo donante y tipo de frass. Los puntos pequeños son plantas individuales; el punto grande y la barra resumen la media y su intervalo de confianza del 95% por grupo.

La gráfica contiene **459 plantas con lectura SPAD**. Los controles se representan como dosis 0%. No hay lecturas SPAD para las plantas correspondientes a 100% de frass, por lo que esa dosis no aparece en la gráfica. El eje y es SPAD, no materia orgánica.

### 7.3 Porcentaje de plantas disponibles por concentración

`analisis_spad/porcentaje_plantas_por_concentracion.png` resume la cobertura de datos por combinación de tipo de frass, dosis y proporción de suelo donante. Cada celda indica cuántas plantas tienen lectura SPAD de las seis asignadas (por ejemplo, `5/6`) y qué porcentaje representan del total de 459 plantas analizadas. El color indica el porcentaje de las seis asignadas que sí tiene SPAD.

En total hay **504 plantas asignadas a tratamientos** y **459 con lectura SPAD**; 45 no tienen esa lectura. Algunas combinaciones tienen 4/6 o 5/6 lecturas y otras tienen 6/6. Las dosis de 100% de frass aparecen en el diseño para algunos tratamientos, pero tienen **0/6 lecturas SPAD**. Las celdas vacías corresponden a combinaciones que no aparecen en el diseño, no a tratamientos con cero plantas.

## 8. Materia orgánica antes y después

No se encontraron mediciones de materia orgánica antes y después en las hojas del Excel. `02_Suelos` contiene proporciones y cantidades para preparar mezclas, no resultados analíticos de materia orgánica. Por ello **no se fabricó una gráfica de cambio de materia orgánica**.

Se creó la plantilla `analisis_spad/plantilla_materia_organica_antes_despues.csv` para registrar las mediciones futuras. Incluye campos para ID de muestra, tratamiento, cultivo, proporción de suelo donante, tipo y dosis de frass, réplica o bloque, momento (antes/después), materia orgánica porcentual, método y fecha de muestreo.

Para responder directamente la pregunta del proyecto, conviene medir materia orgánica o carbono orgánico del suelo antes y después. Como indicadores complementarios se pueden considerar pH, conductividad eléctrica, N-P-K disponibles, densidad aparente, estabilidad de agregados, retención de agua y variables biológicas, según recursos y objetivos. La calidad del suelo es multidimensional; un solo indicador no la describe completamente. [EPA: ejemplos de indicadores de calidad del suelo](https://www.epa.gov/sites/default/files/2016-03/documents/industrial-waste-guide.pdf#page=364)

## 9. Análisis recomendado

### Tendencia de dosis de frass

1. Definir antes del análisis un indicador principal. Si la hipótesis es aumento de materia orgánica, usar materia orgánica o carbono orgánico medido en suelo como resultado principal.
2. Comparar las dosis con el control sin frass dentro de cada nivel de suelo donante.
3. Evaluar cada tipo de frass por separado o incluir sus interacciones con dosis. No asumir que húmedo, seco y autoclavado siguen la misma tendencia.
4. Revisar primero la dosis como factor categórico; luego modelar una tendencia continua en el rango de dosis compartido. Esto permite detectar respuesta no lineal y evitar extrapolar donde faltan combinaciones.
5. Analizar maíz y agave por separado, salvo que el diseño y la pregunta justifiquen un modelo conjunto con interacción de cultivo.

### Hipótesis de que el suelo no afecta

La proporción de suelo donante sí varía en el diseño, por lo que se puede probar si afecta la respuesta o modifica el efecto del frass. Un resultado no significativo no demuestra ausencia de efecto. Para respaldar que la diferencia es suficientemente pequeña se necesita definir previamente un margen de equivalencia agronómicamente irrelevante y evaluar si el intervalo de confianza queda dentro de ese margen. La prueba TOST es un enfoque para pruebas de equivalencia. [Documentación de TOST en statsmodels](https://www.statsmodels.org/stable/generated/statsmodels.stats.weightstats.ttost_paired.html)

Si el diseño tiene bloques o réplicas que deben modelarse como grupos, un modelo mixto puede incluir efectos fijos de suelo, dosis y tipo de frass, y un efecto aleatorio para bloque/réplica. La estructura aleatoria debe corresponder al diseño real; los modelos mixtos permiten separar efectos fijos y variación por grupos. [Documentación de modelos mixtos en statsmodels](https://www.statsmodels.org/stable/mixed_linear.html)

### Gráficas recomendadas para el análisis final

- Puntos individuales por dosis, con medias e intervalos de confianza, en paneles por proporción de suelo y color por tipo de frass.
- Cambio de materia orgánica desde antes hasta después por dosis y tipo de frass.
- Gráfica de interacción entre dosis de frass y proporción de suelo.
- Diferencias respecto al control con sus intervalos de confianza y, para la hipótesis de ausencia de efecto, los márgenes de equivalencia predefinidos.
- Trayectorias por fecha para variables de crecimiento del maíz, tratando cada planta como unidad experimental y las mediciones repetidas como observaciones correlacionadas.

## 10. Archivos generados

En `analisis_spad/`:

- `comparacion_SPAD.html`: resumen HTML con gráfica y resultados por tratamiento.
- `comparacion_SPAD_vs_control.png`: diferencias SPAD respecto al control equivalente.
- `puntos_SPAD_por_dosis.png`: puntos individuales y resumen SPAD por dosis.
- `porcentaje_plantas_por_concentracion.png`: cobertura y porcentaje de plantas con SPAD por dosis y suelo donante.
- `IDs_tratamientos_SPAD.csv`: relación de cada planta con su tratamiento y comparación con el control.
- `resumen_vs_control.csv`: resultados resumidos por combinación de tratamiento.
- `datos_grafica_SPAD.csv`: datos individuales representados en la gráfica SPAD por dosis.
- `conteo_plantas_por_sustrato_y_dosis.csv`: cantidad de plantas asignadas y con lectura SPAD por combinación.
- `plantilla_materia_organica_antes_despues.csv`: plantilla para futuras mediciones de materia orgánica.

En la carpeta del proyecto:

- `vista_previa.html`: vista previa de las primeras 20 filas de las hojas de datos, excluyendo la hoja de información personal.
- `Informe_trabajo_agroecologia.md`: este informe.

## 11. Conclusión

Con los datos actuales se puede comparar el SPAD del maíz entre tratamientos y controles equivalentes y explorar cómo cambia con la dosis de frass. Algunas dosis altas de frass seco muestran promedios SPAD mayores que sus controles. Sin embargo, todavía no se puede afirmar que aumentó la materia orgánica o que mejoró la calidad del suelo porque no hay mediciones directas del suelo antes y después.

Los pasos necesarios para responder la hipótesis con mayor solidez son registrar indicadores directos del suelo, completar la cosecha, confirmar la estructura de bloques y réplicas, y luego estimar los efectos con intervalos de confianza y pruebas acordes a las hipótesis. Para afirmar que la proporción de suelo tiene un efecto despreciable, se debe plantear una prueba de equivalencia con un margen práctico y suficiente número de réplicas.
