from dataclasses import dataclass
from openai import OpenAI
import os

from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Provider:
    name = str
    isFree = bool
    base_url = str | None
    env_var = str 
    model: str


PROVIDERS = [
    Provider("Groq", "GROQ_API_KEY", True, "https://api.groq.com/openai/v1", "openai/gpt-oss-120b"),
    Provider("Gemini", "GEMINI_API_KEY", True,"https://generativelanguage.googleapis.com/v1beta/openai/", "gemini-3.8-flash"),
]


def select_provider(provider: Provider):
    for provider in PROVIDERS:
       if os.getenv(provider.env_var):
            return provider

def get_client_and_model() -> tuple[OpenAI, str, Provider]:
    provider = select_provider()
    api_key = os.getenv(provider.env_var)
    if provider.base_url is None:
         client = OpenAI(api_key = api_key)
    else:
        client = OpenAI(api_key = api_key, base_url=provider.base_url)

    return client, provider.model, provider
