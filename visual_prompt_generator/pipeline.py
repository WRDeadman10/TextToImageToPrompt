from typing import Dict, Any
from .services.unsplash_service import UnsplashService
from .services.openai_service import OpenAIService
from .config import Config

class VisualPromptGenerator:
    """
    Orchestrator for the Visual Prompt Generation Pipeline.
    
    Workflow:
    1. Unsplash Search (15 images)
    2. GPT-4o Curation (Pick top 3 via thumbnails)
    3. GPT-4o Prompt Engineering (Analyze top 3 via full-res)
    """

    def __init__(self):
        Config.validate()
        self.unsplash = UnsplashService()
        self.openai = OpenAIService()

    def run(self, description: str) -> Dict[str, Any]:
        """Execute the complete pipeline."""
        print(f"[*] Step 1: Searching Unsplash for '{description}'...")
        candidates = self.unsplash.search_images(description)
        
        print(f"[*] Step 2: Curating best 3 images from {len(candidates)} candidates...")
        top_3_ids = self.openai.curate_best_images(description, candidates)
        
        # Filter candidate objects to get the full metadata for the top 3
        top_images = [img for img in candidates if img['id'] in top_3_ids]
        
        # Ensure we have exactly 3 (if possible)
        if not top_images:
             top_images = candidates[:3]
             print("[!] Curation failed to match IDs, falling back to first 3.")

        print(f"[*] Step 3: Extracting Visual DNA and generating optimized prompt...")
        final_prompt = self.openai.generate_final_prompt(description, top_images)
        
        return {
            "original_description": description,
            "top_images": top_images,
            "final_prompt": final_prompt
        }
