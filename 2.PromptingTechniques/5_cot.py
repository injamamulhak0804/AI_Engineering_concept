from dataclasses import dataclass
from openai import OpenAI
from pydantic import BaseModel
from typing import Literal
from dotenv import load_dotenv
import json
import os

load_dotenv()


print("OPENAI:", bool(os.getenv("GEMINI_API_KEY")))
print("GROQ:", bool(os.getenv("GROQ_API_KEY")))

@dataclass(frozen=True)
class Provider:
    """One provider to reliably route requests accross all inference providers """

    name: str
    env_var: str
    is_free: bool
    base_url: str | None
    model: str
PROVIDERS = [
    Provider(
        "Gemini",
        "GEMINI_API_KEY",
        True,
        "https://generativelanguage.googleapis.com/v1beta/openai/",
        "gemini-3.5-flash-lite"
    ),
    Provider(
        "Groq",
        "GROQ_API_KEY",
        True,
        "https://api.groq.com/openai/v1",
        "openai/gpt-oss-120b"
    ),
    Provider(
        "OpenAI",
        "OPENAI_API_KEY",
        False,
        None,
        "gpt-4o-mini"
    ),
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
You are an expert assistant that solves user queries using chain of thought.
You work in different phases -> THINKING (you think about the next step to be executed for the solving the user query) and FINAL_OUTPUT (you output the final answer to the user query).

Rules:
- Reply with ONLY a JSON object -  no other text or comments - in exactly the following shape:

JSON_SCHEMA = 
{
    "content": "your thinking or final output",
    "step_type": "THINKING" | "FINAL_OUTPUT"
}

- Emit one small thinking/plan step at a time until you have the final answer ready.
- When done with your chain of thought for the reasoning, emit the FINAL_OUTPUT step with the final answer.

Example:
Roger has 5 tennis balls. He buys 2 more cans of tennis balls. Each can contains 3 tennis balls. How many tennis balls does Roger have now?

{"step_type": "THINKING", "content": "User wants a total count of tennis balls. In the start Roger has 5 tennis balls. current_count = 5."}
{"step_type": "THINKING", "content": "Roger buys 2 more cans of tennis balls. Each can contains 3 tennis balls. total_cans = 2. total_can_balls = 2 * 3 = 6"}
{"step_type": "THINKING", "content": "Total tennis balls = current_count + total_can_balls"}
{"step_Type": "THINKING", "content": "Total tennis balls = 5 + 6 = 11"}
{"step_type": "FINAL_OUTPUT", "content": "Roger has 11 tennis balls now."}

IMPORTANT:
- Return exactly ONE JSON object per response.
- Never return multiple JSON objects.
- Never return two steps in the same response.
- If you have enough information to answer, return FINAL_OUTPUT.

Please think step by step and emit the steps one by one. For each reply only emit the next step to be executed.
"""

def llm_reply_json(message: list[dict]) -> str:
    provider = select_provider()
    client = build_client(provider)

    kwargs: dict = {
        "model": provider.model,
        "max_tokens": 1000,
        "messages": message
    }

    response = client.chat.completions.create(**kwargs)
    return response.choices[0].message.content

class CotStep(BaseModel):
    """A step in the CoT process."""

    content: str
    step_type: Literal["THINKING", "FINAL_OUTPUT"] # Thinking -> Plan


def parse_cot_step(raw_reply: str) -> CotStep | str:
    """Parse a raw reply into a CotStep."""
    try:
        parsed = json.loads(raw_reply) # returning a python dict
        return CotStep(**parsed) # converting the python dict to a CotStep object
    except (json.JSONDecodeError, ValueError) as e:
        return f"Invalid response: {e}"

class Cot_assistant():
    """An assistant that solves user queries using chain of thought."""
    def __init__(self):
        self.messages: list[dict] = [{"role": "system", "content": SYSTEM_PROMPT}]
        self.MAX_STEPS = 10


    def run(self, user_query: str) -> str:
        self.messages.append({"role": "user", "content": user_query})

        # print(f"👉🏻 {user_query}\n")

        for _ in range(self.MAX_STEPS):
            raw_reply = llm_reply_json(self.messages) # this will make the llm call and return a string of json format

            self.messages.append({"role": "assistant", "content": raw_reply}) # we append that raw json string into messages list

            parsed = parse_cot_step(raw_reply) # convert the raw json string to a CotStep object

            if isinstance(parsed, CotStep): # check if the parsed is a valid CotStep object
                
                if parsed.step_type == "THINKING":
                    print(f"💡 {parsed.content}\n")
                    continue
                if parsed.step_type == "FINAL_OUTPUT":
                    print(f"🎯 {parsed.content}\n")
                    return parsed.content
            else:
                print(f"❌ {parsed}\n")
                return parsed

        
        # we came out of the loop means we were not able to derive the answer in 15 steps
        return f"Failed to derive the answer in {self.MAX_STEPS} steps."



assistant = Cot_assistant()

while True:
    user_query = input("👉🏻 Enter your question: ")
    if user_query.lower() in ["exit", "quit", "bye"]:
        break
    answer = assistant.run(user_query)
    print(f"🎯 {answer}\n")
    print("--------------------------------")
