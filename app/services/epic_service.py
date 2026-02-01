from datetime import datetime, timedelta
from app.clients.nasa_client import NasaClient
from app.appsettings import settings

class EpicService:
    @staticmethod
    async def fetch_range(start: datetime, end: datetime):
        results = []
        current = start
        
        while current <= end:
            date_str = current.strftime("%Y-%m-%d")
            endpoint = f"natural/date/{date_str}" 
            data = await NasaClient.get_data(endpoint)
            
            if data:
                for item in data:
                    img_url = (f"{settings.NASA_ARCHIVE_URL}/natural/"
                              f"{current.year}/{current.month:02d}/{current.day:02d}/png/{item['image']}.png")
                    
                    results.append({
                        "image": item["image"],
                        "date": item["date"],
                        "collection": "natural",
                        "image_url": img_url,
                        "caption": item.get("caption", "Earth in natural state")
                    })
            
            current += timedelta(days=1)
        return results