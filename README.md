# Labo 3 – WebRTC webcam

Ce projet implémente un service de **streaming vidéo** en Python utilisant WebRTC.  
Le serveur lit le flux vidéo de la webcam et l’envoie au client, qui affiche la vidéo en temps réel dans une fenêtre OpenCV.

## Prérequis

- Python (via Miniconda / Anaconda)
- Environnement virtuel conda `webrtc`
- Paquets Python :
  - `opencv-python` (cv2)
  - `aiortc`

L’environnement complet utilisé pour ce projet est décrit dans le fichier `environment.yaml`.

## Installation

1. Créer et activer l’environnement conda (si nécessaire) :

   ```bash
   conda create --name webrtc python=3.11
   conda activate webrtc
