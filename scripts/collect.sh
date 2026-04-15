#!/bin/bash

# ==============================================================================
# Script : collect.sh
# Description :
#   Ce script interroge une API afin de récupérer les ventes des modèles de cartes graphiques suivants :
#     - rtx3060
#     - rtx3070
#     - rtx3080
#     - rtx3090
#     - rx6700
#
#   Les données collectées sont ajoutées à une copie du fichier :
#     data/raw/sales_data.csv
#
#   Le fichier de sortie est sauvegardé au format :
#     data/raw/sales_YYYYMMDD_HHMM.csv
#   avec les colonnes suivantes :
#     timestamp, model, sales
#
#   L’activité de collecte (requêtes, modèles interrogés, résultats, erreurs)
#   est enregistrée dans un fichier de log :
#     logs/collect.logs
#
#   Le log est lisible et doit inclure :
#     - La date et l’heure de chaque requête
#     - Les modèles interrogés
#     - Les ventes récupérées
#     - Les éventuelles erreurs
# ==============================================================================

# Vérifie si la minute actuelle est divisible par 3
MINUTE=$(date +%-M)
if [ $((MINUTE % 3)) -ne 0 ]; then
    echo "Pas encore l'heure de collecter (toutes les 3 min)"
    exit 0
fi

# Configuration
LOG_FILE="logs/collect.logs"
RAW_DIR="data/raw"
TIMESTAMP=$(date '+%Y%m%d_%H%M')
OUTPUT_CSV="$RAW_DIR/sales_$TIMESTAMP.csv"
API_URL="http://0.0.0.0:5000"
MODELS=("rtx3060" "rtx3070" "rtx3080" "rtx3090" "rx6700")

# Entête du fichier CSV
echo "timestamp,model,sales" > "$OUTPUT_CSV"

# echo "[$(date '+%Y-%m-%d %H:%M:%S')] INFO: Début de la collecte" >> "$LOG_FILE"

for MODEL in "${MODELS[@]}"; do
    # Appel API
    # --silent : cache la barre de progression
    # --fail : retourne une erreur si le code HTTP n'est pas 200
    # SALES=$(curl --silent --fail "$API_URL/$MODEL")
    SALES=$(curl --silent --fail "$API_URL/$MODEL")
    
    if [ $? -eq 0 ]; then
		# Si pas d'erreur avec la requête (status = 200)
		# On ajoute les données au fichier CSV
        CURRENT_TIME=$(date -u '+%Y-%m-%dT%H:%M:%SZ')
        echo "$CURRENT_TIME,$MODEL,$SALES" >> "$OUTPUT_CSV"
        
        echo "[$(date '+%Y-%m-%d %H:%M:%S')] SUCCESS: Modèle $MODEL - Ventes: $SALES" >> "$LOG_FILE"
    else
        echo "[$(date '+%Y-%m-%d %H:%M:%S')] ERROR: Échec de la requête pour $MODEL" >> "$LOG_FILE"
    fi
done

echo "[$(date '+%Y-%m-%d %H:%M:%S')] INFO: Collecte terminée. Fichier créé: $OUTPUT_CSV" >> "$LOG_FILE"

