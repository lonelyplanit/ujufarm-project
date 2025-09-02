import httpx
import logging
from typing import Optional, Dict, Any
from app.core.config import settings
from app.models.location import AdministrativeInfo

# 로깅 설정
logger = logging.getLogger(__name__)


class KakaoService:
    """Kakao API 서비스"""
    
    def __init__(self):
        self.api_key = settings.kakao_api_key
        self.base_url = "https://dapi.kakao.com/v2/local/geo/coord2address.json"
        
        # API 키 검증
        if not self.api_key or self.api_key == "your_kakao_api_key_here":
            logger.warning("Kakao API 키가 설정되지 않았습니다.")
    
    async def get_administrative_info(self, latitude: float, longitude: float) -> AdministrativeInfo:
        """위도/경도로 행정구역 정보 조회"""
        try:
            # API 키 검증
            if not self.api_key or self.api_key == "your_kakao_api_key_here":
                logger.error("Kakao API 키가 유효하지 않습니다.")
                return self._get_fallback_info(latitude, longitude)
            
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": f"KakaoAK {self.api_key}"
                }
                params = {
                    "x": str(longitude),
                    "y": str(latitude),
                    "input_coord": "WGS84"
                }
                
                logger.info(f"Kakao API 요청: lat={latitude}, lng={longitude}")
                
                response = await client.get(
                    self.base_url,
                    headers=headers,
                    params=params,
                    timeout=10.0
                )
                
                logger.info(f"Kakao API 응답 상태: {response.status_code}")
                
                if response.status_code == 401:
                    logger.error("Kakao API 인증 실패 - API 키를 확인하세요")
                    return self._get_fallback_info(latitude, longitude)
                
                if response.status_code == 429:
                    logger.warning("Kakao API 요청 한도 초과")
                    return self._get_fallback_info(latitude, longitude)
                
                response.raise_for_status()
                data = response.json()
                
                logger.debug(f"Kakao API 응답: {data}")
                
                if data.get("documents") and len(data["documents"]) > 0:
                    address_info = data["documents"][0]["address"]
                    
                    admin_info = AdministrativeInfo(
                        address=address_info.get("address_name"),
                        city=address_info.get("region_1depth_name"),
                        district=address_info.get("region_2depth_name"),
                        region=address_info.get("region_3depth_name"),
                        country="대한민국"
                    )
                    
                    logger.info(f"행정구역 정보 조회 성공: {admin_info.city} {admin_info.district}")
                    return admin_info
                else:
                    logger.warning("Kakao API에서 주소 정보를 찾을 수 없습니다.")
                    return self._get_fallback_info(latitude, longitude)
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Kakao API HTTP 에러: {e.response.status_code} - {e.response.text}")
            return self._get_fallback_info(latitude, longitude)
        except httpx.RequestError as e:
            logger.error(f"Kakao API 요청 에러: {e}")
            return self._get_fallback_info(latitude, longitude)
        except Exception as e:
            logger.error(f"Kakao API 예상치 못한 에러: {e}")
            return self._get_fallback_info(latitude, longitude)
    
    def _get_fallback_info(self, latitude: float, longitude: float) -> AdministrativeInfo:
        """API 실패 시 기본 정보 반환"""
        # 한국 내 좌표인지 확인 (대략적인 범위)
        if 33.0 <= latitude <= 38.5 and 124.5 <= longitude <= 132.0:
            return AdministrativeInfo(
                address=f"위도: {latitude:.4f}, 경도: {longitude:.4f}",
                city="한국",
                district="지역 정보 없음",
                region="API 조회 실패",
                country="대한민국"
            )
        else:
            return AdministrativeInfo(
                address=f"위도: {latitude:.4f}, 경도: {longitude:.4f}",
                city="알 수 없음",
                district="지역 정보 없음",
                region="API 조회 실패",
                country="알 수 없음"
            )
