import httpx
import logging
from typing import Optional
from app.models.location import AdministrativeInfo


logger = logging.getLogger(__name__)


class NominatimService:
    """OpenStreetMap Nominatim 역지오코딩 서비스"""

    def __init__(self, user_agent: Optional[str] = None):
        # Nominatim은 User-Agent를 요구함. 서비스 식별이 가능한 문자열 권장
        self.base_url = "https://nominatim.openstreetmap.org/reverse"
        self.user_agent = user_agent or "smartfarm-location-app/1.0 (contact: example@example.com)"

    async def get_administrative_info(self, latitude: float, longitude: float) -> AdministrativeInfo:
        """위경도로 행정구역 정보 조회 (OSM Nominatim)"""
        try:
            params = {
                "format": "jsonv2",
                "lat": str(latitude),
                "lon": str(longitude),
                "addressdetails": "1",
                "accept-language": "ko",
            }

            headers = {
                "User-Agent": self.user_agent,
            }

            async with httpx.AsyncClient(headers=headers, timeout=10.0) as client:
                logger.info(f"Nominatim API 요청: lat={latitude}, lng={longitude}")
                response = await client.get(self.base_url, params=params)
                response.raise_for_status()

                data = response.json()
                logger.debug(f"Nominatim API 응답: {data}")

                address = data.get("address", {})

                # OSM 필드 매핑 (국가/광역시/구/동 등)
                country = address.get("country") or "대한민국" if address.get("country_code") == "kr" else address.get("country")
                city = (
                    address.get("state")
                    or address.get("region")
                    or address.get("city")
                    or address.get("province")
                )
                district = (
                    address.get("county")
                    or address.get("city_district")
                    or address.get("district")
                    or address.get("borough")
                )
                region = (
                    address.get("suburb")
                    or address.get("town")
                    or address.get("village")
                    or address.get("municipality")
                    or address.get("neighbourhood")
                    or address.get("quarter")
                )

                display_address = data.get("display_name")

                return AdministrativeInfo(
                    address=display_address,
                    city=city,
                    district=district,
                    region=region,
                    country=country,
                )

        except httpx.HTTPStatusError as e:
            logger.error(f"Nominatim API HTTP 에러: {e.response.status_code} - {e.response.text}")
            raise
        except httpx.RequestError as e:
            logger.error(f"Nominatim API 요청 에러: {e}")
            raise
        except Exception as e:
            logger.error(f"Nominatim API 예상치 못한 에러: {e}")
            raise


