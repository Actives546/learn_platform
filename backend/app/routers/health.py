from fastapi import APIRouter
from app.schemas.health import (
    HealthCheck,
    DatabaseHealthCheck,
    RedisHealthCheck,
    FullHealthCheck
)
from app.services.health_service import health_service

router = APIRouter(prefix="/health", tags=["健康检查"])


@router.get("", response_model=HealthCheck, summary="后端健康检查")
def health_check():
    return health_service.get_health_check()


@router.get("/db", response_model=DatabaseHealthCheck, summary="数据库连接检查")
def db_health_check():
    return health_service.get_database_health()


@router.get("/redis", response_model=RedisHealthCheck, summary="Redis连接检查")
def redis_health_check():
    return health_service.get_redis_health()


@router.get("/full", response_model=FullHealthCheck, summary="完整健康检查")
def full_health_check():
    return health_service.get_full_health_check()


@router.get("/redis/test", summary="Redis读写测试")
def redis_operations_test():
    return health_service.test_redis_operations()
