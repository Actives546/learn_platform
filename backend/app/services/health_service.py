from datetime import datetime
from app.config.settings import settings
from app.config.database import test_db_connection
from app.utils.redis_client import redis_client
from app.schemas.health import (
    HealthCheck,
    DatabaseHealthCheck,
    RedisHealthCheck,
    FullHealthCheck
)


class HealthService:
    @staticmethod
    def get_health_check() -> HealthCheck:
        return HealthCheck(
            status="healthy",
            timestamp=datetime.utcnow(),
            version=settings.PROJECT_VERSION,
            message=f"{settings.PROJECT_NAME} is running"
        )

    @staticmethod
    def get_database_health() -> DatabaseHealthCheck:
        connected, message = test_db_connection()
        return DatabaseHealthCheck(
            db_status="connected" if connected else "disconnected",
            db_message=message,
            connected=connected
        )

    @staticmethod
    def get_redis_health() -> RedisHealthCheck:
        connected, message = redis_client.test_connection()
        return RedisHealthCheck(
            redis_status="connected" if connected else "disconnected",
            redis_message=message,
            connected=connected
        )

    @staticmethod
    def get_full_health_check() -> FullHealthCheck:
        backend_health = HealthService.get_health_check()
        db_health = HealthService.get_database_health()
        redis_health = HealthService.get_redis_health()

        all_connected = db_health.connected and redis_health.connected
        overall_status = "healthy" if all_connected else "degraded"

        return FullHealthCheck(
            overall_status=overall_status,
            backend=backend_health,
            database=db_health,
            redis=redis_health,
            timestamp=datetime.utcnow()
        )

    @staticmethod
    def test_redis_operations() -> dict:
        test_key = "health:test:key"
        test_value = "hello_redis"
        
        try:
            redis_client.set(test_key, test_value, expire=60)
            read_value = redis_client.get(test_key)
            redis_client.delete(test_key)
            
            return {
                "status": "success",
                "operations": {
                    "set": "success",
                    "get": "success" if read_value == test_value else "failed",
                    "delete": "success"
                },
                "test_value_set": test_value,
                "test_value_read": read_value,
                "message": "Redis读写测试成功"
            }
        except Exception as e:
            return {
                "status": "failed",
                "operations": {
                    "set": "failed",
                    "get": "failed",
                    "delete": "failed"
                },
                "message": f"Redis读写测试失败: {str(e)}"
            }


health_service = HealthService()
