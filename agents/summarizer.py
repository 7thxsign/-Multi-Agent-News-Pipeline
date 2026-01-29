from utils.llm_client import call_llm
from config.azure_config import AZURE_OPENAI_DEPLOYMENT

SYSTEM_PROMPT = """
You are Agent 2: The Summarizer (Editor).

Rules:
- Use ONLY the provided facts.
- Produce an executive summary and key themes.
- Do NOT add new information.
"""

from typing import Callable, Optional

def run_summary(research_output: str, on_token: Optional[Callable[[str], None]] = None) -> str:
    return call_llm(
        system_prompt=SYSTEM_PROMPT,
        user_prompt=f"Raw Facts:\n{research_output}",
        deployment=AZURE_OPENAI_DEPLOYMENT,
        on_token=on_token
    )
