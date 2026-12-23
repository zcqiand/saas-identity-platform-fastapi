# SaaS 多租戶多應用身份平臺

[English](README.md) | [简体中文](README.zh-CN.md) | 繁體中文 | [日本語](README.ja.md)

SaaS 多租戶多應用身份平臺（`saas-identity-platform-fastapi`）——一句話系統定位（待補）。

本倉為《（書稿資訊待補）》案例（待補）的可執行配套工程，是書稿程式碼塊的 **source of truth**。

## 快速開始

```bash
# 前置：python 3.11+，仓内 .venv 就绪（L4 用 .venv\Scripts\python.exe）
.venv/Scripts/pip install -e ".[dev]"                # 安装依赖（pyproject 主依赖 + dev 组）
ruff format --check src tests                        # L1 格式
ruff check src tests                                 # L2 静态
mypy --strict src                                    # L3 类型（strict）
.venv/Scripts/python.exe -m pytest -q --tb=short     # L4 测试
PYTHONPATH=src uvicorn saas_identity_platform_fastapi.app:app --port 5107   # 本地起服务（入口 src/saas_identity_platform_fastapi/app.py）
```

## 功能特性

按特性分點描述核心功能（見 `docs/functions/function-tree.md`）。

## 技術棧

| 技術 | 版本 |
| :--- | :--- |
| Python | 3.11（pyproject target） |
| FastAPI | ≥0.115 + uvicorn + SQLAlchemy 2 + psycopg2 |
| ruff / mypy | suite 釘版全域性工具鏈（gate.py RUFF_PINNED_VERSION，專案 venv 禁裝遮蔽版） |

> 依賴版本與 `version-lock.json` 的 `version_lock` 一致，不引入 lock 外的庫。

## 配套書籍及章節對映

| 章 | 主題 | 對應原始檔 |
| :--- | :--- | :--- |
| （待補） | | |

### 書一《FastAPI 从入门到项目实践》（卷二—卷三—卷四—卷五）

- 書稿定位：xr-know-026，第 10、11、12、13、14、15、16、17、18、19、20、21、22、23、24、25、26、27、28、29、30、31、32、35、37、38 章正文程式碼塊掛本倉 `source=` 錨點
- 配套版本：`v0.1.9-20261102`（registry 凍結 tag，程式碼以此為準）

| 章 | 章題 | 對應原始檔 |
| :--- | :--- | :--- |
| 10 | 回應建模與錯誤契約 | `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/impl/roles_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_roles_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_roles_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_role.py` |
| 11 | 相依性注入系統實戰 | `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 12 | 中介軟體與生命週期 | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 13 | 錯誤處理與例外體系 | `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/models/switch_tenant_response.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` |
| 14 | 背景工作與工作佇列 | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 15 | 驗證與安全基座 | `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` |
| 16 | SQLAlchemy 2.0 資料建模 | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/roles_impl.py` + `src/saas_identity_platform_fastapi/impl/applications_impl.py` |
| 17 | 資料庫遷移 Alembic | `src/saas_identity_platform_fastapi/entities.py` |
| 18 | 查詢優化與 N+1 根治 | `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 19 | 事務與並行控制 | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` + `src/saas_identity_platform_fastapi/models/set_tenant_member_roles_request.py` + `src/saas_identity_platform_fastapi/models/sys_role.py` |
| 20 | 快取層設計 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/models/set_sys_role_menus_request.py` + `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 21 | 事件驅動與非同步解耦 | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 22 | 資料層測試策略 | `tests/conftest.py` + `tests/test_tenant_plane.py` |
| 23 | 設定管理與十二要素 | `deploy/saas-identity-platform-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 24 | 結構化日誌與可觀測 | `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` |
| 25 | 契約治理與 OpenAPI 治理 | `openapitools.json` |
| 26 | 容器化 Docker | `Dockerfile` + `pyproject.toml` |
| 27 | CI/CD 管線 | `pyproject.toml` + `.github/workflows/ci.yml` |
| 28 | 部署拓撲與行程模型 | `deploy/saas-identity-platform-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 29 | 效能壓力測試與調校 | `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 30 | 安全強化與合規 | `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` |
| 31 | SSO 單一登入（雙專案整合） | `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` |
| 32 | OAuth2 用戶端與權杖治理 | `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` |
| 35 | 多層快取與失效策略 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 37 | 高可用與故障演練 | `deploy/saas-identity-platform-fastapi.sh` |
| 38 | 收官覆盤與能力地圖 | `README.md` + `PLAN.md` |

### 書二《MCP 从入门到项目实践》（卷四—卷五）

- 書稿定位：xr-know-027，第 24、25、26、27、28、29、30、32、34、35、36 章正文程式碼塊掛本倉 `source=` 錨點
- 配套版本：`v0.1.9-20261102`（registry 凍結 tag，程式碼以此為準）

| 章 | 章題 | 對應原始檔 |
| :--- | :--- | :--- |
| 24 | 專案導覽：多租戶身份平臺 | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/app.py` |
| 25 | 多租戶上下文進入 MCP：租戶隔離設計 | `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/app.py` |
| 26 | 身份工具集：用戶/應用/權杖查詢 | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/applications_impl.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` |
| 27 | 變更類工具：審計與授權邊界 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` |
| 28 | 用 MCP 管維運：平臺健康自檢工具 | `src/saas_identity_platform_fastapi/app.py` |
| 29 | Docker 部署與生產設定 | `Dockerfile` + `deploy/setup-vps.sh` |
| 30 | 專案二收官：雙專案對照 | — |
| 32 | MCP 閘道與多 server 組合 | — |
| 34 | 從 REST 到 MCP 的遷移方法論 | `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` |
| 35 | 上架與 AI 揭露合規 | — |
| 36 | 全書收官 | — |

