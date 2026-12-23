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

### 書1《FastAPI 从入门到项目实践》(FastAPI 入門から実践へ)(第2巻—第3巻—第4巻—第5巻)

- 書籍位置づけ:xr-know-026、第 10、11、12、13、14、15、16、17、18、19、20、21、22、23、24、25、26、27、28、29、30、31、32、35、37、38 章の本文コードブロックが本リポジトリの `source=` アンカーに紐付け
- 関連バージョン:`v0.1.9-20261102`(registry 凍結タグ、コードはこれを基準とする)

| 章 | 章題 | 対応ソースファイル |
| :--- | :--- | :--- |
| 10 | レスポンスモデリングとエラーコントラクト | `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/impl/roles_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_roles_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_roles_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_role.py` |
| 11 | 依存性注入システムの実践 | `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 12 | ミドルウェアとライフサイクル | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 13 | エラーハンドリングと例外体系 | `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/models/switch_tenant_response.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` |
| 14 | バックグラウンドタスクとタスクキュー | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 15 | 認証とセキュリティ基盤 | `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` |
| 16 | SQLAlchemy 2.0 データモデリング | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/roles_impl.py` + `src/saas_identity_platform_fastapi/impl/applications_impl.py` |
| 17 | データベースマイグレーション Alembic | `src/saas_identity_platform_fastapi/entities.py` |
| 18 | クエリ最適化と N+1 問題の根本解決 | `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 19 | トランザクションと並行制御 | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` + `src/saas_identity_platform_fastapi/models/set_tenant_member_roles_request.py` + `src/saas_identity_platform_fastapi/models/sys_role.py` |
| 20 | キャッシュ層の設計 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/models/set_sys_role_menus_request.py` + `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 21 | イベント駆動と非同期デカップリング | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 22 | データ層テスト戦略 | `tests/conftest.py` + `tests/test_tenant_plane.py` |
| 23 | 設定管理と Twelve-Factor | `deploy/saas-identity-platform-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 24 | 構造化ログとオブザーバビリティ | `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` |
| 25 | コントラクトガバナンスと OpenAPI ガバナンス | `openapitools.json` |
| 26 | コンテナ化 Docker | `Dockerfile` + `pyproject.toml` |
| 27 | CI/CD パイプライン | `pyproject.toml` + `.github/workflows/ci.yml` |
| 28 | デプロイトポロジとプロセスモデル | `deploy/saas-identity-platform-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 29 | 負荷テストとチューニング | `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 30 | セキュリティ強化とコンプライアンス | `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` |
| 31 | SSO シングルサインオン(2 プロジェクト統合) | `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` |
| 32 | OAuth2 クライアントとトークンガバナンス | `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` |
| 35 | 多段キャッシュと失効戦略 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 37 | 高可用性と障害ドリル | `deploy/saas-identity-platform-fastapi.sh` |
| 38 | 仕上げの振り返りとケイパビリティマップ | `README.md` + `PLAN.md` |

### 書2《MCP 从入门到项目实践》(MCP 入門から実践へ)(第4巻—第5巻)

- 書籍位置づけ:xr-know-027、第 24、25、26、27、28、29、30、32、34、35、36 章の本文コードブロックが本リポジトリの `source=` アンカーに紐付け
- 関連バージョン:`v0.1.9-20261102`(registry 凍結タグ、コードはこれを基準とする)

| 章 | 章題 | 対応ソースファイル |
| :--- | :--- | :--- |
| 24 | プロジェクトツアー:マルチテナント ID プラットフォーム | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/app.py` |
| 25 | マルチテナントコンテキストの MCP への持ち込み:テナント分離設計 | `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/app.py` |
| 26 | ID ツールセット:ユーザー/アプリ/トークン照会 | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/applications_impl.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` |
| 27 | 変更系ツール:監査と認可境界 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` |
| 28 | MCP で運用管理:プラットフォームヘルスセルフチェックツール | `src/saas_identity_platform_fastapi/app.py` |
| 29 | Docker デプロイと本番設定 | `Dockerfile` + `deploy/setup-vps.sh` |
| 30 | プロジェクト2仕上げ:両プロジェクト対比 | — |
| 32 | MCP ゲートウェイと複数 server の組み合わせ | — |
| 34 | REST から MCP への移行方法論 | `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` |
| 35 | リリースと AI 開示コンプライアンス | — |
| 36 | 全書の仕上げ | — |

### 書3《RAG 从入门到项目实践》(RAG 入門から実践へ)(第1巻—第2巻—第3巻—第4巻—第5巻)

