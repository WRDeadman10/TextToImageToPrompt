import json
from openai import OpenAI
from typing import List, Dict, Any
from ..config import Config

class OpenAIService:
    """Service to handle AI Curation and Prompt Engineering."""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or Config.OPENAI_API_KEY
        if not self.api_key:
            raise ValueError("OpenAI API Key is required.")
        self.client = OpenAI(api_key=self.api_key)

    def curate_best_images(self, description: str, images: List[Dict[str, str]]) -> List[str]:
        """
        Step 2: AI Curation (Cost Optimized)
        Uses thumbnail URLs to select the best 3 image IDs.
        """
        thumb_context = "\n".join([f"ID: {img['id']} | URL: {img['thumb_url']}" for img in images])
        
        system_msg = (
            "You are an expert Art Director. Evaluate the provided list of 15 thumbnail images "
            "based on their composition, mood, and style relevance to the user's description. "
            "You must select exactly the top 3 image IDs that would serve as the best visual references."
        )
        
        user_msg = (
            f"User Description: {description}\n\n"
            f"Candidate Thumbnails:\n{thumb_context}\n\n"
            "Return a JSON object with exactly one key: 'top_3_ids'."
        )

        try:
            response = self.client.chat.completions.create(
                model=Config.CURATION_MODEL,
                messages=[
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": user_msg}
                ],
                response_format={"type": "json_object"},
                temperature=0.3
            )
            
            content = response.choices[0].message.content
            result = json.loads(content)
            top_3_ids = result.get("top_3_ids", [])
            
            if len(top_3_ids) != 3:
                # Fallback or simple slice if AI fails to give exactly 3
                return top_3_ids[:3]
                
            return top_3_ids
            
        except Exception as e:
            raise RuntimeError(f"AI Curation failed: {e}")

    def generate_final_prompt(self, description: str, top_images: List[Dict[str, str]]) -> str:
        """
        Step 3: Visual DNA Extraction & Prompt Engineering
        Uses full-res URLs for deep analysis.
        """
        image_content = [{"type": "text", "text": f"Original Description: {description}"}]
        
        for img in top_images:
            image_content.append({
                "type": "image_url",
                "image_url": {"url": img["full_url"]}
            })

        system_msg = (
            "You are a master Prompt Engineer for high-end AI image generators (Midjourney, Stable Diffusion, Flux). "
            "Analyze the 'Visual DNA' of the 3 provided reference images: focus on color palette, lighting style, "
            "camera angle, textures, and artistic style. Blend these elements with the original description "
            "to create a single, powerful, highly detailed prompt.\n\n"
            "OUTPUT REQUIREMENTS:\n"
            "- ONLY the raw prompt text.\n"
            "- NO conversational filler.\n"
            "- NO markdown formatting.\n"
            "- NO explanations."
        )

        try:
            response = self.client.chat.completions.create(
                model=Config.PROMPT_ENGINE_MODEL,
                messages=[
                    {"role": "system", "content": system_msg},
                    {"role": "user", "content": image_content}
                ],
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            raise RuntimeError(f"Prompt generation failed: {e}")
