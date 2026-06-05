"""
Agent Logger
────────────
Rich, colour-coded terminal logger for the multi-agent pipeline.
Uses ANSI escape codes — works in PyCharm terminal and standard terminals.
"""

import sys
from datetime import datetime


class Colors:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    # Agent colours
    CYAN    = "\033[96m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    RED     = "\033[91m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    WHITE   = "\033[97m"
    GREY    = "\033[90m"

    AGENT_COLORS = {
        "ResearchAgent"  : "\033[94m",   # Blue
        "MarketingAgent" : "\033[95m",   # Magenta
        "FinanceAgent"   : "\033[92m",   # Green
        "ReportAgent"    : "\033[93m",   # Yellow
    }


class AgentLogger:
    """
    Structured logger with:
    - Timestamped entries
    - Colour-coded agent identification
    - Pipeline stage banners
    - Step-level progress tracking
    """

    def __init__(self, log_to_file: bool = True):
        self.log_to_file = log_to_file
        self._file = None
        if log_to_file:
            import os
            os.makedirs("reports", exist_ok=True)
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            self._file = open(f"reports/pipeline_{ts}.log", "w", encoding="utf-8")

    def _ts(self) -> str:
        return datetime.now().strftime("%H:%M:%S")

    def _write(self, line: str):
        if self._file:
            # Strip ANSI codes for log file
            import re
            clean = re.sub(r"\033\[[0-9;]*m", "", line)
            self._file.write(clean + "\n")
            self._file.flush()

    def info(self, msg: str):
        line = f"  {Colors.GREY}[{self._ts()}]{Colors.RESET}  {msg}"
        print(line)
        self._write(line)

    def success(self, msg: str):
        line = f"  {Colors.GREEN}[{self._ts()}] ✓  {msg}{Colors.RESET}"
        print(line)
        self._write(line)

    def error(self, msg: str):
        line = f"  {Colors.RED}[{self._ts()}] ✗  {msg}{Colors.RESET}"
        print(line)
        self._write(line)

    def agent_start(self, agent_name: str, role: str):
        color = Colors.AGENT_COLORS.get(agent_name, Colors.WHITE)
        print()
        print(f"  {color}{Colors.BOLD}┌─ {agent_name} ──────────────────────────────{Colors.RESET}")
        print(f"  {color}│  Role: {role}{Colors.RESET}")
        print(f"  {color}│  Started: {self._ts()}{Colors.RESET}")
        self._write(f"[{self._ts()}] AGENT START: {agent_name} | {role}")

    def agent_done(self, agent_name: str, elapsed: float):
        color = Colors.AGENT_COLORS.get(agent_name, Colors.WHITE)
        print(f"  {color}└─ ✓ {agent_name} completed in {elapsed}s{Colors.RESET}")
        print()
        self._write(f"[{self._ts()}] AGENT DONE: {agent_name} | {elapsed}s")

    def step(self, agent_name: str, message: str):
        color = Colors.AGENT_COLORS.get(agent_name, Colors.WHITE)
        line  = f"  {color}│{Colors.RESET}  {Colors.GREY}→{Colors.RESET} {message}"
        print(line)
        self._write(f"[{self._ts()}] [{agent_name}] {message}")

    def pipeline_stage(self, stage_num: int, label: str):
        print()
        print(f"  {Colors.CYAN}{Colors.BOLD}{'─'*55}{Colors.RESET}")
        print(f"  {Colors.CYAN}{Colors.BOLD}  STAGE {stage_num}: {label.upper()}{Colors.RESET}")
        print(f"  {Colors.CYAN}{'─'*55}{Colors.RESET}")
        self._write(f"\n[{self._ts()}] === STAGE {stage_num}: {label} ===")

    def __del__(self):
        if self._file:
            try:
                self._file.close()
            except Exception:
                pass
