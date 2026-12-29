# Assistant IA avec recherche web

Assistant en ligne de commande qui recherche le web avec DuckDuckGo, puis transmet la question et les résultats à Kimi via l’API compatible OpenAI de Moonshot.

## Prérequis

- Python 3.10 ou plus récent
- Une clé API Moonshot/Kimi
- Une connexion Internet

## Installation

Depuis ce dossier :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Configuration

Crée un fichier `.env` dans ce dossier :

```env
MOONSHOT_API_KEY=ta_cle_api
MOONSHOT_BASE_URL=https://api.moonshot.ai/v1
KIMI_MODEL=kimi-k3.1-pro
```

Ne partage pas ce fichier et ne publie pas ta clé API.

## Lancement

```powershell
python main.py
```

Saisis une question après l’invite `You:`. Tape `exit` ou `quit` pour fermer l’assistant. La réponse est basée sur les résultats de recherche transmis à Kimi.

## Dépannage

- Une erreur de clé indique que `MOONSHOT_API_KEY` manque ou est invalide.
- Une erreur DNS ou réseau peut empêcher DuckDuckGo ou Moonshot d’être accessible.
- Si le modèle n’est pas disponible pour ton compte, ajuste `KIMI_MODEL` dans `.env`.
