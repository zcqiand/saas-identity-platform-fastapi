# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from saas_identity_platform_fastapi.apis.admin_users_api_base import BaseAdminUsersApi
import saas_identity_platform_fastapi.impl

from fastapi import (  # noqa: F401
    APIRouter,
    Body,
    Cookie,
    Depends,
    Form,
    Header,
    HTTPException,
    Path,
    Query,
    Response,
    Security,
    status,
)

from saas_identity_platform_fastapi.models.extra_models import TokenModel  # noqa: F401
from pydantic import StrictInt, StrictStr
from typing import Optional
from saas_identity_platform_fastapi.models.admin_users_list_sys_users200_response import AdminUsersListSysUsers200Response
from saas_identity_platform_fastapi.models.error_response import ErrorResponse


router = APIRouter()

ns_pkg = saas_identity_platform_fastapi.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.get(
    "/api/v1/admin/users",
    responses={
        200: {"model": AdminUsersListSysUsers200Response, "description": "The request has succeeded."},
        "default": {"model": ErrorResponse, "description": "An unexpected error response."},
    },
    tags=["admin-users"],
    response_model_by_alias=True,
)
async def admin_users_list_sys_users(
    query: Optional[StrictStr] = Query(None, description="", alias="query"),
    page: Optional[StrictInt] = Query(None, description="", alias="page"),
    page_size: Optional[StrictInt] = Query(None, description="", alias="pageSize"),
) -> AdminUsersListSysUsers200Response:
    """分页：page 0 基（Spring Data Pageable），首页 page&#x3D;0；pageSize 每页条数。query 模糊匹配 username/email（contains，大小写不敏感），缺省列全量。"""
    if not BaseAdminUsersApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseAdminUsersApi.subclasses[0]().admin_users_list_sys_users(query, page, page_size)
