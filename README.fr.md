# ⚡ rest-generator CLI — Générateur de Projets API REST

> Projet de la collection **DevForge** · Outil n°16 sur 20

---

## 🛠️ À quoi sert rest-generator ?

**rest-generator** est un outil en ligne de commande (CLI) développé en **Python** permettant d'engendrer instantanément la structure d'une API REST complète prête pour la production avec **FastAPI** ou **Flask**, **SQLAlchemy ORM**, schémas **Pydantic**, suite de tests **pytest** et configuration **Docker**.

---

## ✨ Fonctionnalités Principales

- 🏗️ **Génération d'API Clé en Main** : Créez une API REST complète en 1 seconde.
- 🗄️ **Base de Données Intégrée** : SQLAlchemy ORM configuré pour **SQLite** ou **PostgreSQL**.
- 📋 **Schémas Pydantic & Validation** : Validation stricte des données et documentation interactive Swagger `/docs`.
- 📦 **Générateur de Ressources CRUD** : Ajoutez de nouvelles routes d'API en 1 commande (`python main.py resource -n produit`).
- 🐳 **Prêt pour Docker** : `Dockerfile`, `docker-compose.yml` et suite de tests automatisés.

---

## 🚀 Démarrage Rapide

```bash
git clone https://github.com/DavForge/rest-generator.git
cd rest-generator

# Créer un nouveau projet API REST
python main.py create -n boutique_api -f fastapi
```

---

## 📖 Commandes

```bash
# Générer un projet API REST complet
python main.py create -n ma_boutique -f fastapi -d sqlite

# Générer une nouvelle ressource CRUD
python main.py resource -n product

# Lister les modèles disponibles
python main.py list
```

---

## 🧪 Tests

```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python -m unittest test_generator.py
# 0 erreur / All tests passed!
```

---

## 📄 Licence

MIT — Gratuit et Open Source · **DevForge**
