"""
-------------------------------------------------------------------------------
Ce script exécute l'entraînement d'un modèle XGBoost pour prédire les ventes de 
cartes graphiques à partir des données prétraitées.

1. Il commence par rechercher le dernier fichier CSV prétraité dans le dossier 
   'data/processed/'.
2. Si un modèle standard (model.pkl) n'existe pas, il charge les données, les 
   divise en ensembles d'entraînement et de test, entraîne un modèle sur ces 
   données, l'évalue, puis le sauvegarde dans 'model/model.pkl'.
3. Si un modèle standard existe déjà, il entraîne un nouveau modèle sur les 
   données les plus récentes, l'évalue, puis sauvegarde le modèle dans le dossier 
   'model/' sous formats : model_YYYYMMDD_HHMM.pkl.
4. Les métriques de performance (RMSE, MAE, R²) sont affichées et sauvegardées dans 
   le fichier de log.
5. Des erreurs éventuelles sont gérées et signalées dans les logs.

Les modèles sont sauvegardés dans le dossier 'model/' avec le nom 'model.pkl' pour 
le modèle standard et avec un horodatage pour les versions ultérieures.
Les métriques du modèle sont enregistrées dans les logs du script.
-------------------------------------------------------------------------------
"""

import pandas as pd
import numpy as np
import xgboost as xgb
import joblib
import glob
import os
import logging
from datetime import datetime
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# Configuration globale du logging
LOG_FILE = "logs/train.logs"
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def get_latest_processed_file(path_pattern):
    """Recherche le fichier le plus récent correspondant au pattern."""
    files = glob.glob(path_pattern)
    if not files:
        raise FileNotFoundError(f"Aucun fichier trouvé pour : {path_pattern}")
    return max(files, key=os.path.getctime)

def prepare_features(df):
    # X = tout sauf sales, y = sales
    X = df.drop(columns=['sales'])
    y = df['sales']
    return X, y

def evaluate_model(model, X_test, y_test):
    """Calcule et logge les métriques de performance."""
    predictions = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    
    metrics_msg = f"Metrics - RMSE: {rmse:.4f}, MAE: {mae:.4f}, R2: {r2:.4f}"
    logging.info(metrics_msg)
    print(metrics_msg)
    return metrics_msg

def save_model(model, base_path="model"):
    """Gère la logique de sauvegarde (standard vs horodaté)."""
    os.makedirs(base_path, exist_ok=True)
    standard_path = os.path.join(base_path, "model.pkl")

    if not os.path.exists(standard_path):
        save_path = standard_path
        logging.info("Premier entraînement : sauvegarde en 'model.pkl'")
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M")
        save_path = os.path.join(base_path, f"model_{timestamp}.pkl")
        logging.info(f"Sauvegarde d'une nouvelle version : {save_path}")

    joblib.dump(model, save_path)
    return save_path

def run_training():
    """Fonction principale orchestrant les étapes."""
    try:
        logging.info("--- Début d'entraînement ---")
        
        # Récupération du dernier fichier CSV prétraité
        latest_file = get_latest_processed_file('data/processed/sales_processed_*.csv')

		# Chargement des données
        logging.info(f"Chargement de : {latest_file}")
        df = pd.read_csv(latest_file)
        
        # Préparation et entraînement
        X, y = prepare_features(df)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        model = xgb.XGBRegressor(objective='reg:squarederror', n_estimators=100)
        model.fit(X_train, y_train)
        
        # Évaluation
        evaluate_model(model, X_test, y_test)
        
        # Logique de sauvegarde (standard vs horodaté)
        path = save_model(model)
        logging.info(f"Entrainement terminé avec succès. Modèle sauvegardé : {path}")

    except Exception as e:
        logging.error(f"Erreur durant l'entraînement : {str(e)}")
        print(f"Erreur : {str(e)}")

if __name__ == "__main__":
    run_training()