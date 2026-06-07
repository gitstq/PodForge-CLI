#!/usr/bin/env python3
"""
Tests for PodForge-CLI — Core module unit tests.
"""

import os
import sys
import json
import tempfile
import unittest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from podforge.core.input_parser import InputParser
from podforge.core.script_generator import ScriptGenerator
from podforge.core.tts_engine import TTSEngine
from podforge.core.audio_merger import AudioMerger
from podforge.core.metadata_generator import MetadataGenerator


class TestInputParser(unittest.TestCase):
    """Test InputParser functionality."""

    def setUp(self):
        self.parser = InputParser()

    def test_parse_raw_text(self):
        """Test parsing raw text input."""
        text = "This is a test input with enough characters to be valid content."
        result = self.parser.parse(text)
        self.assertEqual(result, text)

    def test_parse_empty_input(self):
        """Test parsing empty input."""
        self.assertEqual(self.parser.parse(""), "")
        self.assertEqual(self.parser.parse(None), "")

    def test_parse_markdown(self):
        """Test parsing markdown content via file."""
        import tempfile
        md = "# Title\n\nThis is **bold** and *italic* text.\n\n## Section 2\nMore content here."
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write(md)
            f.flush()
            result = self.parser.parse(f.name)
            os.unlink(f.name)
        self.assertIn("Title", result)
        self.assertNotIn("**", result)
        self.assertNotIn("##", result)

    def test_parse_html(self):
        """Test parsing HTML content via file."""
        import tempfile
        html = "<html><head><title>Test</title></head><body><h1>Hello</h1><p>World</p></body></html>"
        with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as f:
            f.write(html)
            f.flush()
            result = self.parser.parse(f.name)
            os.unlink(f.name)
        self.assertIn("Hello", result)
        self.assertIn("World", result)
        self.assertNotIn("<html>", result)
        self.assertNotIn("<h1>", result)

    def test_parse_json(self):
        """Test parsing JSON content."""
        json_str = '{"title": "Test", "content": "Hello world", "body": "More text"}'
        result = self.parser.parse(json_str)
        self.assertIn("Hello world", result)

    def test_clean_text(self):
        """Test text cleaning."""
        text = "  Multiple   spaces   and\n\n\nnewlines  "
        result = self.parser._clean_text(text)
        self.assertNotIn("  ", result)
        self.assertNotIn("\n\n\n", result)

    def test_detect_language_chinese(self):
        """Test Chinese language detection."""
        text = "这是一个测试文本，用于检测语言识别功能。"
        self.assertEqual(self.parser.detect_language(text), "zh")

    def test_detect_language_english(self):
        """Test English language detection."""
        text = "This is a test text for English language detection."
        self.assertEqual(self.parser.detect_language(text), "en")

    def test_detect_language_japanese(self):
        """Test Japanese language detection."""
        text = "これはテストテキストです。言語検出をテストしています。"
        self.assertEqual(self.parser.detect_language(text), "ja")

    def test_detect_language_korean(self):
        """Test Korean language detection."""
        text = "이것은 테스트 텍스트입니다. 언어 감지를 테스트하고 있습니다."
        self.assertEqual(self.parser.detect_language(text), "ko")

    def test_get_lang_code(self):
        """Test full language code generation."""
        self.assertEqual(self.parser.get_lang_code("中文测试"), "zh-CN")
        self.assertEqual(self.parser.get_lang_code("English test"), "en-US")


class TestScriptGenerator(unittest.TestCase):
    """Test ScriptGenerator functionality."""

    def setUp(self):
        self.generator = ScriptGenerator(style="conversational")

    def test_generate_basic(self):
        """Test basic script generation."""
        content = "Artificial intelligence has transformed the way we interact with technology. " \
                  "Machine learning algorithms can now process natural language, recognize images, " \
                  "and make decisions with remarkable accuracy. " \
                  "These advances have led to applications in healthcare, finance, and education."
        script = self.generator.generate(content)
        self.assertIsNotNone(script)
        self.assertIn("PODFORGE", script)
        self.assertIn("Alex", script)
        self.assertIn("Sam", script)

    def test_generate_short_content(self):
        """Test with short content."""
        content = "Short text."
        script = self.generator.generate(content)
        self.assertEqual(script, "")

    def test_generate_empty_content(self):
        """Test with empty content."""
        script = self.generator.generate("")
        self.assertEqual(script, "")

    def test_styles(self):
        """Test all script styles."""
        for style in ["conversational", "educational", "storytelling", "technical"]:
            gen = ScriptGenerator(style=style)
            self.assertEqual(gen.style, style)
            self.assertIn("host_a_name", gen.config)

    def test_max_turns(self):
        """Test max turns limitation."""
        gen = ScriptGenerator(max_turns=4)
        content = "A" * 5000
        script = gen.generate(content)
        turns = script.count("[")
        self.assertLessEqual(turns, 6)  # 4 + opening + closing

    def test_chinese_content(self):
        """Test with Chinese content."""
        content = "人工智能正在改变我们的生活方式。机器学习算法可以处理自然语言，" \
                  "识别图像，并以惊人的准确性做出决策。" \
                  "这些进步已经在医疗、金融和教育领域得到了应用。"
        script = self.generator.generate(content)
        self.assertIsNotNone(script)
        self.assertIn("Alex", script)


