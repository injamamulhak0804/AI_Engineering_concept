import json 


from weather_agent.client import get_client_and_model
from weather_agent.prompt import build_system_prompt
from weather_agent.tools import TOOL_FUNCTIONS
from weather_agent.schemas import TOLL_MENU
from weather_agent.config import MAX_TURNS

def run_agent_loop(messages: list, max_turns: int = MAX_TURNS) -> str:
    client, model, provider = get_client_and_model()

    working = [
        {
            "role": "system",
            "content": build_system_prompt(),
        },
        *messages
    ]

    for _ in (MAX_TURNS):

        reponse = client.chat.completions.create(
            model = model,
            messages=working,
            tools=TOLL_MENU,
        )

        message = reponse.choices[0].message

        if not message.tool_calls:
            answer = message.content or ""
            messages.append({"role": "assistant", "content": answer})
            return answer

        working.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls":  [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {
                        "name": call.function.name,
                        "arguments": json.dumps(call.function.arguments),
                    }
                } for call in message.tool_calls
            ] 
        })


        # make a actual tool call
        for call in message.tool_calls:
            name = call.function.name

            if name not in TOOL_FUNCTIONS:
                return "No such tool is avilable"

            else:
                arguments = json.loads(call.function.arguments)
                tool_result = TOOL_FUNCTIONS[name](**arguments)

                working.append({
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": str(tool_result),
                })

    # this will be triggered if agent loop doesnt end in max_turns
    fallback = "Stopped after hitting max_turns without a final answer"
    messages.append({"role": "assistant", "content": fallback})
    return fallback



        

