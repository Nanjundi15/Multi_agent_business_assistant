"""
Base Agent
──────────
Abstract base class that all specialised agents inherit from.
Provides shared utilities: config access, logging, Groq LLM calls,
and simulation helpers for demo mode (no API key needed).
"""

import time
import random
from abc import ABC, abstractmethod
from utils.llm_client import ask


class BaseAgent(ABC):
    """
    Abstract base class for all agents in the multi-agent system.

    Every agent:
    - Has a unique name, role, goal, and backstory (CrewAI-inspired pattern)
    - Receives shared config and a shared logger
    - Implements a `run()` method that returns a result dict
    - Calls self._llm(prompt) to query Groq (free) or falls back to simulation
    """

    ROLE      = "Base Agent"
    GOAL      = "Serve as foundation for specialised agents"
    BACKSTORY = "I am the base agent."

    def __init__(self, config: dict, logger, agent_name: str):
        self.config     = config
        self.logger     = logger
        self.agent_name = agent_name

    @abstractmethod
    def run(self, *args, **kwargs) -> dict:
        """Execute the agent's primary task and return structured results."""
        ...

    # ── LLM call ───────────────────────────────────────────────────────

    def _llm(self, user_prompt: str, max_tokens: int = 512) -> str:
        """
        Query Groq LLM with this agent's role as system prompt.
        Returns '__SIMULATED__' when no API key is configured —
        agents detect this and fall back to rich simulated data.
        """
        system = (
            f"You are a {self.ROLE}. "
            f"Your goal: {self.GOAL}. "
            f"Background: {self.BACKSTORY} "
            f"Always respond concisely and factually."
        )
        return ask(system, user_prompt, max_tokens=max_tokens)

    def _llm_or_simulate(self, user_prompt: str, fallback, max_tokens: int = 512):
        """
        Try Groq LLM; if no key or error, call fallback() for simulated data.
        fallback must be a zero-argument callable returning the simulated value.
        """
        result = self._llm(user_prompt, max_tokens=max_tokens)
        if result == "__SIMULATED__":
            return fallback()
        return result

    # ── Shared helpers ─────────────────────────────────────────────────

    def _step(self, message: str):
        """Log a progress step within the agent's execution."""
        self.logger.step(self.agent_name, message)

    def _simulate_work(self, seconds: float):
        """Small delay to mimic real async work in demo mode."""
        time.sleep(seconds * 0.3)

    def __repr__(self) -> str:
        return f"<{self.agent_name} | Role: {self.ROLE}>"
