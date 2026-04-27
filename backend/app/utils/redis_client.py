import redis
from typing import Optional, Any
from app.config.settings import settings


class RedisClient:
    def __init__(self):
        self._client: Optional[redis.Redis] = None
        self._connection_params = {
            "host": settings.REDIS_HOST,
            "port": settings.REDIS_PORT,
            "db": settings.REDIS_DB,
            "decode_responses": True,
            "socket_connect_timeout": 5,
            "socket_timeout": 5,
        }
        if settings.REDIS_PASSWORD:
            self._connection_params["password"] = settings.REDIS_PASSWORD

    @property
    def client(self) -> redis.Redis:
        if self._client is None:
            self._client = redis.Redis(**self._connection_params)
        return self._client

    def test_connection(self) -> tuple[bool, str]:
        try:
            self.client.ping()
            return True, "Redis连接成功"
        except Exception as e:
            return False, f"Redis连接失败: {str(e)}"

    def get(self, key: str) -> Optional[str]:
        return self.client.get(key)

    def set(self, key: str, value: Any, expire: Optional[int] = None) -> bool:
        if expire is not None:
            return self.client.setex(key, expire, value)
        return self.client.set(key, value)

    def delete(self, key: str) -> int:
        return self.client.delete(key)

    def exists(self, key: str) -> bool:
        return self.client.exists(key) > 0

    def expire(self, key: str, seconds: int) -> bool:
        return self.client.expire(key, seconds)

    def ttl(self, key: str) -> int:
        return self.client.ttl(key)

    def incr(self, key: str) -> int:
        return self.client.incr(key)

    def decr(self, key: str) -> int:
        return self.client.decr(key)

    def hset(self, name: str, key: str, value: Any) -> int:
        return self.client.hset(name, key, value)

    def hget(self, name: str, key: str) -> Optional[str]:
        return self.client.hget(name, key)

    def hgetall(self, name: str) -> dict:
        return self.client.hgetall(name)

    def hdel(self, name: str, *keys: str) -> int:
        return self.client.hdel(name, *keys)

    def lpush(self, name: str, *values: Any) -> int:
        return self.client.lpush(name, *values)

    def rpush(self, name: str, *values: Any) -> int:
        return self.client.rpush(name, *values)

    def lpop(self, name: str) -> Optional[str]:
        return self.client.lpop(name)

    def rpop(self, name: str) -> Optional[str]:
        return self.client.rpop(name)

    def lrange(self, name: str, start: int, end: int) -> list:
        return self.client.lrange(name, start, end)

    def sadd(self, name: str, *values: Any) -> int:
        return self.client.sadd(name, *values)

    def smembers(self, name: str) -> set:
        return self.client.smembers(name)

    def sismember(self, name: str, value: Any) -> bool:
        return self.client.sismember(name, value)

    def srem(self, name: str, *values: Any) -> int:
        return self.client.srem(name, *values)


redis_client = RedisClient()
