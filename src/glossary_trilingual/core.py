
"""Trilingual science glossary core: completeness across EN/PT/ES."""
import json, unicodedata
DEMO_INPUT = json.loads(r"""[{"field": "Physics", "en": "entropy", "pt": "entropia", "es": "entropía", "definition_en": "Measure of disorder / unavailable energy", "definition_pt": "Medida de desordem / energia indisponível", "definition_es": "Medida del desorden / energía no disponible"}, {"field": "Biology", "en": "photosynthesis", "pt": "fotossíntese", "es": "fotosíntesis", "definition_en": "Plants convert light into chemical energy", "definition_pt": "Plantas convertem luz em energia química", "definition_es": "Las plantas convierten luz en energía química"}, {"field": "Chemistry", "en": "catalyst", "pt": "catalisador", "es": "catalizador", "definition_en": "Speeds a reaction without being consumed", "definition_pt": "Acelera uma reação sem ser consumido", "definition_es": "Acelera una reacción sin consumirse"}, {"field": "Earth", "en": "watershed", "pt": "bacia hidrográfica", "es": "cuenca hidrográfica", "definition_en": "Land draining into one river system", "definition_pt": "Área que drena para um sistema fluvial", "definition_es": "Territorio que drena a un sistema fluvial"}, {"field": "Computing", "en": "algorithm", "pt": "algoritmo", "es": "algoritmo", "definition_en": "Finite step-by-step procedure", "definition_pt": "Procedimento finito passo a passo", "definition_es": "Procedimiento finito paso a paso"}]""")
LANGS = ("en", "pt", "es")

def _fold(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(c))

def analyze(data):
    raw = data if isinstance(data, list) else (data.get("items") if isinstance(data, dict) else None)
    if isinstance(data, dict) and "query" in data:
        q = _fold(str(data.get("query", "")))
        raw = [t for t in DEMO_INPUT if q in _fold(json.dumps(t, ensure_ascii=False))] if q else DEMO_INPUT
    if not raw:
        raise ValueError("expected a non-empty JSON array of glossary terms (or {\"query\": \"...\"})")
    items = []
    for t in raw:
        if not isinstance(t, dict) or not t.get("en"):
            raise ValueError("each term needs at least the English term 'en'")
        present = sum(1 for lg in LANGS if str(t.get(lg, "")).strip())
        defined = sum(1 for lg in LANGS if str(t.get("definition_" + lg, "")).strip())
        score = round((present + defined) / 6 * 100)
        items.append({
            "name": f"{t.get('en','')} · {t.get('pt','—')} · {t.get('es','—')}",
            "category": t.get("field", "General"), "score": score,
            "detail": f"EN: {t.get('definition_en','')} | PT: {t.get('definition_pt','')} | ES: {t.get('definition_es','')}",
            "en": t.get("en", ""), "pt": t.get("pt", ""), "es": t.get("es", ""),
            "languages_present": present, "definitions_present": defined})
    items.sort(key=lambda x: (-x["score"], x["en"]))
    cats = {}
    for it in items:
        cats[it["category"]] = cats.get(it["category"], 0) + 1
    return {"total": len(items),
            "average_score": round(sum(i["score"] for i in items) / len(items), 1),
            "top": items[0]["name"], "categories": cats, "items": items,
            "complete_terms": sum(1 for i in items if i["score"] == 100)}

def demo():
    return analyze(DEMO_INPUT)

def chart():
    d = demo(); h = 90 + len(d["items"]) * 44
    esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{h}" viewBox="0 0 860 {h}"><rect width="860" height="{h}" fill="#0b1220"/><text x="36" y="48" font-family="sans-serif" font-size="28" font-weight="bold" fill="#fff">ARA 1698 · trilingual completeness %</text>']
    for i, it in enumerate(d["items"]):
        y = 78 + i * 44; w = round(it["score"] / 100 * 520)
        out.append(f'<text x="36" y="{y+17}" font-family="sans-serif" font-size="16" fill="#cbd5e1">{esc(it["en"])}</text><rect x="300" y="{y}" width="{w}" height="24" rx="8" fill="#fbbf24"/><text x="{312+w}" y="{y+17}" font-family="sans-serif" font-size="16" fill="#fff">{it["score"]}</text>')
    return "".join(out) + "</svg>\n"
