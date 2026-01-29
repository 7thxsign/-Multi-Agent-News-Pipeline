from utils.llm_client import call_llm
from config.azure_config import AZURE_OPENAI_DEPLOYMENT

SYSTEM_PROMPT = """
You are Agent 3: The Reporter (Storyteller).

Rules:
- Write a polished article.
- Use ONLY the provided editorial brief.
- Do NOT introduce new facts.
"""

from typing import Callable, Optional

def run_report(summary_output: str, on_token: Optional[Callable[[str], None]] = None) -> str:
    return call_llm(
        system_prompt=SYSTEM_PROMPT,
        user_prompt=f"Editorial Brief:\n{summary_output}",
        deployment=AZURE_OPENAI_DEPLOYMENT,
        on_token=on_token
    )
