from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.models.location import LocationRequest, LocationInfo, ErrorResponse
from app.services.location_service import LocationService

router = APIRouter(prefix="/api/v1", tags=["location"])

# 서비스 인스턴스 생성
location_service = LocationService()


@router.post("/location-info", response_model=LocationInfo)
async def get_location_info(request: LocationRequest):
    """
    위도/경도를 받아서 통합 위치 정보를 반환합니다.
    
    - **latitude**: 위도 (-90 ~ 90)
    - **longitude**: 경도 (-180 ~ 180)
    """
    try:
        location_info = await location_service.get_location_info(
            request.latitude, 
            request.longitude
        )
        return location_info
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"위치 정보 조회 중 오류가 발생했습니다: {str(e)}"
        )


@router.get("/location-info", response_model=LocationInfo)
async def get_location_info_get(
    latitude: float = Query(..., ge=-90, le=90, description="위도"),
    longitude: float = Query(..., ge=-180, le=180, description="경도")
):
    """
    GET 방식으로 위도/경도를 받아서 통합 위치 정보를 반환합니다.
    
    - **latitude**: 위도 (-90 ~ 90)
    - **longitude**: 경도 (-180 ~ 180)
    """
    try:
        location_info = await location_service.get_location_info(latitude, longitude)
        return location_info
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"위치 정보 조회 중 오류가 발생했습니다: {str(e)}"
        )


@router.get("/health")
async def health_check():
    """헬스 체크 엔드포인트"""
    return {"status": "healthy", "service": "smartfarm-location-api"}

