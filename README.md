# QuizIA SN — Générateur de QCM pédagogiques avec Gemini

## Objectif
Générer automatiquement un QCM de 5 questions avec réponses et explications à partir d'un sujet et d'un niveau, puis produire une fiche HTML imprimable.

## Stack
Python · API Google Gemini (`google-genai`) · HTML/CSS · `python-dotenv`

## Configuration
1. Créer un fichier `.env` à la racine :
   ```env
   GEMINI_API_KEY=ta_cle_api