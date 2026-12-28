# 更新日志

## [Unreleased]

- chore(tree): **M00.F02.I06 树行翻废弃（2026-12-08 人裁① invitations 链全家族退役的树面收口，2026-12-28 批 C 挂账清偿；本仓无 I07 行）**——人批 tree-change 提案（废弃类人裁，令牌单笔 Edit 翻行），代码面零 invitations 残留（全仓扫描在案）。门 L5 exit 0（69 条引用完整）。兄弟仓同步：邀请链树面收口 12 仓满格收官（miniprogram/angular/react/flutter 先行批 + 本批 8 仓）。
- fix(test): `test_oauth_token_race` authorize payload 补 scope 必填字段（2026-12-22）。
  2026-12-08 契约回放 be397ae 把生成面 `AuthorizeCodeRequest.scope` 收紧为
  `min_length=1`，本测试 payload 未随波——缺 scope 吃 FastAPI 422
  `{detail:[…]}`（family 错误信封无 `code` 键）→ 测试 KeyError 假相，门 L4 连红
  （gate --all 2026-12-22、隔离复跑、重灌 saas_test 后复跑、单跑 -x 四跑在案，
  红证据与跑序无关=确定性）。修法仅 tests/test_oauth_token_race.py `_authorize`
  payload 加 `"scope": "lab.read lab.write"`（仓内正典值，test_auth_foundation.py:50）。
  修后 race 文件 2/2 绿、全门 L0-L5 exit 0（81 passed）。
  兄弟仓同步清单：无（payload 缺失为本测试独有；django/rails 等同形测试已在
  2026-12-08 批随波带 scope）。

- ci(contract-baseline): 双闸之二接线——本仓 vs nextjs 基准 CT 比对 job（2026-12-15
  人裁，REQ-2026-046；job 形状照 saas-identity-platform-laravel ci.yml
  contract-baseline job 正典镜像，run 49529641800 绿基座）。真 nextjs :5101 +
  本仓 :5107 双起服，CT 全量 `CONTRACT_TARGETS=nextjs,fastapi`（nextjs oracle，
  c34afec 缺基准 fail-fast）；ephemeral service PG saas_p2_test + shared
  migrate/seed；uvicorn 直跑（Dockerfile CMD 同款，Linux runner 无 Windows
  proactor 坑不加 SelectorEventLoop guard）；`deploy.needs` 扩为
  `[test, contract-baseline]`。

- fix(api): oauth authorize 缺/空 scope 422 对齐人裁③钉（2026-12-08）。人裁③批回放时
  生成面 pydantic `min_length=1` 已就位，但手写组合根 `app.py` 全局
  `RequestValidationError` handler 把校验错误统一折成家族 400 BAD_REQUEST 口径，
  /oauth/authorize 缺/空 scope 实得 400 非 422——2026-12-15 CT baseline 盘点
  STRUCT-RED 单条即此。修法：handler 对 `/api/v1/oauth/authorize` 路径豁免，
  委托 fastapi 原生 `request_validation_exception_handler`（pydantic 语义 422，
  `{detail:[…]}` 形状），其余端点家族 400 口径不变。红灯证据 2026-12-15T19:36
  （CT tests/oauth.test.ts「缺/空 scope」fastapi 期望 422 实得 400，单文件复跑在案）；
  修后双靶 CT 全量复跑 214/214 绿。改面仅 `src/saas_identity_platform_fastapi/app.py`
  一处（+import +4 行豁免）。

- refactor(contract 回放 2026-12-08 人裁①③批)：**invitations 退役 + oauth authorize
  scope 必填**，shared 0aa9bf7（Phase A）回放本仓。
  ①shared op `POST /tenants/{tenantId}/members/invitations`（M00.F02.I06）移除
  （nextjs 缺失 405 阻塞 flutter，人裁按退役处理）——生成区重跑 `gen-shared.sh`：
  TenantMembersApi/Base 删 invite 方法、TenantMember/TenantMemberView/
  TenantMembersInviteTenantUserRequest 三 DTO 删；手写 `impl/members_impl.py` 删
  `tenant_members_invite_tenant_user` 与 `_user_dto`/`_member_dto` 旧嵌套视图 helper
  （I42 嵌套 view 唯一消费面随退）；`tests/test_tenant_plane.py` M00.F02.I06 用例
  整体删除（退役注记在案）。
  ②shared `AuthorizeCodeRequest.scope` optional→required（`@minLength(1)`）——
  生成面 pydantic `Annotated[str, Field(min_length=1, strict=True)]` 免费获得，
  缺/空 scope 422（验证层拒绝先于鉴权）；`tests/test_auth_foundation.py` `_authorize`
  helper 补 `scope: 'lab.read lab.write'`（人裁③语义下缺 scope 请求 422，非新红）。
  随批诚实守卫两件（欠账另批在册）：password 契约 optional（REQ-2026-038）后
  members create 路径 None→400（本仓「重建即复用」M00.F02.I02 尚未实装）；生成区
  admin_users_api 三件（M01.F05.I01 listSysUsers）untracked 随批入库（此前 gen 产物
  从未消费提交）。
  兄弟仓同步清单（同批回放）：shared（主批）/ nextjs（零改动）/ aspnetcore /
  springboot / rails / laravel / kotlin / contract-test / flutter（codegen + 邀请 UI
  移除）；go / django 探明零改动。

