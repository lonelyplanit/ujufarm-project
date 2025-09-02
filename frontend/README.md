# 스마트팜 위치 정보 시스템 (Frontend)

React + TypeScript + Vite 기반의 스마트팜 위치 정보 시스템 프론트엔드입니다.

## 🚀 기능

- **인터랙티브 지도**: Leaflet을 사용한 지도 UI
- **위치 정보 조회**: 지도 클릭 시 실시간 위치 정보 조회
- **통합 정보 표시**: 행정구역, 날씨, 고도, 대기질 정보를 한 번에 표시
- **반응형 디자인**: 모바일 및 데스크톱 최적화
- **에러 핸들링**: 사용자 친화적인 에러 메시지

## 📋 요구사항

- Node.js 16+
- npm 또는 yarn
- React 18+
- TypeScript

## 🛠️ 설치 및 실행

### 1. 의존성 설치

```bash
cd frontend
npm install
```

### 2. 환경 변수 설정

```bash
# .env 파일 생성
cp .env.example .env

# .env 파일 편집
VITE_API_BASE_URL=http://localhost:8000
```

### 3. 개발 서버 실행

```bash
npm run dev
```

브라우저에서 `http://localhost:3000`으로 접속하세요.

### 4. 빌드

```bash
npm run build
```

## 🏗️ 프로젝트 구조

```
frontend/
├── src/
│   ├── components/
│   │   ├── Map.tsx              # 지도 컴포넌트
│   │   ├── Map.css              # 지도 스타일
│   │   ├── LocationDetailPanel.tsx  # 위치 상세 정보 패널
│   │   └── LocationDetailPanel.css  # 패널 스타일
│   ├── services/
│   │   └── api.ts               # API 서비스
│   ├── types/
│   │   └── location.ts          # TypeScript 타입 정의
│   ├── utils/                   # 유틸리티 함수
│   ├── App.tsx                  # 메인 앱 컴포넌트
│   ├── App.css                  # 앱 스타일
│   ├── main.tsx                 # 앱 진입점
│   └── index.css                # 전역 스타일
├── public/                      # 정적 파일
├── package.json                 # 의존성 및 스크립트
├── vite.config.ts              # Vite 설정
└── index.html                   # HTML 템플릿
```

## 🔧 주요 컴포넌트

### Map.tsx
- Leaflet 지도 렌더링
- 지도 클릭 이벤트 처리
- 마커 표시 및 팝업
- API 호출 및 상태 관리

### LocationDetailPanel.tsx
- 위치 정보 표시
- 로딩 및 에러 상태 처리
- 반응형 레이아웃

### api.ts
- 백엔드 API 통신
- 에러 핸들링
- 타입 안전성 보장

## 🎨 스타일링

- **CSS Grid & Flexbox**: 반응형 레이아웃
- **CSS Variables**: 테마 관리
- **Media Queries**: 모바일 최적화
- **Modern CSS**: 최신 CSS 기능 활용

## 🔌 API 연동

### 엔드포인트

- `GET /api/v1/location-info`: 위치 정보 조회
- `GET /api/v1/health`: 헬스 체크

### 환경 변수

| 변수명 | 설명 | 기본값 |
|--------|------|--------|
| `VITE_API_BASE_URL` | 백엔드 API URL | http://localhost:8000 |

## 🚀 배포

### Vercel 배포

```bash
npm run build
vercel --prod
```

### Netlify 배포

```bash
npm run build
netlify deploy --prod --dir=dist
```

### AWS Amplify 배포

1. Amplify 콘솔에서 새 앱 생성
2. GitHub 저장소 연결
3. 빌드 설정 자동 감지
4. 배포 완료

## 🔍 문제 해결

### 일반적인 문제들

1. **CORS 오류**: 백엔드 CORS 설정 확인
2. **API 연결 실패**: 백엔드 서버 실행 상태 확인
3. **지도 로딩 실패**: 인터넷 연결 및 Leaflet CDN 확인

### 개발 도구

```bash
# 린트 검사
npm run lint

# 타입 체크
npx tsc --noEmit

# 빌드 미리보기
npm run preview
```

## 📝 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

