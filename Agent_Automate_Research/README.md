# Agent de recherche automatisée

Petit agent Python qui recherche des pages avec DuckDuckGo, extrait leur texte, classe les passages selon leur proximité sémantique avec la question, puis compose un résumé extractif avec les phrases les plus pertinentes.

## Fonctionnement

1. Recherche jusqu’à six pages web.
2. Télécharge les pages HTML et extrait le texte des paragraphes.
3. Découpe le texte en passages d’environ 120 mots.
4. Calcule des embeddings avec `all-MiniLM-L6-v2` et classe les passages par similarité cosinus.
5. Assemble les trois phrases les mieux classées et conserve leurs URL comme sources.

## Prérequis

- Python 3.10 ou plus récent
- Une connexion Internet pour la recherche, le téléchargement des pages et le premier téléchargement du modèle d’embeddings

## Installation

Depuis ce dossier, crée puis active un environnement virtuel, et installe les dépendances :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Lancement

```powershell
python main.py
```

Le script lance une question d’exemple définie à la fin de `main.py`. Pour poser une autre question, modifie la valeur de `q` dans le bloc `if __name__ == "__main__"`.

## Réglages

Les constantes en haut de `main.py` contrôlent le nombre de résultats web, le nombre de passages gardés par page, le modèle d’embeddings, le nombre de passages finaux, le nombre de phrases du résumé et le délai maximal des requêtes.

## Limites

- Certaines pages bloquent les requêtes automatisées ou ne publient pas leur contenu dans des paragraphes HTML.
- Le résumé est extractif : il sélectionne des phrases existantes et ne les reformule pas.
- Les erreurs de téléchargement d’une page sont ignorées afin de continuer avec les autres résultats.
