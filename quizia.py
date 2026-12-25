import os
import json
from pathlib import Path
from google import genai

def generer_qcm(sujet: str, niveau: str = "collège") -> dict:
    prompt = f"""
Tu es professeur. Génère un QCM de 5 questions pour un niveau {niveau} sur le sujet : {sujet}.
Réponds STRICTEMENT en JSON avec cette structure :
{{
  "sujet": "...",
  "niveau": "...",
  "questions": [
    {{
      "question": "...",
      "options": ["A...", "B...", "C...", "D..."],
      "bonne_reponse": "A",
      "explication": "..."
    }}
  ]
}}
"""
    api_key = os.getenv("GEMINI_API_KEY", "")
    if not api_key:
        # Mode démo sans clé API
        return {
            "sujet": sujet,
            "niveau": niveau,
            "questions": [
                {
                    "question": f"[DÉMO] Question 1 sur {sujet}",
                    "options": ["A. Option 1", "B. Option 2", "C. Option 3", "D. Option 4"],
                    "bonne_reponse": "A",
                    "explication": "Réponse de démonstration sans appel API."
                }
            ]
        }

    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    text = response.text.strip()
    # Nettoyer les éventuels backticks Markdown
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)


def generer_html(qcm: dict, fichier: str = "qcm.html"):
    html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>QCM — {qcm['sujet']}</title>
<style>
  body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 30px auto; }}
  h1 {{ color: #1f4e79; }}
  .question {{ margin-bottom: 18px; padding: 10px; border: 1px solid #ccc; }}
  .explication {{ color: #555; font-size: 0.9em; margin-top: 5px; }}
</style>
</head>
<body>
  <h1>QCM : {qcm['sujet']} ({qcm['niveau']})</h1>
"""
    for i, q in enumerate(qcm["questions"], 1):
        html += f'<div class="question"><strong>Q{i}. {q["question"]}</strong><ul>'
        for opt in q["options"]:
            html += f"<li>{opt}</li>"
        html += f'</ul><div class="explication">Réponse : {q["bonne_reponse"]} — {q["explication"]}</div></div>'
    html += "</body></html>"
    Path(fichier).write_text(html, encoding="utf-8")
    return fichier


if __name__ == "__main__":
    sujet = input("Sujet du QCM : ")
    niveau = input("Niveau (ex: 3e, Terminale) : ") or "collège"
    qcm = generer_qcm(sujet, niveau)
    fichier = generer_html(qcm)
    print(f"Fiche QCM générée : {fichier}")