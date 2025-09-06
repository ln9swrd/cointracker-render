# -*- coding: utf-8 -*-
"""
Render 배포용 FastAPI 애플리케이션
"""
import os
from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="CoinTracker API", 
    description="코인 추적 서비스 - Render 배포",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "🎉 CoinTracker API 성공적으로 배포됨! (Render)",
        "timestamp": datetime.now().isoformat(),
        "status": "healthy",
        "platform": "Render.com"
    }

@app.get("/health")
async def health():
    return {
        "status": "ok", 
        "service": "cointracker",
        "platform": "render"
    }

@app.get("/api/test")
async def test():
    return {
        "message": "API 테스트 성공! 🚀",
        "timestamp": datetime.now().isoformat(),
        "features": ["무료 배포", "자동 HTTPS", "빠른 성능"]
    }

@app.get("/api/coins/popular")
async def popular_coins():
    # 데모 데이터
    return {
        "success": True,
        "data": [
            {"symbol": "BTC", "name": "Bitcoin", "rank": 1},
            {"symbol": "ETH", "name": "Ethereum", "rank": 2},
            {"symbol": "ADA", "name": "Cardano", "rank": 3}
        ],
        "platform": "Render",
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 10000))  # Render는 기본적으로 10000 포트
    uvicorn.run(app, host="0.0.0.0", port=port)
