"""Entrena y compara modelos supervisados; guarda modelo.pkl y vectorizador.pkl."""
import json, joblib, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_predict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV
from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.base import clone
from sklearn.metrics import f1_score, classification_report, confusion_matrix, ConfusionMatrixDisplay
from preprocesamiento import limpiar_texto

import os; os.makedirs("figuras", exist_ok=True)
SEED = 42
df = pd.read_csv("data/corpus_upq.csv")
df["limpio"] = df["texto"].apply(limpiar_texto)
X_tr, X_te, y_tr, y_te = train_test_split(df["limpio"], df["intencion"], test_size=0.2,
                                          stratify=df["intencion"], random_state=SEED)
vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True)
Xtr, Xte = vec.fit_transform(X_tr), vec.transform(X_te)

modelos = {
    "Regresión Logística": LogisticRegression(C=30, max_iter=2000),
    "SVM lineal (calibrado)": CalibratedClassifierCV(LinearSVC(C=1.0), cv=3),
    "Naive Bayes": MultinomialNB(alpha=0.1),
    "KNN (k=3, coseno)": KNeighborsClassifier(n_neighbors=3, metric="cosine", weights="distance"),
}
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
res, preds = {}, {}
for n, m in modelos.items():
    cvf1 = cross_val_predict(m, Xtr, y_tr, cv=cv)
    m.fit(Xtr, y_tr); p = m.predict(Xte); preds[n] = p
    res[n] = dict(cv_f1_macro=f1_score(y_tr, cvf1, average="macro"),
                  test_f1_macro=f1_score(y_te, p, average="macro"),
                  test_f1_weighted=f1_score(y_te, p, average="weighted"),
                  test_acc=float((p == y_te).mean()))
tabla = pd.DataFrame(res).T.round(4); print(tabla)

mejor = tabla["cv_f1_macro"].idxmax(); print("MEJOR:", mejor)
for i, (n, p) in enumerate(preds.items()):
    print("\n==", n); print(classification_report(y_te, p, zero_division=0))
    fig, ax = plt.subplots(figsize=(9, 8))
    ConfusionMatrixDisplay.from_predictions(y_te, p, ax=ax, xticks_rotation=90, colorbar=False, cmap="Blues")
    ax.set_title(f"Matriz de confusión – {n}"); plt.tight_layout()
    plt.savefig(f"figuras/cm_{i+1}_{['lr','svm','nb','knn'][i]}.png", dpi=110); plt.close()

# fuera de dominio para calibrar umbral
ood = ["¿Quién ganó el mundial de futbol?","dame una receta de pozole","¿Cuál es la capital de Francia?","¿Cómo se programa en Java?",
"¿Qué clima hace mañana?","cuéntame un chiste","¿Cuánto cuesta un iPhone?","¿Quién es el presidente de Estados Unidos?",
"¿Dónde puedo comprar tenis?","¿Cómo bajo de peso?","traduce hello world al francés","¿Cuándo es el próximo concierto en Querétaro?",
"¿Qué películas hay en el cine?","¿Cómo se hace un pastel de chocolate?","¿Cuál es la mejor marca de celulares?","explícame la teoría de la relatividad",
"¿A qué hora abre el Costco?","¿Cómo saco la licencia de manejar?","¿Qué es el bitcoin?","¿Cuál es el mejor equipo de la liga mx?"]
Xo = vec.transform([limpiar_texto(t) for t in ood])
mm = modelos[mejor]
conf_in = mm.predict_proba(Xte).max(1); conf_out = mm.predict_proba(Xo).max(1)
barrido = []
for u in np.arange(0.20, 0.81, 0.05):
    barrido.append(dict(umbral=round(float(u),2), in_dominio_aceptadas=float((conf_in>=u).mean()),
                        fuera_dominio_rechazadas=float((conf_out<u).mean())))
bar = pd.DataFrame(barrido); print(bar.round(3).to_string(index=False))
bar["j"] = bar.in_dominio_aceptadas + bar.fuera_dominio_rechazadas
umbral = float(bar.loc[bar.j.idxmax(), "umbral"]); print("UMBRAL:", umbral)

# modelo final: reentrenar con TODO el corpus
vec_f = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True).fit(df["limpio"])
final = clone(modelos[mejor]).fit(vec_f.transform(df["limpio"]), df["intencion"])
joblib.dump(final, "modelo.pkl"); joblib.dump(vec_f, "vectorizador.pkl")
resp = df.drop_duplicates("intencion").set_index("intencion")["respuesta"].to_dict()
json.dump({"umbral": umbral, "modelo": mejor, "respuestas": resp}, open("config.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
tabla.to_csv("resultados_modelos.csv")