- chore(cors): SAAS_CORS_ALLOWED_ORIGINS 白名单补 saas-angular prod origin（2026-12-07，
  angular 进切换器七栈注册表前置件，lab-nextjs 30cdb3d / lab-rules 3cf4a3e 同款形状）。
  saas-angular SPA prod 浏览器可切换直连本后端（切换器 knownBackendsFor prod 域名表）。
  deploy 脚本三处（bootstrap printf / append_if_missing / origin 级 reconcile loop）补 https://saas-angular.xiangru.uk；.env.example dev 表补
  http://localhost:5112（angular dev server）。零代码面改动。兄弟仓同步清单：
  saas-aspnetcore（鉴权根修批同批落）、saas-nextjs（已含 saas-angular reconcile）、
  saas-laravel（ACAO=* 天然放行）、saas-angular（注册表扩容批本批）。

- fix(tenant): 读侧两态转正——`_tenant_dto` 从恒 `active` 改为 `row.status==1→active，其余（0 及历史 2/3）→suspended`（2026-12-05 人裁，全家族 tenant status 两态收敛批：1=active / 0=suspended）。写侧不动（ACTIVE→1 / 其他→0 早已 1/0）；模块头与测试内「springboot 参照：读路径恒 active」quirk 注记清除。红先证据 2026-12-05T19:52（新测试 `test_admin_get_tenant_status_two_state_readback` 直插 status=0/2 两行读回断言，现状恒 active 红）。全门 L0-L5 exit 0（81 passed）。
  - 兄弟仓同步清单（tenant status 两态收敛，同批回放）：nextjs（两路由读写两侧 1/0）、aspnetcore（StatusEnumMaps 读写两侧）、django（serializers + view）、rails（读侧 quirk 转正）、laravel（读侧 quirk 转正）、springboot（读侧 quirk 转正）、shared（seed-db 灌库映射 tenant 专用两态 + ADR）

格式照 `v<MAJOR>.<MINOR>.<PATCH>-<YYYYMMDD>`（tag 即放行：全量回归绿后打 tag）。

历史版本（tag 底账，明细见 git log）：

- `v0.1.8-20261011`（2026-10-11）— fix(ci): 冒烟步骤补 SAAS_CORS_ALLOWED_ORIGINS——c7db722 fail-fast 必读键漏配
- `v0.1.7-20261007`（2026-10-07）— feat(cors): SAAS_CORS_ALLOWED_ORIGINS 接线 CORSMiddleware——saas-flutter dev 5108 直连前提（Phase 2 T4）
- `v0.1.6-20261006`（2026-10-06）— chore(env): 补 .env.example/.env.test 两件套——5.104 L0.5 三件套对齐
- `v0.1.5-20261004`（2026-10-04）— chore(gitignore): 补 .env/.env.*.local 屏蔽——env 泄漏纪律
- `v0.1.4-20261003`（2026-10-03）— fix: /me/menus 单路由豁免 exclude_none——根 sentinel parentId:null 是家族已裁决形状
- `v0.1.3-20261002`（2026-10-02）— fix(deploy): sqlalchemy/psycopg2 升进主依赖——prod 首航镜像炸根因
- `v0.1.2-20261002`（2026-10-02）— fix(ci): workflow 触发器补 tags: ["v*"]——首署 tag 未触发根因
- `v0.1.0-20261002`（2026-10-02）— docs(req): REQ-2026-007 根路径跳转 Swagger 对齐文档——功能影响 0（基础设施端点不进树，待评审）
