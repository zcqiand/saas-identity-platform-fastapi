# SaaS 多租户多应用身份平台

[English](README.md) | 简体中文 | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

SaaS 多租户多应用身份平台（`saas-identity-platform-fastapi`）——一句话系统定位（待补）。

本仓为《（书稿信息待补）》案例（待补）的可运行配套工程，是书稿代码块的 **source of truth**。

## 快速开始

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

按特性分点描述核心功能（见 `docs/functions/function-tree.md`）。

## 技术栈

| 技术 | 版本 |
| :--- | :--- |
| Python | 3.11（pyproject target） |
| FastAPI | ≥0.115 + uvicorn + SQLAlchemy 2 + psycopg2 |
| ruff / mypy | suite 钉版全局工具链（gate.py RUFF_PINNED_VERSION，项目 venv 禁装遮蔽版） |

> 依赖版本与 `version-lock.json` 的 `version_lock` 一致，不引入 lock 外的库。

## 配套书籍及章节映射

| 章 | 主题 | 对应源文件 |
| :--- | :--- | :--- |
| （待补） | | |

### 书一《FastAPI 从入门到项目实践》（卷二—卷三—卷四—卷五）

- 书稿定位：xr-know-026，第 10、11、12、13、14、15、16、17、18、19、20、21、22、23、24、25、26、27、28、29、30、31、32、35、37、38 章正文代码块挂本仓 `source=` 锚点
- 配套版本：`v0.1.9-20261102`（registry 冻结 tag，代码以此为准）

| 章 | 章题 | 对应源文件 |
| :--- | :--- | :--- |
| 10 | 响应建模与错误契约 | `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/impl/roles_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_roles_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_roles_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_role.py` |
| 11 | 依赖注入系统实战 | `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 12 | 中间件与生命周期 | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 13 | 错误处理与异常体系 | `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/models/switch_tenant_response.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` |
| 14 | 后台任务与任务队列 | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 15 | 鉴权与安全基座 | `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` |
| 16 | SQLAlchemy 2.0 数据建模 | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/roles_impl.py` + `src/saas_identity_platform_fastapi/impl/applications_impl.py` |
| 17 | 数据库迁移 Alembic | `src/saas_identity_platform_fastapi/entities.py` |
| 18 | 查询优化与 N+1 根治 | `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 19 | 事务与并发控制 | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` + `src/saas_identity_platform_fastapi/models/set_tenant_member_roles_request.py` + `src/saas_identity_platform_fastapi/models/sys_role.py` |
| 20 | 缓存层设计 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/models/set_sys_role_menus_request.py` + `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 21 | 事件驱动与异步解耦 | `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` |
| 22 | 数据层测试策略 | `tests/conftest.py` + `tests/test_tenant_plane.py` |
| 23 | 配置管理与十二要素 | `deploy/saas-identity-platform-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 24 | 结构化日志与可观测 | `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` |
| 25 | 契约治理与 OpenAPI 治理 | `openapitools.json` |
| 26 | 容器化 Docker | `Dockerfile` + `pyproject.toml` |
| 27 | CI/CD 流水线 | `pyproject.toml` + `.github/workflows/ci.yml` |
| 28 | 部署拓扑与进程模型 | `deploy/saas-identity-platform-fastapi.sh` + `deploy/setup-vps.sh` + `deploy/nginx-vps.conf.example` |
| 29 | 性能压测与调优 | `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_member.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_members_invite_tenant_user_request.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 30 | 安全加固与合规 | `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` |
| 31 | SSO 单点登录（双项目集成） | `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` |
| 32 | OAuth2 客户端与令牌治理 | `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/current_user.py` |
| 35 | 多级缓存与失效策略 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/impl/menus_impl.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api.py` + `src/saas_identity_platform_fastapi/apis/client_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_menu_type.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/create_sys_menu_request.py` + `src/saas_identity_platform_fastapi/models/update_sys_menu_request.py` |
| 37 | 高可用与故障演练 | `deploy/saas-identity-platform-fastapi.sh` |
| 38 | 收官复盘与能力地图 | `README.md` + `PLAN.md` |

### 书二《MCP 从入门到项目实践》（卷四—卷五）

- 书稿定位：xr-know-027，第 24、25、26、27、28、29、30、32、34、35、36 章正文代码块挂本仓 `source=` 锚点
- 配套版本：`v0.1.9-20261102`（registry 冻结 tag，代码以此为准）

| 章 | 章题 | 对应源文件 |
| :--- | :--- | :--- |
| 24 | 项目导览：多租户身份平台 | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/app.py` |
| 25 | 多租户上下文进入 MCP：租户隔离设计 | `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/app.py` |
| 26 | 身份工具集：用户/应用/令牌查询 | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/applications_impl.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` |
| 27 | 变更类工具：审计与授权边界 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` |
| 28 | 用 MCP 管运维：平台健康自检工具 | `src/saas_identity_platform_fastapi/app.py` |
| 29 | Docker 部署与生产配置 | `Dockerfile` + `deploy/setup-vps.sh` |
| 30 | 项目二收官：双项目对照 | — |
| 32 | MCP 网关与多 server 组合 | — |
| 34 | 从 REST 到 MCP 的迁移方法论 | `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` |
| 35 | 上架与 AI 披露合规 | — |
| 36 | 全书收官 | — |

