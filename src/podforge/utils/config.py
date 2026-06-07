#!/usr/bin/env python3
"""
Configuration module — Default settings and configuration management.
"""

import os
import json
from pathlib import Path
from typing import Dict, Any, Optional


# Default configuration
DEFAULT_CONFIG: Dict[str, Any] = {
    "version": "1.0.0",
    "tts": {
        "engine": "edge-tts",
        "default_lang": "zh-CN",
        "default_speed": 1.0,
        "voices": {
            "zh-CN": {"host_a": "zh-CN-XiaoxiaoNeural", "host_b": "zh-CN-YunxiNeural"},
            "en-US": {"host_a": "en-US-JennyNeural", "host_b": "en-US-GuyNeural"},
            "ja-JP": {"host_a": "ja-JP-NanamiNeural", "host_b": "ja-JP-KeitaNeural"},
            "ko-KR": {"host_a": "ko-KR-SunHiNeural", "host_b": "ko-KR-InJoonNeural"},
        },
    },
    "script": {
        "default_style": "conversational",
        "styles": ["conversational", "educational", "storytelling", "technical"],
    },
    "audio": {
        "format": "mp3",
        "bitrate": "192k",
        "sample_rate": 44100,
        "gap_seconds": 0.8,
    },
    "output": {
        "default_dir": "./podcast_output",
        "script_filename": "podcast_script.txt",
        "metadata_filename": "metadata.json",
    },
}

# Config file paths
CONFIG_DIR = Path.home() / ".podforge"
CONFIG_FILE = CONFIG_DIR / "config.json"


def load_config() -> Dict[str, Any]:
    """
    Load configuration from file, falling back to defaults.

    Returns:
        Configuration dictionary.
    """
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                user_config = json.load(f)
            # Merge with defaults (user config takes precedence)
            return _deep_merge(DEFAULT_CONFIG, user_config)
        except Exception:
            pass
    return DEFAULT_CONFIG.copy()


def save_config(config: Dict[str, Any]) -> bool:
    """
    Save configuration to file.

    Args:
        config: Configuration dictionary.

    Returns:
        True if successful.
    """
    try:
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def _deep_merge(base: Dict, override: Dict) -> Dict:
    """Deep merge two dictionaries."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result
