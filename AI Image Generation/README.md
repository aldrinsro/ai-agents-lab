# Génération d’images avec Stable Diffusion

Ce script charge Stable Diffusion 1.5 avec Diffusers, génère une image à partir d’un prompt et l’enregistre sous `generated_image.png`.

## Prérequis

- Python 3.10 ou plus récent
- Un GPU NVIDIA compatible est recommandé. Le script peut aussi fonctionner sur CPU, mais la génération sera plus lente.
- De l’espace disque pour les poids du modèle, téléchargés au premier lancement

## Installation

Depuis ce dossier :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Installe une version de PyTorch adaptée à ton matériel si la version obtenue par l’installation standard ne prend pas en charge ton GPU.

## Lancement

```powershell
python main.py
```

L’image est enregistrée dans le dossier courant sous `generated_image.png`. Le prompt, le prompt négatif, la taille, le nombre d’étapes et la graine aléatoire se règlent dans `main.py`.

## Réglages utiles

- `prompt` décrit l’image souhaitée.
- `negative_prompt` indique les éléments à éviter.
- `num_inference_steps` règle le nombre d’étapes de génération.
- `height` et `width` règlent la résolution.
- `manual_seed` rend la génération reproductible pour les mêmes réglages et le même environnement.
