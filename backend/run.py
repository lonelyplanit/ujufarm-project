#!/usr/bin/env python3
"""
스마트팜 위치 정보 API 서버 실행 스크립트
"""

import uvicorn
from app.core.config import settings

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=8000,
        reload=True,
        log_level="info"
    )

