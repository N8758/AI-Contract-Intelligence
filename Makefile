# ==========================================
# AI Enterprise Contract Intelligence Platform
# Makefile
# ==========================================

.PHONY: install backend frontend run stop test format lint clean

install:
	pip install -r requirements.txt

backend:
	uvicorn backend.main:app --reload

frontend:
	streamlit run frontend/app.py

run:
	start cmd /k "uvicorn backend.main:app --reload"
	start cmd /k "streamlit run frontend/app.py"

test:
	pytest

format:
	black backend frontend

lint:
	flake8 backend frontend

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

freeze:
	pip freeze > requirements.txt