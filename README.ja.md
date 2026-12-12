# SaaS マルチテナント・マルチアプリケーション ID プラットフォーム

[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | 日本語

SaaS マルチテナント・マルチアプリケーション ID プラットフォーム(`saas-identity-platform-fastapi`)——システム位置づけの一文(未定)。

本リポジトリは『(書籍情報未定)』のケース(未定)の実行可能な付属プロジェクトであり、書籍コードブロックの **source of truth** です。

## クイックスタート

```bash
# 前提:python 3.11+、リポジトリ内 .venv 準備済み(L4 は .venv\Scripts\python.exe を使用)
.venv/Scripts/pip install -e ".[dev]"                # 依存関係インストール(pyproject 本体依存 + dev グループ)
ruff format --check src tests                        # L1 フォーマット
ruff check src tests                                 # L2 静的解析
mypy --strict src                                    # L3 型チェック(strict)
.venv/Scripts/python.exe -m pytest -q --tb=short     # L4 テスト
PYTHONPATH=src uvicorn saas_identity_platform_fastapi.app:app --port 5107   # ローカル起動(エントリ src/saas_identity_platform_fastapi/app.py)
```

## 機能特性

コア機能を機能ごとに列挙して説明します(`docs/functions/function-tree.md` 参照)。

## 技術スタック

| 技術 | バージョン |
| :--- | :--- |
| Python | 3.11(pyproject target) |
| FastAPI | ≥0.115 + uvicorn + SQLAlchemy 2 + psycopg2 |
| ruff / mypy | suite ピン固定版グローバルツールチェーン(gate.py RUFF_PINNED_VERSION、プロジェクト venv への上書き版インストール禁止) |

> 依存バージョンは `version-lock.json` の `version_lock` と一致させており、lock 外のライブラリは導入しません。

## 関連書籍および章マッピング

| 章 | 主題 | 対応ソースファイル |
| :--- | :--- | :--- |
| (未定) | | |

## クイックリンク

- [CLAUDE.md](CLAUDE.md) — 開発規約とコーディング規範
- [システムアーキテクチャ](docs/ARCHITECTURE.md) — 構造 / 境界 / データフロー / 意思決定
- [機能仕様](docs/functions/function-tree.md) — 機能名・説明・受入基準
- [今後の開発計画](PLAN.md) — TODO とイテレーション方針
- [更新履歴](CHANGELOG.md) — バージョン変更記録
