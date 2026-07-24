#!/usr/bin/env python3
"""
main.py — CLI entry point for rest-generator (DevForge #16)
Scaffolds production-ready REST API projects in seconds.
"""

import argparse
import sys
import os
from generator.engine import create_project, scaffold_resource

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rest-generator",
        description="⚡ DevForge #16 — Production-ready REST API Project Generator CLI",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # Subcommand: create
    create_p = subparsers.add_parser("create", help="Scaffold a new REST API project")
    create_p.add_argument("-n", "--name", default="my_api", help="Project name")
    create_p.add_argument("-f", "--framework", choices=["fastapi", "flask"], default="fastapi", help="API framework")
    create_p.add_argument("-d", "--database", choices=["sqlite", "postgresql"], default="sqlite", help="Database ORM")
    create_p.add_argument("-o", "--output", default=".", help="Output directory")
    create_p.add_argument("--no-auth", action="store_true", help="Disable JWT authentication module")
    create_p.add_argument("--no-docker", action="store_true", help="Disable Dockerfile generation")

    # Subcommand: resource
    res_p = subparsers.add_parser("resource", help="Scaffold a new CRUD API resource")
    res_p.add_argument("-n", "--name", required=True, help="Resource name (e.g. product, user, order)")
    res_p.add_argument("-p", "--path", default=".", help="Project root directory")

    # Subcommand: list
    subparsers.add_parser("list", help="List available frameworks, databases, and features")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if not args.command or args.command == "list":
        print("\nDevForge REST API Generator Templates:")
        print("  * Frameworks: FastAPI (default), Flask")
        print("  * Databases:  SQLite (default), PostgreSQL")
        print("  * Modules:    SQLAlchemy ORM, Pydantic Schemas, JWT Auth, Pytest Suite, Dockerfile")
        print("\nExample:")
        print("  python main.py create -n store_api -f fastapi -d sqlite")
        print("  python main.py resource -n product\n")
        return

    if args.command == "create":
        target = os.path.abspath(os.path.join(args.output, args.name))
        print(f"\n[+] Scaffolding REST API project '{args.name}'...")
        print(f"   * Framework : {args.framework.upper()}")
        print(f"   * Database  : {args.database.upper()}")
        print(f"   * Location  : {target}\n")

        files = create_project(
            target_dir=target,
            name=args.name,
            framework=args.framework,
            database=args.database,
            auth=not args.no_auth,
            docker=not args.no_docker,
        )

        for f in files:
            print(f"  + Created: {f}")

        print(f"\n[OK] Project '{args.name}' successfully scaffolded!")
        print(f"Run: cd {args.name} && pip install -r requirements.txt && python main.py\n")

    elif args.command == "resource":
        target = os.path.abspath(args.path)
        print(f"\n[+] Scaffolding CRUD resource '{args.name}'...")
        files = scaffold_resource(target, args.name)
        for f in files:
            print(f"  + Created: {f}")
        print(f"\n[OK] Resource '{args.name}' added successfully!\n")


if __name__ == "__main__":
    main()
