# Assistant vocal IA

Assistant en ligne de commande qui capte une question au microphone, la transcrit avec le service Google Speech Recognition, demande une réponse à Kimi et la lit à voix haute avec `pyttsx3`.

## Prérequis

- Python 3.10 ou plus récent
- Un microphone fonctionnel
- Une clé API Moonshot/Kimi
- Une connexion Internet pour la reconnaissance vocale et l’API Kimi

## Installation

Depuis ce dossier :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

`SpeechRecognition` peut aussi nécessiter PyAudio pour accéder au microphone. Si l’installation de PyAudio échoue sous Windows, installe une version de roue compatible avec ta version de Python et ton architecture.

## Configuration

Crée un fichier `.env` dans ce dossier :

```env
MOONSHOT_API_KEY=ta_cle_api
MOONSHOT_BASE_URL=https://api.moonshot.ai/v1
KIMI_MODEL=kimi-k3.1-pro
```

Garde la clé API privée.

## Lancement

```powershell
python main.py
```

Parle après le message d’écoute. L’assistant transcrit la phrase, obtient une réponse de Kimi puis la prononce. Le code écoute une nouvelle entrée dans sa boucle principale ; utilise `Ctrl+C` pour arrêter le programme.

## Dépannage

- Vérifie les permissions du microphone et le périphérique d’entrée Windows.
- La transcription dépend du service Google et nécessite une connexion Internet.
- En cas d’erreur API, vérifie `MOONSHOT_API_KEY`, le nom du modèle et la connexion réseau.
