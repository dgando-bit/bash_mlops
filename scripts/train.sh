#!/bin/bash

# -----------------------------------------------------------------------------
# Ce script train.sh exécute le programme Python src/train.py
# Ce programme entraîne un modèle de prédiction et enregistre le modèle final
# dans le répertoire model/. Le script enregistre également tous les détails
# de l'exécution dans le fichier logs/train.logs.
# -----------------------------------------------------------------------------

# Fichier log
LOG_FILE="logs/train.logs"
mkdir -p logs

echo "[$(date '+%Y-%m-%d %H:%M:%S')] INFO: Lancement du script train.sh" >> "$LOG_FILE"

# Exécution du script Python
# On redirige la sortie standard (stdout) et les erreurs (stderr) vers le log
python3 src/train.py >> "$LOG_FILE" 2>&1

# Vérification du succès ou de l'échec de l'entraînement
if [ $? -eq 0 ]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] INFO: Entraînement réussi. Modèle sauvegardé dans model/." >> "$LOG_FILE"
else
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] ERROR: L'entraînement a échoué. Vérifiez les détails ci-dessus." >> "$LOG_FILE"
    exit 1
fi