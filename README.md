# AI Agents Lab

Collection de projets Python autour des agents IA, de la recherche web, du RAG, de l’analyse de données, de la voix et de la génération d’images.

**Nom suggéré pour le dépôt GitHub : `ai-agents-lab`**

## Projets

| Dossier | Projet | Lancement |
| --- | --- | --- |
| Racine | Agentic RAG : questions-réponses sur des documents PDF avec Kimi | `python main.py` |
| `Agent_Automate_Research/` | Recherche web, classement sémantique et résumé extractif | `python main.py` |
| `Agent_system/` | Recherche web suivie de rédaction d’article avec LangGraph et Kimi | `python main.py` |
| `AI Assistant/` | Assistant texte avec recherche web et Kimi | `python main.py` |
| `AI Data Analyst/` | Tableau de bord Streamlit pour analyser CSV, Excel et JSON | `streamlit run app.py` |
| `AI Image Generation/` | Génération d’une image avec Stable Diffusion | `python main.py` |
| `Visual Question Answering/` | Questions-réponses sur une image avec ViLT et Gradio | `python main.py` |
| `Voice_AI_Assistant/` | Assistant vocal avec reconnaissance vocale, Kimi et synthèse vocale | `python main.py` |

Chaque dossier de projet contient son propre `README.md` et son `requirements.txt`. Installe les dépendances depuis le dossier du projet concerné.

## Prérequis communs

- Python 3.10 ou plus récent
- Git, pour cloner le dépôt
- Une connexion Internet pour les APIs, la recherche web et le téléchargement des modèles
- Une clé Moonshot/Kimi pour les projets qui appellent Kimi

## Installer un projet

Exemple pour l’assistant texte sous Windows PowerShell :

```powershell
cd "AI Assistant"
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Répète l’installation dans le dossier du projet voulu. Certains projets de vision et d’embeddings téléchargent des modèles lors de leur première exécution et peuvent demander beaucoup de mémoire ou d’espace disque.

## Configurer les projets Kimi

Dans le dossier du projet concerné, crée un fichier `.env` avec les variables nécessaires, par exemple :

```env
MOONSHOT_API_KEY=ta_cle_api
MOONSHOT_BASE_URL=https://api.moonshot.ai/v1
KIMI_MODEL=kimi-k3.1-pro
```

Ne publie pas les clés API. Le fichier `.gitignore` à la racine ignore déjà les fichiers `.env`.

## Projet RAG à la racine

Le projet racine charge les PDF placés dans `data/`, les découpe en passages, les indexe avec Chroma et utilise Kimi pour répondre aux questions. Installe ses dépendances depuis la racine :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Ajoute tes PDF dans `data/`, configure `.env` à la racine, puis lance :

```powershell
python main.py
```

## Organisation

```text
.
├── Agent_Automate_Research/
├── Agent_system/
├── AI Assistant/
├── AI Data Analyst/
├── AI Image Generation/
├── Visual Question Answering/
├── Voice_AI_Assistant/
├── data/                    # PDF du projet RAG racine
├── main.py                  # Agentic RAG
├── requirements.txt         # Dépendances du RAG racine
└── README.md
```
