import requests
from typing import List, Dict, Any
from ..config import Config

class UnsplashService:
    """Service to handle Unsplash Image Sourcing."""
    
    def __init__(self, access_key: str = None):
        self.access_key = access_key or Config.UNSPLASH_ACCESS_KEY
        if not self.access_key:
            raise ValueError("Unsplash Access Key is required.")

    def search_images(self, query: str, count: int = Config.DEFAULT_CANDIDATE_COUNT) -> List[Dict[str, str]]:
        """
        Step 1: Image Sourcing
        Fetch candidate images from Unsplash.
        """
        params = {
            "query": query,
            "per_page": count,
            "client_id": self.access_key,
        }
        
        try:
            response = requests.get(Config.UNSPLASH_SEARCH_ENDPOINT, params=params, timeout=10)
            response.raise_for_status()
        except Exception as e:
            raise RuntimeError(f"Unsplash search failed: {e}")

        data = response.json()
        results = data.get("results", [])
        
        if not results:
            raise ValueError(f"No images found for query: '{query}'")

        images = []
        for item in results:
            images.append({
                "id": item["id"],
                "thumb_url": item["urls"].get("thumb"),
                "full_url": item["urls"].get("regular"),
            })
            
        return images
