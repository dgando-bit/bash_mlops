.PHONY: tests

# Enchaînement des étapes du pipeline
bash: collect preprocess train

collect:
	@echo "Lancement de la collecte..."
	bash scripts/collect.sh

preprocess:
	@echo "Lancement du prétraitement..."
	bash scripts/preprocessed.sh

train:
	@echo "Lancement de l'entraînement..."
	bash scripts/train.sh

tests:
	pytest tests/test_collect.py && \
	pytest tests/test_preprocessed.py && \
	pytest tests/test_model.py

all: bash