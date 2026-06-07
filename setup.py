#!/usr/bin/env python3
"""
PodForge-CLI — Lightweight Terminal AI Podcast Intelligent Generation Engine
轻量级终端AI播客智能生成引擎

A zero-dependency Python CLI tool that transforms any text content into
professional podcast-style audio with dual-host dialogue scripts.

Zero core dependencies — only Python 3.8+ required.
Optional: edge-tts (for high-quality TTS), pydub (for audio merging).
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="podforge-cli",
    version="1.0.0",
    description="🎙️ Lightweight Terminal AI Podcast Intelligent Generation Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="gitstq",
    author_email="",
    url="https://github.com/gitstq/PodForge-CLI",
    license="MIT",
    python_requires=">=3.8",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    entry_points={
        "console_scripts": [
            "podforge=podforge.__main__:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "Topic :: Utilities",
    ],
    extras_require={
        "tts": ["edge-tts>=6.1.0"],
        "audio": ["pydub>=0.25.1"],
        "full": ["edge-tts>=6.1.0", "pydub>=0.25.1"],
    },
)
