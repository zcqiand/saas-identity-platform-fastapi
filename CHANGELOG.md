# 更新日志

## [Unreleased]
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
