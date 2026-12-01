"""Redis bağlantısı (REDIS_URL). Testlerde set_redis ile fakeredis verilir."""
from __future__ import annotations

import os
from typing import Any, Optional

# Kuyruk işçisinin BLPOP ile yeni iş beklediği süre (sn).
BLPOP_TIMEOUT_SEC = 5
# redis-py 8'de varsayılan socket_timeout 5 sn. BLPOP beklemesiyle aynı olunca boş kuyrukta yanıt gelmeden
# bağlantı kesiliyordu (sürekli TimeoutError, o anda gelen işin kaybolma riski). Her zaman BLPOP'tan uzun olmalı.
SOCKET_TIMEOUT_SEC = BLPOP_TIMEOUT_SEC + 10

_redis: Optional[Any] = None


def enabled() -> bool:
    return bool(os.environ.get("REDIS_URL")) or _redis is not None


def get_redis():
    global _redis
    if _redis is None:
        import redis.asyncio as aioredis

        _redis = aioredis.from_url(
            os.environ["REDIS_URL"],
            decode_responses=True,
            health_check_interval=30,
            socket_timeout=SOCKET_TIMEOUT_SEC,
        )
    return _redis


def set_redis(r) -> None:
    global _redis
    _redis = r
