#!/usr/bin/env python3
"""
Input Parser Module — Parse content from multiple input sources.
Supports: local files (Markdown, TXT, HTML, JSON), URLs, and raw text.
"""

import os
import re
import json
import urllib.request
import urllib.error
from pathlib import Path
from typing import Optional


class InputParser:
    """Parse content from files, URLs, or raw text input."""

    # Supported file extensions
    SUPPORTED_EXTENSIONS = {".md", ".txt", ".markdown", ".html", ".htm", ".json", ".csv", ".rst"}

    def __init__(self, timeout: int = 30):
        self.timeout = timeout

    def parse(self, source: str) -> str:
        """
        Parse content from the given source.

        Args:
            source: File path, URL, or raw text content.

        Returns:
            Parsed and cleaned text content.
        """
        if not source or not source.strip():
            return ""

        source = source.strip()

        # Check if it's a URL
        if self._is_url(source):
            return self._parse_url(source)

        # Check if it's a file path
        if self._is_file(source):
            return self._parse_file(source)

        # Treat as raw text
        return self._clean_text(source)

    def _is_url(self, source: str) -> bool:
        """Check if the source string looks like a URL."""
        url_pattern = re.compile(r'^https?://[^\s]+', re.IGNORECASE)
        return bool(url_pattern.match(source))

    def _is_file(self, source: str) -> bool:
        """Check if the source string is a valid file path."""
        path = Path(source)
        return path.exists() and path.is_file()

    def _parse_url(self, url: str) -> str:
        """Fetch and parse content from a URL."""
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "PodForge-CLI/1.0 (Podcast Generator)"},
            )
            with urllib.request.urlopen(req, timeout=self.timeout) as response:
                content_type = response.headers.get("Content-Type", "")
                raw = response.read().decode("utf-8", errors="replace")

                # If HTML, strip tags
                if "text/html" in content_type:
                    return self._strip_html(raw)

                return self._clean_text(raw)
        except urllib.error.URLError as e:
            raise ValueError(f"Failed to fetch URL: {e.reason}")
        except Exception as e:
            raise ValueError(f"Error fetching URL: {e}")

    def _parse_file(self, filepath: str) -> str:
        """Parse content from a local file."""
        path = Path(filepath)
        ext = path.suffix.lower()

        if ext not in self.SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file format: {ext}. Supported: {', '.join(sorted(self.SUPPORTED_EXTENSIONS))}"
            )

        try:
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                raw = f.read()
        except Exception as e:
            raise ValueError(f"Failed to read file: {e}")

        # Format-specific processing
        if ext in (".html", ".htm"):
            return self._strip_html(raw)
        elif ext == ".json":
            return self._parse_json(raw)
        elif ext == ".csv":
            return self._parse_csv(raw)
        elif ext == ".md":
            return self._parse_markdown(raw)
        else:
            return self._clean_text(raw)

    def _strip_html(self, html: str) -> str:
        """Remove HTML tags and extract text content."""
        # Remove script and style blocks
        text = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.DOTALL | re.IGNORECASE)
        text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL | re.IGNORECASE)
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', ' ', text)
        # Decode common HTML entities
        text = text.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
        text = text.replace('&quot;', '"').replace('&#39;', "'").replace('&nbsp;', ' ')
        return self._clean_text(text)

    def _parse_markdown(self, md: str) -> str:
        """Convert Markdown to clean text."""
        # Remove front matter
        text = re.sub(r'^---\n.*?\n---\n', '', md, flags=re.DOTALL)
        # Remove headings markers but keep text
        text = re.sub(r'^#{1,6}\s+', '', text, flags=re.MULTILINE)
        # Remove bold/italic markers
        text = re.sub(r'\*{1,3}([^*]+)\*{1,3}', r'\1', text)
        text = re.sub(r'_{1,3}([^_]+)_{1,3}', r'\1', text)
        # Remove links, keep text
        text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
        # Remove images
        text = re.sub(r'!\[([^\]]*)\]\([^)]+\)', r'\1', text)
        # Remove code blocks
        text = re.sub(r'```[\s\S]*?```', '', text)
        text = re.sub(r'`([^`]+)`', r'\1', text)
        # Remove horizontal rules
        text = re.sub(r'^[-*_]{3,}\s*$', '', text, flags=re.MULTILINE)
        # Remove blockquotes markers
        text = re.sub(r'^>\s?', '', text, flags=re.MULTILINE)
        # Remove table formatting
        text = re.sub(r'\|', ' ', text)
        text = re.sub(r'^[-:]+$', '', text, flags=re.MULTILINE)
        return self._clean_text(text)

    def _parse_json(self, raw: str) -> str:
        """Extract text content from JSON."""
        try:
            data = json.loads(raw)
            return self._extract_text_from_json(data)
        except json.JSONDecodeError:
            return self._clean_text(raw)

    def _extract_text_from_json(self, data, depth: int = 0) -> str:
        """Recursively extract text from JSON structure."""
        if depth > 10:
            return ""
        texts = []
        if isinstance(data, str):
            texts.append(data)
        elif isinstance(data, list):
            for item in data:
                texts.append(self._extract_text_from_json(item, depth + 1))
        elif isinstance(data, dict):
            # Prioritize common text fields
            priority_keys = ["content", "text", "title", "description", "body", "summary", "article"]
            for key in priority_keys:
                if key in data:
                    texts.append(self._extract_text_from_json(data[key], depth + 1))
            for key, value in data.items():
                if key not in priority_keys:
                    texts.append(self._extract_text_from_json(value, depth + 1))
        return " ".join(t for t in texts if t.strip())

    def _parse_csv(self, raw: str) -> str:
        """Extract text content from CSV."""
        lines = raw.strip().split("\n")
        texts = []
        for line in lines:
            # Simple CSV field extraction
            fields = line.split(",")
            texts.extend(f.strip() for f in fields if f.strip())
        return " ".join(texts)

    def _clean_text(self, text: str) -> str:
        """Clean and normalize text content."""
        # Normalize whitespace
        text = re.sub(r'[ \t]+', ' ', text)
        text = re.sub(r'\n{3,}', '\n\n', text)
        # Remove non-printable characters (keep CJK and common punctuation)
        text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
        # Strip leading/trailing whitespace per line
        lines = [line.strip() for line in text.split("\n")]
        text = "\n".join(lines)
        return text.strip()

    def detect_language(self, text: str) -> str:
        """
        Simple language detection based on character analysis.

        Returns:
            Language code: 'zh', 'en', 'ja', 'ko', or 'other'
        """
        if not text:
            return "en"

        total = len(text)
        cjk = len(re.findall(r'[\u4e00-\u9fff]', text))
        ja_hiragana = len(re.findall(r'[\u3040-\u309f]', text))
        ja_katakana = len(re.findall(r'[\u30a0-\u30ff]', text))
        ko = len(re.findall(r'[\uac00-\ud7af]', text))
        latin = len(re.findall(r'[a-zA-Z]', text))

        if cjk / max(total, 1) > 0.15:
            return "zh"
        elif (ja_hiragana + ja_katakana) / max(total, 1) > 0.1:
            return "ja"
        elif ko / max(total, 1) > 0.1:
            return "ko"
        elif latin / max(total, 1) > 0.3:
            return "en"
        else:
            return "en"

    def get_lang_code(self, text: str) -> str:
        """Get full language code for TTS."""
        lang = self.detect_language(text)
        lang_map = {
            "zh": "zh-CN",
            "en": "en-US",
            "ja": "ja-JP",
            "ko": "ko-KR",
            "other": "en-US",
        }
        return lang_map.get(lang, "en-US")
