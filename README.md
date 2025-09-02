# 🌱 스마트팜 위치 정보 시스템

React 기반 프론트엔드와 Python 백엔드로 구현된 스마트팜 정보 시스템입니다. 지도에서 위치를 클릭하면 해당 지역의 행정구역, 날씨, 고도, 대기질 정보를 통합하여 제공합니다.

## 🚀 주요 기능

- **📍 위치 기반 정보 조회**: 지도 클릭으로 실시간 위치 정보 조회
- **🌤️ 다중 API 통합**: Kakao API, OpenWeather API, Google Elevation API 통합
- **📱 반응형 디자인**: 모바일 및 데스크톱 최적화
- **⚡ 비동기 처리**: 병렬 API 호출로 성능 최적화
- **🛡️ 에러 핸들링**: 안정적인 에러 처리 및 사용자 친화적 메시지

## 🏗️ 시스템 아키텍처

```
┌─────────────────┐    HTTP/HTTPS    ┌─────────────────┐
│   Frontend      │ ◄──────────────► │    Backend      │
│   (React)       │                  │   (FastAPI)     │
│                 │                  │                 │
│ - Leaflet Map   │                  │ - Location API  │
│ - Location Info │                  │ - Multi API     │
│ - Responsive UI │                  │ - Error Handling│
└─────────────────┘                  └─────────────────┘
                                              │
                                              ▼
                                    ┌─────────────────┐
                                    │  External APIs  │
                                    │                 │
                                    │ - Kakao API     │
                                    │ - OpenWeather   │
                                    │ - Google Elev.  │
                                    └─────────────────┘
```

## 📁 프로젝트 구조

```
smartfarm-location-system/
├── backend/                    # FastAPI 백엔드
│   ├── app/
│   │   ├── api/               # API 라우터
│   │   ├── core/              # 설정 및 핵심 기능
│   │   ├── models/            # Pydantic 모델
│   │   ├── services/          # 비즈니스 로직
│   │   └── utils/             # 유틸리티
│   ├── requirements.txt       # Python 의존성
│   ├── env.example           # 환경 변수 예시
│   └── README.md             # 백엔드 문서
├── frontend/                   # React 프론트엔드
│   ├── src/
│   │   ├── components/        # React 컴포넌트
│   │   ├── services/          # API 서비스
│   │   ├── types/            # TypeScript 타입
│   │   └── utils/            # 유틸리티
│   ├── package.json          # Node.js 의존성
│   └── README.md             # 프론트엔드 문서
└── README.md                 # 프로젝트 개요
```

## 🛠️ 기술 스택

### Backend
- **Python 3.8+**
- **FastAPI** - 고성능 웹 프레임워크
- **httpx** - 비동기 HTTP 클라이언트
- **Pydantic** - 데이터 검증
- **python-dotenv** - 환경 변수 관리

### Frontend
- **React 18** - 사용자 인터페이스
- **TypeScript** - 타입 안전성
- **Vite** - 빌드 도구
- **Leaflet** - 인터랙티브 지도
- **Axios** - HTTP 클라이언트

### External APIs
- **Kakao API** - 역지오코딩 (행정구역)
- **OpenWeather API** - 날씨 및 대기질
- **Google Elevation API** - 고도 정보

## 🚀 빠른 시작

### 1. 백엔드 설정

```bash
# 백엔드 디렉토리로 이동
cd backend

# 가상환경 생성 (선택사항)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# 환경 변수 설정
cp env.example .env
# .env 파일 편집하여 API 키 설정

# 서버 실행
python run.py
```

### 2. 프론트엔드 설정

```bash
# 프론트엔드 디렉토리로 이동
cd frontend

# 의존성 설치
npm install

# 개발 서버 실행
npm run dev
```

### 3. 브라우저 접속

- 프론트엔드: http://localhost:3000
- 백엔드 API: http://localhost:8000
- API 문서: http://localhost:8000/docs

## 🔧 환경 변수 설정

### Backend (.env)
```env
# API Keys
OPENWEATHER_API_KEY=your_openweather_api_key_here
GOOGLE_ELEVATION_KEY=your_google_elevation_api_key_here
KAKAO_API_KEY=your_kakao_api_key_here

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# CORS Settings
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

### Frontend (.env)
```env
VITE_API_BASE_URL=http://localhost:8000
```

## 📚 API 문서

### 주요 엔드포인트

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/location-info` | 위치 정보 조회 (쿼리 파라미터) |
| `POST` | `/api/v1/location-info` | 위치 정보 조회 (JSON 본문) |
| `GET` | `/api/v1/health` | 헬스 체크 |

### 요청 예시

```bash
# GET 요청
curl "http://localhost:8000/api/v1/location-info?latitude=37.5665&longitude=126.9780"

# POST 요청
curl -X POST "http://localhost:8000/api/v1/location-info" \
  -H "Content-Type: application/json" \
  -d '{"latitude": 37.5665, "longitude": 126.9780}'
```

### 응답 예시

```json
{
  "latitude": 37.5665,
  "longitude": 126.9780,
  "administrative": {
    "address": "서울특별시 중구 세종대로 110",
    "city": "서울특별시",
    "district": "중구",
    "region": "세종로",
    "country": "대한민국"
  },
  "weather": {
    "temperature": 22.5,
    "humidity": 65,
    "pressure": 1013,
    "wind_speed": 3.2,
    "description": "맑음"
  },
  "elevation": {
    "elevation": 45.0,
    "resolution": 9.543
  },
  "air_quality": {
    "aqi": 2,
    "pm2_5": 12.5,
    "pm10": 25.0
  },
  "timestamp": "2024-01-15T10:30:00"
}
```

## 🚀 배포

### Backend 배포 옵션

1. **EC2 (AWS)**
   ```bash
   # Gunicorn 사용
   pip install gunicorn
   gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

2. **Vercel Serverless Functions**
   ```bash
   # vercel.json 설정 후 배포
   vercel --prod
   ```

3. **PythonAnywhere**
   - 웹 앱 생성 후 코드 업로드
   - WSGI 설정

### Frontend 배포 옵션

1. **AWS Amplify**
   - GitHub 저장소 연결
   - 자동 빌드 및 배포

2. **Vercel**
   ```bash
   npm run build
   vercel --prod
   ```

3. **Netlify**
   ```bash
   npm run build
   netlify deploy --prod --dir=dist
   ```

## 🔍 문제 해결

### 일반적인 문제들

1. **CORS 오류**
   - 백엔드 CORS 설정 확인
   - 프론트엔드 URL이 허용 목록에 포함되어 있는지 확인

2. **API 키 오류**
   - `.env` 파일에 올바른 API 키 설정
   - API 키 사용량 및 제한 확인

3. **지도 로딩 실패**
   - 인터넷 연결 확인
   - Leaflet CDN 접근 가능 여부 확인

### 로그 확인

```bash
# 백엔드 로그
tail -f backend/logs/app.log

# 프론트엔드 개발 서버 로그
npm run dev
```

## 🤝 기여하기

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

## 📞 연락처

프로젝트에 대한 문의사항이 있으시면 이슈를 생성해주세요.

---

**스마트팜 위치 정보 시스템** - 지능형 농업을 위한 위치 기반 정보 플랫폼 🌱

