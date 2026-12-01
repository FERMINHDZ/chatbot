"""Chat de preguntas frecuentes de la UPQ (Streamlit).
Solo: carga modelo -> recibe texto -> aplica fallback por umbral -> responde."""
import json, joblib, streamlit as st
from preprocesamiento import limpiar_texto

EQUIPO = "Integrantes: (escribe aquí los nombres del equipo)"
AZUL, ROJO, BLANCO = "#0B3C8C", "#D62828", "#FFFFFF"
AVATAR = {"assistant": ":material/school:", "user": ":material/person:"}
BIENVENIDA = "¡Hola! Pregúntame sobre ubicación, carreras, admisión, becas, trámites o contacto de la UPQ."
RAPIDAS = ["¿Dónde está la UPQ?", "¿Qué ingenierías hay?", "¿Cómo solicito una beca?", "¿Cuál es el teléfono?"]

# Paletas: azul, rojo y blanco en modo claro / oscuro
CLARO = dict(fondo="#FFFFFF", texto="#10294B", suave="#5B6B85", burbuja="#EAF1FB", burbuja_user="#FDECEC",
             entrada="#F3F7FD", borde="#B9CBEA", enlace="#0B3C8C", lateral="#0B3C8C", banner="#0B3C8C", banner2="#1F5FBF")
OSCURO = dict(fondo="#0B1220", texto="#E8EEF9", suave="#9FB0CC", burbuja="#14284D", burbuja_user="#3A1620",
              entrada="#16213A", borde="#2D4A7C", enlace="#8FB8FF", lateral="#08224F", banner="#0A2A66", banner2="#123F8F")

@st.cache_resource
def cargar():
    modelo = joblib.load("modelo.pkl")
    vec = joblib.load("vectorizador.pkl")
    cfg = json.load(open("config.json", encoding="utf-8"))
    return modelo, vec, cfg

modelo, vec, cfg = cargar()
FALLBACK = ("Lo siento, no estoy seguro de haber entendido tu pregunta. Puedes reformularla o "
            "consultar https://www.upq.mx o llamar al (442) 101 9000.")

def responder(texto, umbral):
    x = vec.transform([limpiar_texto(texto)])
    prob = modelo.predict_proba(x)[0]
    i = prob.argmax(); intencion, conf = modelo.classes_[i], float(prob[i])
    if conf < umbral:
        return FALLBACK, intencion, conf, True
    return cfg["respuestas"][intencion], intencion, conf, False

def estilo(p):
    return f"""
<style>
.stApp {{ background-color: {p['fondo']}; }}

/* Barra superior: botones Deploy y menu visibles */
header[data-testid="stHeader"] {{ background: {p['fondo']}; }}
header[data-testid="stHeader"] *, [data-testid="stToolbar"] * {{ color: {p['texto']} !important; fill: {p['texto']} !important; }}

/* Banner */
.banner {{
    background: linear-gradient(90deg, {p['banner']} 0%, {p['banner2']} 100%);
    border-bottom: 6px solid {ROJO}; padding: 22px 26px; border-radius: 14px; margin-bottom: 18px;
    box-shadow: 0 4px 14px rgba(11,60,140,.25);
}}
.banner h1 {{ color: {BLANCO}; margin: 0; font-size: 1.9rem; }}
.banner p  {{ color: #D6E4FA; margin: 4px 0 0 0; font-size: 0.95rem; }}

/* Barra lateral */
[data-testid="stSidebar"] {{ background-color: {p['lateral']}; }}
[data-testid="stSidebar"] * {{ color: {BLANCO} !important; }}
[data-testid="stSidebar"] .stButton button {{
    background: rgba(255,255,255,.14); border: 1px solid rgba(255,255,255,.55);
    border-radius: 10px; width: 100%; justify-content: flex-start;
}}
[data-testid="stSidebar"] .stButton button:hover {{ background: rgba(255,255,255,.28); }}
.st-key-limpiar button {{ background: {ROJO} !important; border: none !important; justify-content: center !important; font-weight: 600; }}

/* Burbujas */
[data-testid="stChatMessage"] {{
    background-color: {p['burbuja']}; border-left: 5px solid {AZUL};
    border-radius: 12px; padding: 12px 14px; box-shadow: 0 1px 4px rgba(0,0,0,.12);
}}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {{
    background-color: {p['burbuja_user']}; border-left: 5px solid {ROJO};
}}
[data-testid="stChatMessage"] p, [data-testid="stChatMessage"] li {{ color: {p['texto']}; }}
[data-testid="stChatMessage"] a {{ color: {p['enlace']}; }}
[data-testid="stCaptionContainer"] {{ color: {p['suave']}; }}
[data-testid="stChatMessageAvatarAssistant"] {{ background-color: {AZUL}; color: {BLANCO}; }}
[data-testid="stChatMessageAvatarUser"] {{ background-color: {ROJO}; color: {BLANCO}; }}

/* Zona de escritura (abajo) */
[data-testid="stBottom"], [data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] {{ background: {p['fondo']} !important; }}
[data-testid="stChatInput"] {{ background: {p['entrada']}; border: 1.5px solid {p['borde']}; border-radius: 12px; }}
[data-testid="stChatInput"] textarea {{ background: transparent; color: {p['texto']}; }}
[data-testid="stChatInput"] textarea::placeholder {{ color: {p['suave']}; opacity: 1; }}
[data-testid="stChatInputSubmitButton"] {{ background-color: {ROJO}; color: {BLANCO}; border-radius: 8px; }}
[data-testid="stChatInputSubmitButton"] svg {{ fill: {BLANCO}; color: {BLANCO}; }}
</style>
"""

