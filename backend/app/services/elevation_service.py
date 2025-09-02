import httpx
from typing import Optional
from app.core.config import settings
from app.models.location import ElevationInfo


class ElevationService:
    """Google Elevation API 서비스"""
    
    def __init__(self):
        self.api_key = settings.google_elevation_key
        self.base_url = "https://maps.googleapis.com/maps/api/elevation/json"
    
    async def get_elevation_info(self, latitude: float, longitude: float) -> ElevationInfo:
        """고도 정보 조회"""
        try:
            async with httpx.AsyncClient() as client:
                params = {
                    "locations": f"{latitude},{longitude}",
                    "key": self.api_key
                }
                
                response = await client.get(
                    self.base_url,
                    params=params,
                    timeout=10.0
                )
                response.raise_for_status()
                
                data = response.json()
                
                if data.get("status") == "OK" and data.get("results"):
                    result = data["results"][0]
                    
                    return ElevationInfo(
                        elevation=result.get("elevation"),
                        resolution=result.get("resolution")
                    )
                
                return ElevationInfo()
                
        except httpx.HTTPStatusError as e:
            print(f"Google Elevation API HTTP 에러: {e}")
            return ElevationInfo()
        except Exception as e:
            print(f"Google Elevation API 에러: {e}")
            return ElevationInfo()

