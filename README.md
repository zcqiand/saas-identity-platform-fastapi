# SaaS Multi-Tenant Multi-Application Identity Platform

English | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

SaaS multi-tenant multi-application identity platform (`saas-identity-platform-fastapi`) — one-line system positioning (TBD).

This repo is the runnable companion project for the case in "(book info TBD)" (TBD), and is the **source of truth** for the book's code blocks.

## Quick Start

```bash
# Prereq: python 3.11+, in-repo .venv ready (L4 uses .venv\Scripts\python.exe)
.venv/Scripts/pip install -e ".[dev]"                # Install dependencies (pyproject main deps + dev group)
ruff format --check src tests                        # L1 format
ruff check src tests                                 # L2 static
mypy --strict src                                    # L3 types (strict)
.venv/Scripts/python.exe -m pytest -q --tb=short     # L4 tests
PYTHONPATH=src uvicorn saas_identity_platform_fastapi.app:app --port 5107   # Start server locally (entry src/saas_identity_platform_fastapi/app.py)
```

## Features

Core features described point by point (see `docs/functions/function-tree.md`).

## Tech Stack

| Tech | Version |
| :--- | :--- |
| Python | 3.11 (pyproject target) |
| FastAPI | ≥0.115 + uvicorn + SQLAlchemy 2 + psycopg2 |
| ruff / mypy | suite pinned global toolchain (gate.py RUFF_PINNED_VERSION; do not install shadowing versions into the project venv) |

> Dependency versions match `version_lock` in `version-lock.json`; do not introduce libraries outside the lock.

## Companion Book & Chapter Mapping

| Chapter | Topic | Source files |
| :--- | :--- | :--- |
| (TBD) | | |

## Quick Links

- [CLAUDE.md](CLAUDE.md) — development conventions and coding standards
- [Architecture](docs/ARCHITECTURE.md) — structure / boundaries / data flow / decisions
- [Function spec](docs/functions/function-tree.md) — feature names, descriptions and acceptance criteria
- [Future plans](PLAN.md) — backlog and iteration direction
- [Changelog](CHANGELOG.md) — version change history
