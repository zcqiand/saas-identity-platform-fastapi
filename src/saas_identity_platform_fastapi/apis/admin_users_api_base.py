# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictInt, StrictStr
from typing import Optional
from saas_identity_platform_fastapi.models.admin_users_list_sys_users200_response import AdminUsersListSysUsers200Response
from saas_identity_platform_fastapi.models.error_response import ErrorResponse


class BaseAdminUsersApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseAdminUsersApi.subclasses = BaseAdminUsersApi.subclasses + (cls,)
    async def admin_users_list_sys_users(
        self,
        query: Optional[StrictStr],
        page: Optional[StrictInt],
        page_size: Optional[StrictInt],
    ) -> AdminUsersListSysUsers200Response:
        """分页：page 0 基（Spring Data Pageable），首页 page&#x3D;0；pageSize 每页条数。query 模糊匹配 username/email（contains，大小写不敏感），缺省列全量。"""
        ...