st.set_page_config(page_title="Asistente UPQ", page_icon=":material/school:")
st.markdown(estilo(OSCURO if st.session_state.get("oscuro", False) else CLARO), unsafe_allow_html=True)

st.markdown(
    f"""<div class="banner"><h1><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="34" height="34" fill="#FFFFFF" style="vertical-align:-6px;margin-right:10px"><path d="M12 3 1 9l11 6 9-4.91V17h2V9L12 3zM5 13.18v4L12 21l7-3.82v-4L12 17l-7-3.82z"/></svg>Asistente virtual UPQ</h1>
    <p>Preguntas frecuentes de la Universidad Politécnica de Querétaro · modelo local de ML (TF-IDF + {cfg["modelo"]})</p></div>""",
    unsafe_allow_html=True)

if "msgs" not in st.session_state:
    st.session_state.msgs = [{"role": "assistant", "content": BIENVENIDA}]

with st.sidebar:
    st.markdown("### :material/settings: Opciones")
    st.toggle("Modo oscuro", key="oscuro")
    umbral = st.slider("Umbral de confianza", 0.1, 0.9, float(cfg["umbral"]), 0.05)
    mostrar = st.checkbox("Mostrar intención y confianza", value=True)
    st.markdown("**Preguntas rápidas:**")
    for i, txt in enumerate(RAPIDAS):
        if st.button(txt, key=f"rapida{i}", icon=":material/help:"):
            st.session_state.rapida = txt
    if st.button("Limpiar chat", key="limpiar", icon=":material/delete:"):
        st.session_state.msgs = [{"role": "assistant", "content": BIENVENIDA}]
    st.caption(EQUIPO)

for m in st.session_state.msgs:
    with st.chat_message(m["role"], avatar=AVATAR[m["role"]]):
        st.markdown(m["content"])
        if mostrar and m.get("meta"): st.caption(m["meta"])

q = st.chat_input("Escribe tu pregunta…") or st.session_state.pop("rapida", None)
if q:
    st.session_state.msgs.append({"role": "user", "content": q})
    with st.chat_message("user", avatar=AVATAR["user"]): st.markdown(q)
    r, intent, conf, fb = responder(q, umbral)
    meta = f"{':material/warning: fallback · ' if fb else ''}intención más probable: {intent} · confianza: {conf:.0%}"
    st.session_state.msgs.append({"role": "assistant", "content": r, "meta": meta})
    with st.chat_message("assistant", avatar=AVATAR["assistant"]):
        st.markdown(r)
        if mostrar: st.caption(meta)
        