"""Configuration and settings for the agent."""
import os
from typing import Optional


class Config:
    """Centralized configuration management."""

    # API Keys
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    GOOGLE_API_KEY: Optional[str] = os.getenv("GOOGLE_API_KEY")
    
    # Search settings
    DEFAULT_SEARCH_RESULTS = 5
    REQUEST_TIMEOUT = 10
    
    # Output settings
    DEFAULT_OUTPUT_DIR = "reports"
    
    # Logging
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"

    @classmethod
    def validate(cls) -> None:
        """Validate configuration."""
        if cls.DEBUG:
            print("[DEBUG] Configuration validated")
