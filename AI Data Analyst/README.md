# Personal AI Data Analyst

Application Streamlit pour explorer un fichier CSV, Excel ou JSON. Elle affiche un aperçu des données, propose des analyses adaptées aux colonnes détectées et exécute des analyses intégrées ou du code généré par Kimi pour une demande personnalisée.

## Prérequis

- Python 3.10 ou plus récent
- Une clé API Moonshot/Kimi pour les demandes personnalisées

## Installation

Depuis ce dossier :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

`openpyxl` sert à lire les fichiers `.xlsx`. `scipy` est utilisé par l’analyse des anomalies.

## Configuration de Kimi

Crée un fichier `.env` dans ce dossier :

```env
MOONSHOT_API_KEY=ta_cle_api
```

L’application utilise `kimi-k3.1-pro` par défaut. La clé doit rester privée.

## Lancement

```powershell
streamlit run app.py
```

Ouvre l’adresse locale indiquée par Streamlit, charge un fichier puis sélectionne une suggestion ou saisis ta propre demande. Active **Use Kimi for custom prompts** pour demander à Kimi de générer du code Python pour les demandes non prises en charge par les règles intégrées.

## Fichiers

- `app.py` : interface Streamlit, import de fichier et affichage des résultats.
- `main.py` : chargement des données, suggestions, conversion déterministe des prompts, exécution d’analyse et appel à Kimi.

## Formats acceptés

- CSV (`.csv`)
- Excel (`.xls`, `.xlsx`)
- JSON (`.json`)

Les demandes personnalisées envoyées à Kimi produisent du code Python exécuté par l’application sur le DataFrame chargé. Utilise des fichiers et des demandes de confiance.
