from pydantic_settings import BaseSettings


"""
Loads Auth Key for DeepL from environment variables or .env file
To set the environment variable, use:
export DEEPL_AUTH_KEY="your_deepl_auth_key_here"
Or create a .env file in the project root with the following content:
DEEPL_AUTH_KEY="your_deepl_auth_key_here"

Pydantic BaseSettings will automatically read from the environment or .env file.
"""

class Settings(BaseSettings):
    DEEPL_AUTH_KEY: str

    class Config:
        env_file = ".env"
    
settings = Settings()
DEEPL_AUTH_KEY = settings.DEEPL_AUTH_KEY