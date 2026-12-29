from jinja2 import Environment, FileSystemLoader, select_autoescape

from weather_agent.config import PROMPTS_DIR
from weather_agent.schemas import tools_catlogs


_env = Environment(
    loader = FileSystemLoader(PROMPTS_DIR),
    trim_blocks=True,
    lstrip_blocks=True,
    autoescape=select_autoescape()
)

def render_template(name: str, **context) -> str:
    return _env.get_template(name).render(**context)

def build_system_prompt(*, extra_guidance: str = "")-> str:
    return render_template("system.jinja",
                           tools = tools_catlogs(), 
                           extra_guidance=extra_guidance)

def build_greet_prompt() -> str:
    return render_template("greeting.jinja")