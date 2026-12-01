import re, unicodedata

def limpiar_texto(t: str) -> str:
    """minusculas, sin acentos, sin signos, espacios normalizados"""
    t = str(t).lower()
    t = unicodedata.normalize("NFD", t)
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-z0-9ñ\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()
