# Asistente virtual UPQ — Clasificación de intenciones con aprendizaje supervisado

Chatbot de preguntas frecuentes de la **Universidad Politécnica de Querétaro (UPQ)**. Clasifica la pregunta del usuario en una de 16 intenciones con TF-IDF + un modelo supervisado y devuelve la respuesta oficial asociada. Si la confianza es baja, responde con un **fallback**. Todo corre localmente (scikit-learn + Streamlit); sin APIs ni servicios en la nube.

**Integrantes:** _(nombres del equipo)_ · **Materia:** _(materia / grupo)_

## Estructura
| Archivo | Descripción |
|---|---|
| `data/corpus_upq.csv` | Corpus: columnas `texto`, `intencion`, `respuesta` (16 intenciones × 24 variantes = 384 filas) |
| `crear_corpus.py` | Script que genera el CSV |
| `preprocesamiento.py` | Limpieza de texto (minúsculas, sin acentos ni signos) |
| `entrenamiento_modelo_upq.ipynb` | Ciclo completo: carga, limpieza, TF-IDF, comparativa de 4 algoritmos, matrices de confusión, F1, umbral |
| `entrenar.py` | Mismo entrenamiento en script; genera `modelo.pkl`, `vectorizador.pkl`, `config.json`, `figuras/` |
| `modelo.pkl`, `vectorizador.pkl` | Artefactos entrenados |
| `config.json` | Umbral de confianza, nombre del modelo y respuestas por intención |
| `app.py` | Interfaz de chat en Streamlit |

## Cómo ejecutarlo (paso a paso)
```bash
# 1. Clonar y entrar al repositorio
git clone <URL_DEL_REPOSITORIO>
cd upq-chatbot

# 2. Crear y activar entorno virtual
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. (Opcional) Regenerar el corpus
python crear_corpus.py

# 5. Entrenar y evaluar (genera los .pkl y las matrices en figuras/)
python entrenar.py
#    o abrir el notebook: jupyter notebook entrenamiento_modelo_upq.ipynb  (Run All)

# 6. Levantar la interfaz
streamlit run app.py
```
Se abre en http://localhost:8501.

## Metodología
- **Corpus:** 16 intenciones (ubicación, contacto, oferta educativa, ingenierías, licenciaturas, posgrados, admisión, becas, trámites escolares, vinculación con la industria, historia, pase directo, titulación, y saludo/despedida/agradecimiento).
- **Preprocesamiento:** minúsculas, eliminación de acentos y puntuación.
- **Vectorización:** TF-IDF con n-gramas de caracteres (2–5, `char_wb`, `sublinear_tf`).
- **Evaluación:** partición estratificada 80/20 + validación cruzada de 5 pliegues, mismo procedimiento para todos los modelos.
- **Modelos comparados:** Regresión Logística, SVM lineal (calibrado), Naive Bayes multinomial, KNN.

| Modelo | F1 macro (CV) | F1 macro (prueba) | Accuracy (prueba) |
|---|---|---|---|
| **Regresión Logística** | 0.830 | 0.843 | 0.857 |
| SVM lineal (calibrado) | 0.826 | 0.843 | 0.857 |
| Naive Bayes | 0.748 | 0.800 | 0.818 |
| KNN (k=3) | 0.672 | 0.697 | 0.714 |

**Modelo elegido: Regresión Logística.** Empata con SVM en F1, pero entrega probabilidades nativas (necesarias para el umbral del fallback), es rápida y fácil de interpretar. Las matrices de confusión están en el notebook y en `figuras/`.

## Fallback
Si la probabilidad máxima del modelo es menor que el umbral (0.50, elegido con preguntas fuera de dominio no vistas), el chat responde que no entendió y sugiere upq.mx / (442) 101 9000. El umbral se puede mover en la barra lateral de la app.

## Limitaciones
- Corpus pequeño y redactado por el equipo; las respuestas deben mantenerse al día con https://www.upq.mx.
- Intenciones cercanas (admisión, oferta educativa, historia) se confunden entre sí.
- Las variantes por intención son parecidas entre sí; con más preguntas reales de estudiantes el modelo generalizaría mejor.