class TestTTSEngine(unittest.TestCase):
    """Test TTSEngine functionality."""

    def test_init_defaults(self):
        """Test default initialization."""
        engine = TTSEngine()
        self.assertEqual(engine.lang, "zh-CN")
        self.assertEqual(engine.speed, 1.0)
        self.assertIn("Neural", engine.voice1)

    def test_init_custom(self):
        """Test custom initialization."""
        engine = TTSEngine(voice1="custom-voice", lang="en-US", speed=1.5)
        self.assertEqual(engine.voice1, "custom-voice")
        self.assertEqual(engine.lang, "en-US")
        self.assertEqual(engine.speed, 1.5)

    def test_speed_clamping(self):
        """Test speed value clamping."""
        engine = TTSEngine(speed=5.0)
        self.assertEqual(engine.speed, 2.0)
        engine2 = TTSEngine(speed=0.1)
        self.assertEqual(engine2.speed, 0.5)

    def test_parse_script_lines(self):
        """Test script line parsing."""
        engine = TTSEngine()
        script = """[001] Alex (Host A): Hello everyone!
[002] Sam (Host B): Welcome to the show!
[003] Alex (Host A): Today we discuss AI."""
        lines = engine._parse_script_lines(script)
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0][0], "Alex (Host A)")
        self.assertEqual(lines[0][1], "Hello everyone!")

    def test_default_voices(self):
        """Test default voice mappings."""
        self.assertIn("zh-CN", TTSEngine.DEFAULT_VOICES)
        self.assertIn("en-US", TTSEngine.DEFAULT_VOICES)
        self.assertIn("ja-JP", TTSEngine.DEFAULT_VOICES)


class TestAudioMerger(unittest.TestCase):
    """Test AudioMerger functionality."""

    def test_init(self):
        """Test initialization."""
        merger = AudioMerger()
        self.assertIsNotNone(merger)

    def test_merge_empty(self):
        """Test merging empty file list."""
        merger = AudioMerger()
        result = merger.merge([], "output.mp3")
        self.assertFalse(result)

    def test_get_duration_nonexistent(self):
        """Test duration of nonexistent file."""
        merger = AudioMerger()
        self.assertEqual(merger.get_duration("/nonexistent/file.mp3"), 0.0)

    def test_get_info(self):
        """Test audio info retrieval."""
        merger = AudioMerger()
        info = merger.get_info("/nonexistent/file.mp3")
        self.assertFalse(info["exists"])
        self.assertEqual(info["format"], "mp3")


class TestMetadataGenerator(unittest.TestCase):
    """Test MetadataGenerator functionality."""

    def setUp(self):
        self.gen = MetadataGenerator(title="Test Podcast")

    def test_generate(self):
        """Test metadata generation."""
        content = "This is a test article about artificial intelligence and machine learning."
        script = "[001] Alex (Host A): Welcome!\n[002] Sam (Host B): Thanks for having me!"

        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            output_path = f.name

        try:
            metadata = self.gen.generate(content, script, output_path)
            self.assertEqual(metadata["episode"]["title"], "Test Podcast")
            self.assertEqual(metadata["episode"]["author"], "PodForge")
            self.assertTrue(os.path.exists(output_path))

            # Verify JSON is valid
            with open(output_path, 'r') as f:
                loaded = json.load(f)
                self.assertEqual(loaded["episode"]["title"], "Test Podcast")
        finally:
            os.unlink(output_path)

    def test_auto_title(self):
        """Test auto title generation."""
        gen = MetadataGenerator()  # No title
        content = "The Future of Quantum Computing\n\nQuantum computing is an emerging technology."
        metadata = gen.generate(content, "", "/tmp/test_meta.json")
        self.assertIn("Quantum", metadata["episode"]["title"])

    def test_chapters(self):
        """Test chapter generation."""
        script = "[001] Alex (Host A): Welcome to the show about AI!\n[002] Sam (Host B): Great to be here!"
        chapters = self.gen._generate_chapters(script)
        self.assertEqual(len(chapters), 2)
        self.assertEqual(chapters[0]["start_time"], 0)

    def test_estimate_duration(self):
        """Test duration estimation."""
        script = "[001] Alex (Host A): " + "Hello world. " * 50
        duration = self.gen._estimate_duration(script)
        self.assertGreater(duration, 0)

    def test_keywords(self):
        """Test keyword extraction."""
        content = "Python is a great programming language. Python has many libraries. Machine learning with Python is popular."
        keywords = self.gen._extract_keywords(content)
        self.assertIsInstance(keywords, list)
        self.assertIn("python", keywords)


if __name__ == "__main__":
    unittest.main()
