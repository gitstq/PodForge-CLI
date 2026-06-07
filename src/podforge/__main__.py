#!/usr/bin/env python3
"""
PodForge-CLI — Lightweight Terminal AI Podcast Intelligent Generation Engine
轻量级终端AI播客智能生成引擎

Usage:
    podforge generate --input <source> [--output <dir>] [--voice1 <voice>] [--voice2 <voice>] [--lang <lang>]
    podforge script  --input <source> [--output <file>] [--style <style>] [--lang <lang>]
    podforge tts      --script <file>  [--output <dir>] [--voice1 <voice>] [--voice2 <voice>]
    podforge merge    --audio-dir <dir> [--output <file>] [--format <fmt>]
    podforge meta     --input <source> [--output <file>] [--title <title>] [--author <author>]
    podforge list-voices [--lang <lang>]
    podforge version
"""

import sys
import os

# Add src to path for development
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))


def main():
    """Main entry point for PodForge CLI."""
    try:
        from podforge.cli import cli
        cli()
    except KeyboardInterrupt:
        print("\n👋 Operation cancelled by user.")
        sys.exit(130)
    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
