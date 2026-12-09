import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

try:
    # Get configuration settings 
    load_dotenv(ROOT / ".env")
    azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    model_deployment = os.getenv("MODEL_DEPLOYMENT")


    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), "https://ai.azure.com/.default"
    )
        
    openai_client = OpenAI(
        base_url=azure_openai_endpoint,
        api_key=token_provider
    )
except Exception as ex:
    print(ex)
          