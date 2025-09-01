import httpx
from typing import Optional, Dict, Any
from app.core.config import settings
from app.models.location import AdministrativeInfo


class KakaoService:
    """Kakao API 서비스"""
    
    def __init__(self):
        self.api_key = settings.kakao_api_key
        self.base_url = "https://dapi.kakao.com/v2/local/geo/coord2address.json"
    
    async def get_administrative_info(self, latitude: float, longitude: float) -> AdministrativeInfo:
        """위도/경도로 행정구역 정보 조회"""
        try:
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": f"KakaoAK {self.api_key}"
                }
                params = {
                    "x": str(longitude),
                    "y": str(latitude),
                    "input_coord": "WGS84"
                }
                
                response = await client.get(
                    self.base_url,
                    headers=headers,
                    params=params,
                    timeout=10.0
                )
                response.raise_for_status()
                
                data = response.json()
                
                if data.get("documents"):
                    address_info = data["documents"][0]["address"]
                    
                    return AdministrativeInfo(
                        address=address_info.get("address_name"),
                        city=address_info.get("region_1depth_name"),
                        district=address_info.get("region_2depth_name"),
                        region=address_info.get("region_3depth_name"),
                        country="대한민국"
                    )
                
                return AdministrativeInfo()
                
        except httpx.HTTPStatusError as e:
            print(f"Kakao API HTTP 에러: {e}")
            return AdministrativeInfo()
        except Exception as e:
            print(f"Kakao API 에러: {e}")
            return AdministrativeInfo()
