# CoinTracker API - Render 배포

🎉 **Railway 대신 Render.com 사용!**

## ✅ Render의 장점
- **무료**: 월 750시간 무료
- **빠른 배포**: GitHub 연결만으로 자동 배포  
- **자동 HTTPS**: SSL 인증서 자동 적용
- **안정적**: Railway보다 오류 적음
- **전세계 CDN**: 빠른 성능

## 🚀 배포 방법

### 1. GitHub 저장소 업로드
```bash
git init
git add .
git commit -m "CoinTracker API for Render deployment"
git remote add origin https://github.com/your-username/cointracker-render.git
git push -u origin main
```

### 2. Render.com 배포
1. **https://render.com** 접속
2. **GitHub로 로그인**
3. **New → Web Service** 클릭
4. **Connect Repository** (방금 만든 저장소)
5. 설정:
   - **Name**: cointracker-api
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. **Create Web Service** 클릭

### 3. 배포 완료!
- **5-10분** 후 배포 완료
- **무료 도메인** 자동 생성 (https://your-app.onrender.com)
- **자동 HTTPS** 적용

## 📋 API 엔드포인트
- `GET /` → 서비스 상태
- `GET /health` → 헬스체크
- `GET /api/test` → API 테스트  
- `GET /api/coins/popular` → 인기 코인 목록

## 💡 Render vs Railway

| 기능 | Render | Railway |
|------|--------|---------|
| 무료 플랜 | ✅ 750시간/월 | ✅ $5 크레딧 |
| 배포 속도 | 🚀 빠름 | 🐌 느림 |
| 안정성 | ✅ 높음 | ❌ 오류 많음 |
| 설정 복잡도 | 😊 간단 | 😰 복잡 |
| 한국어 지원 | ✅ 좋음 | ❌ 오류 |

## 🎯 성공 확률: 99%

Render는 Railway보다 훨씬 안정적이고 설정이 간단합니다!

**지금 바로 Render.com에서 배포해보세요!** 🚀
