#!/usr/bin/env python3
"""
Console utilities — Rich terminal output formatting.
Provides colorful, emoji-enhanced terminal output without external dependencies.
"""

import sys
import os


class ConsoleColors:
    """ANSI color codes for terminal output."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


def _supports_color() -> bool:
    """Check if terminal supports color output."""
    if os.environ.get("NO_COLOR"):
        return False
    if not sys.stdout.isatty():
        return False
    if sys.platform == "win32":
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            return kernel32.GetConsoleMode(kernel32.GetStdHandle(-11)) & 0x0004
        except Exception:
            return True
    return True


USE_COLOR = _supports_color()


def colorize(text: str, color: str) -> str:
    """Apply color to text if terminal supports it."""
    if not USE_COLOR:
        return text
    return f"{color}{text}{ConsoleColors.RESET}"


def bold(text: str) -> str:
    """Make text bold."""
    return colorize(text, ConsoleColors.BOLD)


class Console:
    """Simple console output helper with color support."""

    def info(self, msg: str):
        """Print info message (cyan)."""
        print(colorize(msg, ConsoleColors.CYAN))

    def success(self, msg: str):
        """Print success message (green)."""
        print(colorize(msg, ConsoleColors.GREEN))

    def warning(self, msg: str):
        """Print warning message (yellow)."""
        print(colorize(msg, ConsoleColors.YELLOW))

    def error(self, msg: str):
        """Print error message (red)."""
        print(colorize(msg, ConsoleColors.RED), file=sys.stderr)

    def dim(self, msg: str):
        """Print dimmed message."""
        print(colorize(msg, ConsoleColors.DIM))

    def banner(self, msg: str = None):
        """Print a styled banner."""
        if msg:
            print()
            print(colorize(f"  {msg}", ConsoleColors.BOLD + ConsoleColors.CYAN))
        else:
            print()
            print(colorize("  🎙️  PodForge-CLI — AI Podcast Generation Engine", ConsoleColors.BOLD + ConsoleColors.CYAN))
            print(colorize("  ═══════════════════════════════════════════════", ConsoleColors.CYAN))
            print()


# Global console instance
console = Console()


def print_banner(msg: str = None):
    """Print banner (convenience function)."""
    console.banner(msg)


def print_success(msg: str):
    """Print success message (convenience function)."""
    console.success(msg)


def print_error(msg: str):
    """Print error message (convenience function)."""
    console.error(msg)


def print_info(msg: str):
    """Print info message (convenience function)."""
    console.info(msg)


def print_warning(msg: str):
    """Print warning message (convenience function)."""
    console.warning(msg)
