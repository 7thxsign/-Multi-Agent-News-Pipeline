from openai import AzureOpenAI
from config.azure_config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_API_VERSION,
)

# Only initialize client if keys are available to avoid immediate crash on import if env not set
# But sticking to user code exactness, we will assume user follows setup.
# Actually, to make it robust as per instruction "strict agent isolation" and "industry-ready", 
# I will keep it as user provided but wrap client creation to handle import time errors safely?
# The user provided code instantiates client at module level. I will stick to that to be exact.

client = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=AZURE_OPENAI_API_VERSION,
)

from typing import Callable, Optional

def call_llm(system_prompt: str, user_prompt: str, deployment: str, on_token: Optional[Callable[[str], None]] = None) -> str:
    print(f"\n{'='*40}\n[SYSTEM PROMPT]:\n{system_prompt}")
    print(f"\n[USER PROMPT]:\n{user_prompt}\n{'-'*40}")
    print("\n[AGENT RESPONSE]:")

    stream = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        stream=True,
    )

    collected_content = []
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            print(content, end="", flush=True)
            collected_content.append(content)
            if on_token:
                on_token(content)

    print("\n" + "="*40 + "\n")
    return "".join(collected_content).strip()
