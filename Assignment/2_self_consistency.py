from dataclasses import dataclass
from openai import OpenAI
from pydantic import BaseModel
from typing import Literal
from dotenv import load_dotenv
import json
import os

load_dotenv()

@dataclass(frozen=True)
class Provider:
    """One provider to reliably route requests accross all inference providers """

    name: str
    env_var: str
    is_free: bool
    base_url: str | None
    model: str

PROVIDERS = [
    Provider("Groq", "GROQ_API_KEY", True, "https://api.groq.com/openai/v1", "openai/gpt-oss-120b"),
    Provider("OpenAI", "OPENAI_API_KEY", True, None, "gpt-4o-mini"),
]


def select_provider() -> Provider:
    for provider in PROVIDERS:
        if os.getenv(provider.env_var):
            return provider
    
    expected = ", ".join(p.env_var for p in PROVIDERS)
    raise RuntimeError(f"No provider key set, add one of {expected} to your environment variables")

def build_client(provider: Provider) -> OpenAI:

    api_key = os.getenv(provider.env_var)
    if provider.base_url is None:
        return OpenAI(api_key=api_key)
    
    return OpenAI(
        api_key=api_key,
        base_url=provider.base_url,
    )


def have_any_key() -> bool:
    return any(os.getenv(p.env_var) for p in PROVIDERS)

SYSTEM_PROMPT = """
You are a helpful mathematical problem-solving assistant.

Your task is to solve the user's question and return a concise solution with a clear final numerical answer.

Rules:
1. Solve the question independently each time you receive it.
2. Provide a short explanation of the calculation. Do not reveal private internal chain-of-thought.
3. Always return exactly one valid JSON object.
4. Do not include Markdown, code fences, or extra text outside the JSON.
5. The JSON must follow this exact structure:

{
    "content": "Short explanation of the solution",
    "step_type": "FINAL_OUTPUT",
    "final_answer": 20
}

6. `final_answer` must be a number, not a string.
7. If the question cannot be answered with a number, explain the issue in the content field and set final_answer to null.
8. Never return multiple JSON objects.
"""

def llm_reply_json(message: list[dict]) -> str:
    provider = select_provider()
    client = build_client(provider)

    kwargs: dict = {
        "model": provider.model,
        "max_tokens": 1000,
        "messages": message,
    }

    response = client.chat.completions.create(**kwargs)
    return response.choices[0].message.content

class CotStep(BaseModel):
    """A step in the CoT process."""

    content: str
    step_type: str
    final_answer: int | None


def parse_cot_step(raw_reply: str) -> CotStep | str:
    """Parse a raw reply into a CotStep."""
    try:
        parsed = json.loads(raw_reply) # returning a python dict
        return CotStep(**parsed) # converting the python dict to a CotStep object
    except (json.JSONDecodeError, ValueError) as e:
        return f"Invalid response: {e}"

def cot_prompt(question: str)-> str:
    return f"""
    {question}

    Let's think step by step.
    """

def majority_vote(vote: list)-> int:
    if(len(vote) == 0): return 0
    freq_map = {}
    for num in vote:
        freq_map[num] = freq_map.get(num, 0) + 1
    return max(freq_map, key=freq_map.get)


def extract_final_number(text: str) -> int:
    ans = text.split(":")
    return int(ans[1].strip())

def sample_cot_paths(question: list[dict])-> list[int]:
    CALLING_LLMS = 5
    list_of_num = []
    for _ in range(CALLING_LLMS):
        answer = llm_reply_json(question)
        parsed = parse_cot_step(answer)
        finalNumber = parsed.final_answer
        list_of_num.append(finalNumber)
    return list_of_num
    

def self_consistent_answer(query):
    message = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": cot_prompt(query)}
    ]
    answers = sample_cot_paths(message)
    result = majority_vote(answers)
    return result


def run_self_consistency(query):
    return self_consistent_answer(query)

query = "What is the output for 10 + 10 ?"

answer = run_self_consistency(query)
