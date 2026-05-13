import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

class Config:
    """Configuration settings for the Visual Prompt Generator."""
    
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
    UNSPLASH_ACCESS_KEY = os.environ.get("UNSPLASH_ACCESS_KEY")
    
    # Unsplash settings
    UNSPLASH_SEARCH_ENDPOINT = "https://api.unsplash.com/search/photos"
    DEFAULT_CANDIDATE_COUNT = 15
    
    # OpenAI settings
    CURATION_MODEL = "gpt-4o"
    PROMPT_ENGINE_MODEL = "gpt-4o"
    
    @classmethod
    def validate(cls):
        """Validate that essential keys are present."""
        missing = []
        if not cls.OPENAI_API_KEY:
            missing.append("OPENAI_API_KEY")
        if not cls.UNSPLASH_ACCESS_KEY:
            missing.append("UNSPLASH_ACCESS_KEY")
        
        if missing:
            raise ValueError(f"Missing required environment variables: {', '.join(missing)}")
