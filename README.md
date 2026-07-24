<div align="center">
  <h1>⚡ rest-generator CLI</h1>
  <p><strong>Production-ready REST API generator for Python (FastAPI / Flask + SQLAlchemy + Pydantic + Docker).</strong></p>

  ![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python)
  ![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=flat-square&logo=fastapi)
  ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0+-red?style=flat-square)
  ![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
  ![DevForge](https://img.shields.io/badge/DevForge-Project_16-58A6FF?style=flat-square)
</div>

---

## ✨ Features

- 🏗️ **Instant API Scaffolding**: Generate a complete REST API with **FastAPI** or **Flask** in seconds.
- 🗄️ **Database Integration**: SQLAlchemy ORM with **SQLite** or **PostgreSQL** configured out-of-the-box.
- 📋 **Pydantic Schemas & Validation**: Strong type safety and automated OpenAPI `/docs` documentation.
- 📦 **Resource Generator**: Add new CRUD API resources in 1 command (`python main.py resource -n product`).
- 🐳 **Docker & CI**: Includes production `Dockerfile`, `docker-compose.yml`, and `pytest` suite.

---

## 🚀 Quick Start

```bash
git clone https://github.com/DavForge/rest-generator.git
cd rest-generator
python main.py create -n store_api -f fastapi -d sqlite
```

---

## 📖 Commands

### 1. `create` — Scaffold a new REST API project

```bash
python main.py create [options]

Options:
  -n, --name        Project name (default: "my_api")
  -f, --framework   Framework: fastapi (default) or flask
  -d, --database    Database: sqlite (default) or postgresql
  -o, --output      Output directory (default: current directory)
      --no-auth     Disable JWT auth module
      --no-docker   Disable Dockerfile generation
```

### 2. `resource` — Scaffold a new CRUD API resource

```bash
python main.py resource -n product
```

Creates `app/routers/product.py` with list and create endpoints.

### 3. `list` — List templates and options

```bash
python main.py list
```

---

## 🧪 Tests

```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
pip install -r requirements.txt
python -m unittest test_generator.py
```

---

## 📄 License

MIT — DevForge · Open Source Collection
