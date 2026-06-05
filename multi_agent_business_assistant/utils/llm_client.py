"""
LLM Client — Groq (FREE)
─────────────────────────
Groq offers a completely FREE API with generous limits:
  • Free tier: ~14,400 requests/day
  • Models: llama3-70b-8192, mixtral-8x7b, gemma2-9b
  • Speed: Fastest inference available (~500 tokens/sec)
  • Sign up: https://console.groq.com  (no credit card needed)

This module wraps the Groq API and provides a clean
`ask()` helper used by all four agents.
"""

import os
import json
import time
import urllib.request
import urllib.error
from utils.logger import Colors


GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL   = "llama3-70b-8192"          # Best free model on Groq


def _get_api_key() -> str | None:
    """Read GROQ_API_KEY from environment or .env file."""
    key = os.environ.get("GROQ_API_KEY")
    if key:
        return key
    # Try reading .env manually (no python-dotenv needed)
    env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
    if os.path.exists(env_path):
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line.startswith("GROQ_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None


def ask(system_prompt: str, user_prompt: str, max_tokens: int = 1024) -> str:
    """
    Send a prompt to Groq and return the text response.
    Falls back to simulated data if no API key is set.

    Args:
        system_prompt : The agent's role / persona instructions
        user_prompt   : The actual task / question
        max_tokens    : Max response length (default 1024)

    Returns:
        str — model response text
    """
    api_key = _get_api_key()

    if not api_key:
        # ── Graceful fallback (no key needed for demo) ─────────────────
        return "__SIMULATED__"

    payload = json.dumps({
        "model"      : GROQ_MODEL,
        "messages"   : [
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_prompt},
        ],
        "max_tokens" : max_tokens,
        "temperature": 0.7,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_API_URL,
        data    = payload,
        headers = {
            "Content-Type" : "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method  = "POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="ignore")
        print(f"\n  {Colors.RED}[Groq API Error {e.code}] {body[:200]}{Colors.RESET}\n")
        return "__SIMULATED__"
    except Exception as e:
        print(f"\n  {Colors.RED}[Groq Connection Error] {e}{Colors.RESET}\n")
        return "__SIMULATED__"
