# Agent de recherche et de rédaction

Ce projet utilise LangGraph pour enchaîner deux étapes : rechercher des informations sur un sujet avec DuckDuckGo, puis demander à un modèle Kimi de rédiger un article de blog à partir des résultats.

## Prérequis

- Python 3.10 ou plus récent
- Une clé API Moonshot/Kimi
- Une connexion Internet pour la recherche et l’appel au modèle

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

Garde la clé privée et ne la publie pas dans un dépôt de code.

## Lancement

```powershell
python main.py
```

Le sujet d’exemple est défini dans le bloc principal de `main.py`. Modifie-le pour lancer la recherche et la rédaction sur un autre thème.

## Étapes de l’agent

```text
Sujet → recherche DuckDuckGo → résultats de recherche → rédaction par Kimi → article
```

Les résultats web sont fournis au modèle comme contexte. La qualité et l’actualité de l’article dépendent des pages renvoyées par le moteur de recherche.
