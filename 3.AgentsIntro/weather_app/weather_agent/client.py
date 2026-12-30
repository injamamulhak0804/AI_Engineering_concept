from dataclasses import dataclass

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

@dataclass()
class Provider:
    name: str
    env_var: str 
    is_free: bool 
    base_url: str | None 
    model: str

PROVIDERS = [
    Provider("Groq", "GROQ_API_KEY", True, "https://api.groq.com/openai/v1", "openai/gpt-oss-120b"),
    Provider("Gemini", "GEMINI_API_KEY", True,"https://generativelanguage.googleapis.com/v1beta/openai/", "gemini-3.8-flash"),
]

def select_provider():
    for provider in PROVIDERS:
        if os.getenv(provider.env_var): 
            return provider

    raise RuntimeError(f"No provider found")

def get_client_and_model() -> tuple[OpenAI, str, Provider]:
    provider = select_provider()
    api_key = os.getenv(provider.env_var)
    if provider.base_url is None:
        client = OpenAI(api_key=api_key)
    else:
        client = OpenAI(api_key=api_key, base_url=provider.base_url)

    return client, provider.model, provider


