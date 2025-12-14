
from pydantic import BaseModel
from dotenv import load_dotenv
import os

class Settings(BaseModel):
    genai_provider: str = os.getenv('GENAI_PROVIDER', 'stub')
    azure_openai_endpoint: str = os.getenv('AZURE_OPENAI_ENDPOINT', '')
    azure_openai_api_key: str = os.getenv('AZURE_OPENAI_API_KEY', '')
    azure_openai_deployment: str = os.getenv('AZURE_OPENAI_DEPLOYMENT', '')
    azure_openai_api_version: str = os.getenv('AZURE_OPENAI_API_VERSION', '2024-10-01-preview')
    trusted_vendors: list[str] = os.getenv('TRUSTED_VENDORS', 'Microsoft').split(';')

load_dotenv()
settings = Settings()
