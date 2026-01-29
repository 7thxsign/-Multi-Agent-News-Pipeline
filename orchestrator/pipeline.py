from agents.researcher import run_research
from agents.summarizer import run_summary
from agents.reporter import run_report

from validators.researcher_validator import validate as validate_research
from validators.summarizer_validator import validate as validate_summary
from validators.reporter_validator import validate as validate_report

from typing import Callable, Optional, Any

# Event Types
EVENT_START = "agent_start"
EVENT_TOKEN = "agent_token"
EVENT_COMPLETE = "agent_complete"
EVENT_ERROR = "validation_error"

def run_pipeline(topic: str, on_event: Optional[Callable[[str, Any], None]] = None) -> str:
    def _emit(event_type: str, data: Any):
        if on_event:
            on_event(event_type, data)

    def _make_token_callback(agent_name: str):
        return lambda token: _emit(EVENT_TOKEN, {"agent": agent_name, "token": token})

    # 1. Researcher
    print("▶ Researcher executing...")
    _emit(EVENT_START, {"agent": "Researcher", "status": "executing"})
    
    research = run_research(topic, on_token=_make_token_callback("Researcher"))
    
    if not validate_research(research):
        _emit(EVENT_ERROR, {"agent": "Researcher", "message": "Validation failed"})
        raise RuntimeError("Researcher output validation failed")
    
    _emit(EVENT_COMPLETE, {"agent": "Researcher", "output": research})

    # 2. Summarizer
    print("▶ Summarizer executing...")
    _emit(EVENT_START, {"agent": "Summarizer", "status": "executing"})
    
    summary = run_summary(research, on_token=_make_token_callback("Summarizer"))
    
    if not validate_summary(summary, research):
        _emit(EVENT_ERROR, {"agent": "Summarizer", "message": "Validation failed"})
        raise RuntimeError("Summarizer output validation failed")
    
    _emit(EVENT_COMPLETE, {"agent": "Summarizer", "output": summary})

    # 3. Reporter
    print("▶ Reporter executing...")
    _emit(EVENT_START, {"agent": "Reporter", "status": "executing"})
    
    article = run_report(summary, on_token=_make_token_callback("Reporter"))
    
    if not validate_report(article):
        _emit(EVENT_ERROR, {"agent": "Reporter", "message": "Validation failed"})
        raise RuntimeError("Reporter output validation failed")
    
    _emit(EVENT_COMPLETE, {"agent": "Reporter", "output": article})

    return article