- 書籍位置づけ:xr-know-028、第 1、3、4、5、6、7、8、9、10、11、12、13、16、17、18、19、20、21、22、23、24、25、27、28 章の本文コードブロックが本リポジトリの `source=` アンカーに紐付け
- 関連バージョン:`v0.1.10-20261215`(registry 凍結タグ、コードはこれを基準とする)

| 章 | 章題 | 対応ソースファイル |
| :--- | :--- | :--- |
| 1 | なぜ企業に RAG が必要か:LLM はあなたのビジネスを知らない | — |
| 3 | 開発環境と技術スタック概観 | `src/saas_identity_platform_fastapi/app.py` + `src/saas_identity_platform_fastapi/entities.py` + `pyproject.toml` + `src/saas_identity_platform_fastapi/impl/config.py` + `tests/conftest.py` |
| 4 | 最初の動く RAG:最小完全パイプライン | — |
| 5 | 2 リポジトリのコーパス棚卸し:システムに検索に値するものは何か | — |
| 6 | チャンキング:どの細かさで切れば検索できるか | — |
| 7 | ベクトル化:埋め込みモデルの選定と実測 | — |
| 8 | ベクトルストアとインデックス:暫定ベクトルストアから本番ベクトルストアへ | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `tests/test_tenant_plane.py` |
| 9 | 検索最適化その1:ハイブリッド検索とリランキング | — |
| 10 | 生成側:回答を検索結果に忠実にする | — |
| 11 | サービスへの組み立て:最小限の RAG API | `src/saas_identity_platform_fastapi/app.py` + `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/create_o_auth_client_request.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/o_auth_authorize200_response.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/o_auth_client_public_info.py` + `src/saas_identity_platform_fastapi/models/sessions_login_default_response.py` + `src/saas_identity_platform_fastapi/models/switch_tenant_response.py` + `src/saas_identity_platform_fastapi/models/sys_user.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` + `src/saas_identity_platform_fastapi/models/update_o_auth_client_request.py` + `tests/conftest.py` |
| 12 | saas ケースその1:マルチテナント ID プラットフォームの文書 QA | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/admin_tenants_list_tenants200_response.py` + `src/saas_identity_platform_fastapi/models/create_sys_user_request.py` + `src/saas_identity_platform_fastapi/models/create_tenant_request.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/models/set_sys_role_menus_request.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_role.py` + `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_member_user_view.py` + `src/saas_identity_platform_fastapi/models/tenant_members_change_tenant_user_status_request.py` + `src/saas_identity_platform_fastapi/models/tenant_members_list_tenant_users200_response.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `src/saas_identity_platform_fastapi/models/update_sys_user_request.py` + `src/saas_identity_platform_fastapi/models/update_tenant_request.py` + `tests/test_tenant_plane.py` + `tests/test_permission_menu.py` |
| 13 | saas ケースその2:権限認識検索(誰が何を検索できるか) | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `tests/test_auth_foundation.py` + `tests/test_tenant_plane.py` |
| 16 | 2 リポジトリ再利用:共有検索コンポーネントの蓄積 | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `tests/test_auth_foundation.py` + `tests/test_tenant_plane.py` |
| 17 | 対話型 QA:マルチターンと追質問 | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `tests/test_auth_foundation.py` |
| 18 | 評価体系:評価のない RAG はリリースできない | — |
| 19 | 正解率:エンタープライズ RAG はどの水準を目指すべきか | — |
| 20 | badcase 対策:個別事例から分類、そして仕組みへ | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `tests/test_permission_menu.py` |
| 21 | コストとレイテンシ:RAG を予算内で動かす | — |
| 22 | インデックス運用:増分・更新・一貫性 | `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `tests/test_tenant_plane.py` |
| 23 | リリース:監視・ログ・ロールバック | — |
| 24 | agentic RAG:モデルに何を検索するか決めさせる | — |
| 25 | GraphRAG:関係型ナレッジの検索 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/models/set_tenant_member_roles_request.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `tests/test_permission_menu.py` |
| 27 | saas プロジェクト仕上げ:ID プラットフォーム RAG 全体の振り返り | — |
| 28 | lab プロジェクト仕上げと全書まとめ:2 つのシステム、1 つの方法論 | — |

## クイックリンク

- [CLAUDE.md](CLAUDE.md) — 開発規約とコーディング規範
- [システムアーキテクチャ](docs/ARCHITECTURE.md) — 構造 / 境界 / データフロー / 意思決定
- [機能仕様](docs/functions/function-tree.md) — 機能名・説明・受入基準
- [今後の開発計画](PLAN.md) — TODO とイテレーション方針
- [更新履歴](CHANGELOG.md) — バージョン変更記録