### 书三《RAG 从入门到项目实践》（卷一—卷二—卷三—卷四—卷五）

- 书稿定位：xr-know-028，第 1、3、4、5、6、7、8、9、10、11、12、13、16、17、18、19、20、21、22、23、24、25、27、28 章正文代码块挂本仓 `source=` 锚点
- 配套版本：`v0.1.10-20261215`（registry 冻结 tag，代码以此为准）

| 章 | 章题 | 对应源文件 |
| :--- | :--- | :--- |
| 1 | 为什么企业需要 RAG：大模型不知道你的业务 | — |
| 3 | 开发环境与技术栈总览 | `src/saas_identity_platform_fastapi/app.py` + `src/saas_identity_platform_fastapi/entities.py` + `pyproject.toml` + `src/saas_identity_platform_fastapi/impl/config.py` + `tests/conftest.py` |
| 4 | 第一个可运行的 RAG：最小完整管线 | — |
| 5 | 双仓语料盘点：你的系统里有什么值得检索 | — |
| 6 | 分块：切多细才检索得到 | — |
| 7 | 向量化：嵌入模型的选型与实测 | — |
| 8 | 向量库与索引：从临时向量库到生产向量库 | `src/saas_identity_platform_fastapi/entities.py` + `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `tests/test_tenant_plane.py` |
| 9 | 检索优化一：混合检索与重排 | — |
| 10 | 生成端：让回答忠于检索结果 | — |
| 11 | 组装成服务：最小可用的 RAG API | `src/saas_identity_platform_fastapi/app.py` + `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/oauth_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/apis/oauth_api.py` + `src/saas_identity_platform_fastapi/apis/oauth_api_base.py` + `src/saas_identity_platform_fastapi/models/authorize_code_request.py` + `src/saas_identity_platform_fastapi/models/create_o_auth_client_request.py` + `src/saas_identity_platform_fastapi/models/current_user.py` + `src/saas_identity_platform_fastapi/models/effective_menu_node.py` + `src/saas_identity_platform_fastapi/models/locked_account_response.py` + `src/saas_identity_platform_fastapi/models/login_request.py` + `src/saas_identity_platform_fastapi/models/login_response.py` + `src/saas_identity_platform_fastapi/models/o_auth_authorize200_response.py` + `src/saas_identity_platform_fastapi/models/o_auth_client.py` + `src/saas_identity_platform_fastapi/models/o_auth_client_public_info.py` + `src/saas_identity_platform_fastapi/models/sessions_login_default_response.py` + `src/saas_identity_platform_fastapi/models/switch_tenant_response.py` + `src/saas_identity_platform_fastapi/models/sys_user.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `src/saas_identity_platform_fastapi/models/token_request.py` + `src/saas_identity_platform_fastapi/models/token_response.py` + `src/saas_identity_platform_fastapi/models/update_o_auth_client_request.py` + `tests/conftest.py` |
| 12 | saas 案例一：多租户身份平台的文档问答 | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_role_menus_api_base.py` + `src/saas_identity_platform_fastapi/models/admin_tenants_list_tenants200_response.py` + `src/saas_identity_platform_fastapi/models/create_sys_user_request.py` + `src/saas_identity_platform_fastapi/models/create_tenant_request.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/models/set_sys_role_menus_request.py` + `src/saas_identity_platform_fastapi/models/sys_menu.py` + `src/saas_identity_platform_fastapi/models/sys_role.py` + `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/models/tenant_member_status.py` + `src/saas_identity_platform_fastapi/models/tenant_member_user_view.py` + `src/saas_identity_platform_fastapi/models/tenant_members_change_tenant_user_status_request.py` + `src/saas_identity_platform_fastapi/models/tenant_members_list_tenant_users200_response.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `src/saas_identity_platform_fastapi/models/update_sys_user_request.py` + `src/saas_identity_platform_fastapi/models/update_tenant_request.py` + `tests/test_tenant_plane.py` + `tests/test_permission_menu.py` |
| 13 | saas 案例二：权限感知检索（谁能检索到什么） | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api_base.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `tests/test_auth_foundation.py` + `tests/test_tenant_plane.py` |
| 16 | 双仓复用：沉淀共享检索组件 | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api.py` + `src/saas_identity_platform_fastapi/apis/tenant_members_api_base.py` + `tests/test_auth_foundation.py` + `tests/test_tenant_plane.py` |
| 17 | 对话式问答：多轮与追问 | `src/saas_identity_platform_fastapi/impl/assemble.py` + `src/saas_identity_platform_fastapi/impl/auth_impl.py` + `src/saas_identity_platform_fastapi/impl/config.py` + `src/saas_identity_platform_fastapi/impl/context.py` + `src/saas_identity_platform_fastapi/impl/crud.py` + `src/saas_identity_platform_fastapi/impl/errors.py` + `src/saas_identity_platform_fastapi/impl/me_impl.py` + `src/saas_identity_platform_fastapi/impl/security.py` + `src/saas_identity_platform_fastapi/apis/auth_api.py` + `src/saas_identity_platform_fastapi/apis/auth_api_base.py` + `src/saas_identity_platform_fastapi/apis/me_api.py` + `src/saas_identity_platform_fastapi/apis/me_api_base.py` + `tests/test_auth_foundation.py` |
| 18 | 评测体系：没有评测的 RAG 不能上线 | — |
| 19 | 准确率：企业级 RAG 要达到多少 | — |
| 20 | badcase 治理：从个案到分类到机制 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `tests/test_permission_menu.py` |
| 21 | 成本与延迟：让 RAG 在预算内跑 | — |
| 22 | 索引运维：增量、更新与一致性 | `src/saas_identity_platform_fastapi/models/tenant.py` + `src/saas_identity_platform_fastapi/models/tenant_status.py` + `src/saas_identity_platform_fastapi/impl/tenants_impl.py` + `src/saas_identity_platform_fastapi/apis/admin_tenants_api.py` + `tests/test_tenant_plane.py` |
| 23 | 上线：监控、日志与回滚 | — |
| 24 | agentic RAG：让模型决定检索什么 | — |
| 25 | GraphRAG：关系型知识的检索 | `src/saas_identity_platform_fastapi/impl/role_menus_impl.py` + `src/saas_identity_platform_fastapi/models/role_menu_grant.py` + `src/saas_identity_platform_fastapi/impl/members_impl.py` + `src/saas_identity_platform_fastapi/models/set_tenant_member_roles_request.py` + `src/saas_identity_platform_fastapi/models/tenant_membership.py` + `tests/test_permission_menu.py` |
| 27 | saas 项目收官：身份平台 RAG 全链复盘 | — |
| 28 | lab 项目收官与全书总结：两个系统，一套方法 | — |
## 快速链接

- [CLAUDE.md](CLAUDE.md) — 开发约定与编码规范
- [系统架构.md](docs/ARCHITECTURE.md) — 结构 / 边界 / 数据流 / 决策
- [功能规格.md](docs/functions/function-tree.md) — 功能名称、描述与验收标准
- [未来开发计划](PLAN.md) — 待办与迭代方向
- [更新日志](CHANGELOG.md) — 版本变更记录
