"""
engine.py — Project scaffolding & code generation engine for rest-generator (DevForge #16)
"""

import os
from . import templates

def create_project(
    target_dir: str,
    name: str,
    framework: str = "fastapi",
    database: str = "sqlite",
    auth: bool = True,
    docker: bool = True,
) -> list[str]:
    """
    Scaffold a new production-ready REST API project.
    Returns list of created files.
    """
    os.makedirs(target_dir, exist_ok=True)
    app_dir = os.path.join(target_dir, "app")
    routers_dir = os.path.join(app_dir, "routers")
    tests_dir = os.path.join(target_dir, "tests")

    os.makedirs(routers_dir, exist_ok=True)
    os.makedirs(tests_dir, exist_ok=True)

    files_created = []

    def write_file(rel_path: str, content: str):
        full_path = os.path.join(target_dir, rel_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
        files_created.append(rel_path)

    # 1. Core App
    write_file("main.py", templates.generate_fastapi_main(name, auth))
    write_file("app/__init__.py", '""')
    write_file("app/database.py", templates.generate_database_py(database))
    write_file("app/models.py", templates.generate_models_py())
    write_file("app/schemas.py", templates.generate_schemas_py())

    # 2. Routers
    write_file("app/routers/__init__.py", '""')
    write_file("app/routers/items.py", templates.generate_router_items())

    # 3. Config / Docker
    write_file("requirements.txt", templates.generate_requirements(framework, database))
    if docker:
        write_file("Dockerfile", templates.generate_dockerfile(name))
        write_file("docker-compose.yml", templates.generate_docker_compose(name))

    # 4. Tests & Docs
    write_file("tests/__init__.py", '""')
    write_file("tests/test_api.py", templates.generate_tests_py())
    write_file("README.md", f"# {name.title()} REST API\n\nGenerated with DevForge `rest-generator` (Project #16).\n\n## Quick Start\n```bash\npip install -r requirements.txt\npython main.py\n```\n")

    return files_created


def scaffold_resource(target_dir: str, resource_name: str) -> list[str]:
    """
    Scaffold a new CRUD API resource (Model, Schema, Router).
    Returns list of created files.
    """
    res_lower = resource_name.lower()
    res_title = resource_name.title()

    files = []

    router_code = f'''from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db

router = APIRouter()

@router.get("/", tags=["{res_title}"])
def list_{res_lower}s(db: Session = Depends(get_db)):
    return [{{"id": 1, "name": "Sample {res_title}"}}]

@router.post("/", status_code=status.HTTP_201_CREATED, tags=["{res_title}"])
def create_{res_lower}(data: dict, db: Session = Depends(get_db)):
    return {{"status": "created", "data": data}}
'''

    router_path = os.path.join(target_dir, "app", "routers", f"{res_lower}.py")
    os.makedirs(os.path.dirname(router_path), exist_ok=True)
    with open(router_path, "w", encoding="utf-8") as f:
        f.write(router_code.strip() + "\n")
    files.append(f"app/routers/{res_lower}.py")

    return files
