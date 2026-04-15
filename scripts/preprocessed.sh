#!/bin/bash
# =============================================================================
# Ce script preprocessed.sh exécute le programme src/preprocessed.py
# et enregistre les détails de son exécution dans le fichier de log
# logs/preprocessed.logs.
# =============================================================================

# Chemin vers le fichier de log
LOG_FILE="logs/preprocessed.logs"

# Ajout d'un marqueur de début dans le log
echo "[$(date '+%Y-%m-%d %H:%M:%S')] INFO: Lancement du script shell de prétraitement" >> "$LOG_FILE"

# Exécution du script python
# On utilise 'python3' car ton environnement virtuel est déjà activé
python3 src/preprocessed.py >> "$LOG_FILE" 2>&1

# Vérification du code de sortie
if [ $? -eq 0 ]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] INFO: Le prétraitement s'est terminé avec succès" >> "$LOG_FILE"
else
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] ERROR: Le prétraitement a échoué" >> "$LOG_FILE"
    exit 1
fi
