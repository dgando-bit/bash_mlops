"""
-------------------------------------------------------------------------------
Ce script preprocessed.py récupère les données du dernier fichier CSV créé 
dans le dossier 'data/raw/'.

1. Il applique un prétraitement aux données
   
2. Les résultats du prétraitement sont enregistrés dans un nouveau fichier CSV 
   dans le dossier 'data/processed/', avec un nom au format 
   'sales_processed_YYYYMMDD_HHMM.csv'.
   
3. Toutes les étapes du prétraitement sont enregistrées dans le fichier 
   'logs/preprocessed.logs' afin de garantir un suivi détaillé du processus.

Les erreurs ou anomalies éventuelles sont également loguées pour assurer la traçabilité.
-------------------------------------------------------------------------------
"""
import pandas as pd
import os
import glob
from datetime import datetime
import logging

# Configuration du logging
LOG_FILE = "logs/preprocessed.logs"
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def prepare_features(df):
    """Prépare les données"""
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.dayofweek
    
    # Encodage du modèle (Transforme le texte en colonnes numériques 0/1)
    df = pd.get_dummies(df, columns=['model'], dtype=int)
    
    # Suppression du timestamp (pour satisfaire le test)
    df = df.drop(columns=['timestamp'])
    
    df = df.astype(int)
    return df

def preprocess():
    try:
        # Identifier le fichier le plus récent dans data/raw/
        list_of_files = glob.glob('data/raw/*.csv')
        if not list_of_files:
            logging.error("Aucun fichier CSV trouvé dans data/raw/")
            return

        latest_file = max(list_of_files, key=os.path.getctime)
        logging.info(f"Début du prétraitement pour : {latest_file}")

        # Chargement des données
        df = pd.read_csv(latest_file)
        initial_count = len(df)

        ##  Prétraitement
        # Suppression des doublons et des valeurs manquantes
        df = df.dropna().drop_duplicates()
        
        # Conversion du timestamp en format datetime
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # Conversion de 'sales' en numérique (force les erreurs en NaN puis drop)
        df['sales'] = pd.to_numeric(df['sales'], errors='coerce')
        df = df.dropna(subset=['sales'])
        
        # Filtrage : On garde uniquement les ventes positives
        df = df[df['sales'] >= 0]
        
        df = prepare_features(df)

        final_count = len(df)
        logging.info(f"Nettoyage terminé : {initial_count} lignes -> {final_count} lignes.")

        # Sauvegarde avec le format de nom demandé
        timestamp_str = datetime.now().strftime("%Y%m%d_%H%M")
        output_filename = f"sales_processed_{timestamp_str}.csv"
        output_path = os.path.join("data/processed", output_filename)
        
        os.makedirs("data/processed", exist_ok=True)
        df.to_csv(output_path, index=False)
        
        logging.info(f"Fichier sauvegardé avec succès : {output_path}")
        print(f"Prétraitement réussi : {output_path}")

    except Exception as e:
        logging.error(f"Erreur durant le prétraitement : {str(e)}")
        raise

if __name__ == "__main__":
    preprocess()
