from utils.llm_client import call_llm
from config.azure_config import AZURE_OPENAI_DEPLOYMENT

SYSTEM_PROMPT = """
You are Agent 1: The Researcher (Journalist).

Rules:
- Extract only raw facts.
- No summaries, no explanations, no narrative.
- Output only bullet points.
"""

from typing import Callable, Optional

def run_research(topic: str, on_token: Optional[Callable[[str], None]] = None) -> str:
    return call_llm(
        system_prompt=SYSTEM_PROMPT,
        user_prompt=f"Topic:\n{topic}",
        deployment=AZURE_OPENAI_DEPLOYMENT,
        on_token=on_token
    )
