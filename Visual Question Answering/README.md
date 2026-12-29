# Visual Question Answering

Application Gradio qui prend une image et une question en entrée, puis utilise le modèle ViLT `dandelin/vilt-b32-finetuned-vqa` pour produire une réponse courte.

## Prérequis

- Python 3.10 ou plus récent
- Une connexion Internet au premier lancement pour télécharger le modèle Hugging Face
- De la mémoire suffisante pour charger le modèle PyTorch

## Installation

Depuis ce dossier :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Lancement

```powershell
python main.py
```

Gradio affiche l’interface locale. Dépose une image, pose une question et consulte la réponse. Le script actuel active aussi le partage Gradio avec `share=True`, ce qui crée un lien temporaire accessible à d’autres personnes pendant que l’application tourne.

## Modèle

Le processor prépare l’image et le texte ensemble. Le modèle calcule des scores pour les réponses possibles et l’application renvoie l’étiquette ayant le score le plus élevé. Ce modèle VQA est entraîné pour l’anglais ; les questions en anglais donnent généralement de meilleurs résultats.

## Dépannage

- Le premier démarrage peut prendre du temps pendant le téléchargement du modèle.
- En cas d’erreur de mémoire, ferme les applications gourmandes ou utilise un environnement avec davantage de mémoire.
- Vérifie que `processor` est chargé avec `ViltProcessor.from_pretrained(...)` et `model` avec `ViltForQuestionAnswering.from_pretrained(...)`.
