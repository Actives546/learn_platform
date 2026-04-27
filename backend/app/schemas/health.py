from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class HealthCheck(BaseModel):
    status: str
    timestamp: datetime
    version: str
    message: Optional[str] = None


class DatabaseHealthCheck(BaseModel):
    db_status: str
    db_message: str
    connected: bool


class RedisHealthCheck(BaseModel):
    redis_status: str
    redis_message: str
    connected: bool


class FullHealthCheck(BaseModel):
    overall_status: str
    backend: HealthCheck
    database: DatabaseHealthCheck
    redis: RedisHealthCheck
    timestamp: datetime
