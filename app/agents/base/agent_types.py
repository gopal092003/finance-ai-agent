# app/agents/base/agent_types.py

from enum import Enum


class AgentType(str, Enum):
    RESEARCH = "research"
    FINANCE = "finance"
    EDITOR = "editor"
    ORCHESTRATOR = "orchestrator"