### 書三《RAG 从入门到项目实践》（卷一—卷二—卷三—卷四—卷五）

- 書稿定位：xr-know-028，第 1、3、4、5、6、7、8、9、10、11、12、13、16、17、18、19、20、21、22、23、24、25、27、28 章正文程式碼塊掛本倉 `source=` 錨點
- 配套版本：`v0.1.10-20261215`（registry 凍結 tag，程式碼以此為準）

| 章 | 章題 | 對應原始檔 |
| :--- | :--- | :--- |
| 1 | 為什麼企業需要 RAG：大模型不知道你的業務 | — |
| 3 | 開發環境與技術棧總覽 | `src/saas_identity_platform_fastapi/app.py` + `src/saas_identity_platform_fastapi/entities.py` + `pyproject.toml` + `src/saas_identity_platform_fastapi/impl/config.py` + `tests/conftest.py` |
| 4 | 第一個可執行的 RAG：最小完整管線 | — |
| 5 | 雙倉語料盤點：你的系統裡有什麼值得檢索 | — |
| 6 | 分塊：切多細才檢索得到 | — |
| 7 | 向量化：嵌入模型的選型與實測 | — |
| 8 | 向量庫與索引：從臨時向量庫到生產向量庫 | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `tests/test_tenant_plane.py` |
| 9 | 檢索優化一：混合檢索與重排 | — |
| 10 | 生成端：讓回答忠於檢索結果 | — |
| 11 | 組裝成服務：最小可用的 RAG API | `src/saas_identity_platform_fastapi/app.py` + `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/create_o_auth_client_request.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/o_auth_authorize200_response.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/o_auth_client_public_info.py` + `src/saas_identity_platform_fastapi/models/sessions_login_default_response.py` + `src/saas_identity_platform_fastapi/models/switch_tenant_response.py` + `src/saas_identity_platform_fastapi/models/sys_user.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` + `src/saas_identity_platform_fastapi/models/update_o_auth_client_request.py` + `tests/conftest.py` |
| 12 | saas 案例一：多租戶身份平臺的文件問答 | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/admin_tenants_list_tenants200_response.py` + `src/saas_identity_platform_fastapi/models/create_sys_user_request.py` + `src/saas_identity_platform_fastapi/models/create_tenant_request.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/models/set_sys_role_menus_request.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_role.py` + `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_member_user_view.py` + `src/saas_identity_platform_fastapi/models/tenant_members_change_tenant_user_status_request.py` + `src/saas_identity_platform_fastapi/models/tenant_members_list_tenant_users200_response.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `src/saas_identity_platform_fastapi/models/update_sys_user_request.py` + `src/saas_identity_platform_fastapi/models/update_tenant_request.py` + `tests/test_tenant_plane.py` + `tests/test_permission_menu.py` |
| 13 | saas 案例二：權限感知檢索（誰能檢索到什麼） | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `tests/test_auth_foundation.py` + `tests/test_tenant_plane.py` |
| 16 | 雙倉復用：沉澱共享檢索元件 | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `tests/test_auth_foundation.py` + `tests/test_tenant_plane.py` |
| 17 | 對話式問答：多輪與追問 | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `tests/test_auth_foundation.py` |
| 18 | 評測體系：沒有評測的 RAG 不能上線 | — |
| 19 | 準確率：企業級 RAG 要達到多少 | — |
| 20 | badcase 治理：從個案到分類到機制 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `tests/test_permission_menu.py` |
| 21 | 成本與延遲：讓 RAG 在預算內跑 | — |
| 22 | 索引維運：增量、更新與一致性 | `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `tests/test_tenant_plane.py` |
| 23 | 上線：監控、日誌與回滾 | — |
| 24 | agentic RAG：讓模型決定檢索什麼 | — |
| 25 | GraphRAG：關聯型知識的檢索 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/models/set_tenant_member_roles_request.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `tests/test_permission_menu.py` |
| 27 | saas 專案收官：身份平臺 RAG 全鏈覆盤 | — |
| 28 | lab 專案收官與全書總結：兩個系統，一套方法 | — |
## 快速連結

- [CLAUDE.md](CLAUDE.md) — 開發約定與編碼規範
- [系統架構.md](docs/ARCHITECTURE.md) — 結構 / 邊界 / 資料流 / 決策
- [功能規格.md](docs/functions/function-tree.md) — 功能名稱、描述與驗收標準
- [未來開發計劃](PLAN.md) — 待辦與迭代方向
- [更新日誌](CHANGELOG.md) — 版本變更記錄
