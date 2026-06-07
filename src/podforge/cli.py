#!/usr/bin/env python3
"""
CLI module — Command-line interface for PodForge-CLI.
Provides all subcommands: generate, script, tts, merge, meta, list-voices, version.
"""

import argparse
import os
import sys
from pathlib import Path

from . import __version__
from .core.input_parser import InputParser
from .core.script_generator import ScriptGenerator
from .core.tts_engine import TTSEngine
from .core.audio_merger import AudioMerger
from .core.metadata_generator import MetadataGenerator
from .utils.console import console, print_banner, print_success, print_error, print_info, print_warning
from .utils.config import DEFAULT_CONFIG


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog="podforge",
        description="🎙️ PodForge-CLI — Lightweight Terminal AI Podcast Intelligent Generation Engine",
        epilog="Examples:\n"
               "  podforge generate --input article.md\n"
               "  podforge script --input notes.txt --style conversational\n"
               "  podforge tts --script podcast_script.txt\n"
               "  podforge list-voices --lang zh-CN\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("-v", "--version", action="version", version=f"PodForge-CLI v{__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # ── generate ──────────────────────────────────────────
    gen = subparsers.add_parser(
        "generate",
        help="Generate a complete podcast from source content",
        description="Full pipeline: parse input → generate script → TTS → merge audio",
    )
    gen.add_argument("-i", "--input", required=True, help="Input source: file path, URL, or text")
    gen.add_argument("-o", "--output", default="./podcast_output", help="Output directory (default: ./podcast_output)")
    gen.add_argument("--voice1", default=None, help="Host A voice name (default: auto)")
    gen.add_argument("--voice2", default=None, help="Host B voice name (default: auto)")
    gen.add_argument("--lang", default=None, help="Language code (default: auto-detect)")
    gen.add_argument("--style", default="conversational", choices=["conversational", "educational", "storytelling", "technical"],
                      help="Podcast script style (default: conversational)")
    gen.add_argument("--speed", type=float, default=1.0, help="Speech speed rate 0.5-2.0 (default: 1.0)")
    gen.add_argument("--no-merge", action="store_true", help="Skip audio merging step")
    gen.add_argument("--format", default="mp3", choices=["mp3", "wav", "ogg"], help="Output audio format (default: mp3)")

    # ── script ─────────────────────────────────────────────
    scr = subparsers.add_parser(
        "script",
        help="Generate podcast script from source content",
        description="Parse input content and generate a two-host dialogue script.",
    )
    scr.add_argument("-i", "--input", required=True, help="Input source: file path, URL, or text")
    scr.add_argument("-o", "--output", default=None, help="Output script file (default: stdout)")
    scr.add_argument("--style", default="conversational", choices=["conversational", "educational", "storytelling", "technical"],
                     help="Script style (default: conversational)")
    scr.add_argument("--lang", default=None, help="Language code (default: auto-detect)")
    scr.add_argument("--max-turns", type=int, default=0, help="Max dialogue turns (0=auto)")

    # ── tts ────────────────────────────────────────────────
    tts = subparsers.add_parser(
        "tts",
        help="Convert podcast script to audio using TTS engine",
        description="Read a podcast script file and generate audio for each dialogue line.",
    )
    tts.add_argument("--script", required=True, help="Path to podcast script file")
    tts.add_argument("-o", "--output", default="./podcast_audio", help="Output directory for audio files")
    tts.add_argument("--voice1", default=None, help="Host A voice name")
    tts.add_argument("--voice2", default=None, help="Host B voice name")
    tts.add_argument("--lang", default=None, help="Language code")
    tts.add_argument("--speed", type=float, default=1.0, help="Speech speed rate 0.5-2.0")
    tts.add_argument("--engine", default="edge-tts", choices=["edge-tts", "pyttsx3", "none"],
                     help="TTS engine to use (default: edge-tts)")

    # ── merge ──────────────────────────────────────────────
    mrg = subparsers.add_parser(
        "merge",
        help="Merge audio segments into a single podcast file",
        description="Combine individual audio segments into one continuous podcast with chapter markers.",
    )
    mrg.add_argument("--audio-dir", required=True, help="Directory containing audio segments")
    mrg.add_argument("-o", "--output", default=None, help="Output file path (default: podcast_merged.mp3)")
    mrg.add_argument("--format", default="mp3", choices=["mp3", "wav", "ogg"], help="Output format")
    mrg.add_argument("--gap", type=float, default=0.8, help="Silence gap between segments in seconds (default: 0.8)")
    mrg.add_argument("--intro", default=None, help="Path to intro audio file")
    mrg.add_argument("--outro", default=None, help="Path to outro audio file")

    # ── meta ───────────────────────────────────────────────
    meta = subparsers.add_parser(
        "meta",
        help="Generate podcast metadata and RSS feed info",
        description="Create metadata JSON and RSS-compatible feed information for the podcast.",
    )
    meta.add_argument("-i", "--input", required=True, help="Input source for context")
    meta.add_argument("-o", "--output", default=None, help="Output metadata file (default: metadata.json)")
    meta.add_argument("--title", default=None, help="Podcast episode title")
    meta.add_argument("--author", default="PodForge", help="Podcast author name")
    meta.add_argument("--lang", default=None, help="Language code")

    # ── list-voices ────────────────────────────────────────
    voices = subparsers.add_parser(
        "list-voices",
        help="List available TTS voices",
        description="Show all available voices for the selected TTS engine.",
    )
    voices.add_argument("--lang", default=None, help="Filter by language code (e.g., zh-CN, en-US)")
    voices.add_argument("--engine", default="edge-tts", choices=["edge-tts", "pyttsx3"],
                        help="TTS engine (default: edge-tts)")

    # ── version ────────────────────────────────────────────
    ver = subparsers.add_parser("version", help="Show version information")

    return parser


def cmd_generate(args):
    """Full podcast generation pipeline."""
    print_banner()
    print_info("🚀 Starting full podcast generation pipeline...")

    # Step 1: Parse input
    print_info("📖 Step 1/4: Parsing input content...")
    parser = InputParser()
    content = parser.parse(args.input)
    if not content or len(content.strip()) < 50:
        print_error("Input content too short or empty. Need at least 50 characters.")
        return 1
    print_success(f"   Content parsed: {len(content)} characters")

    # Step 2: Generate script
    print_info("✍️  Step 2/4: Generating podcast script...")
    generator = ScriptGenerator(style=args.style, lang=args.lang)
    script = generator.generate(content)
    script_path = os.path.join(args.output, "podcast_script.txt")
    os.makedirs(args.output, exist_ok=True)
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(script)
    print_success(f"   Script saved: {script_path}")

    # Step 3: TTS
    print_info("🎙️  Step 3/4: Generating audio with TTS...")
    engine = TTSEngine(voice1=args.voice1, voice2=args.voice2, lang=args.lang, speed=args.speed)
    audio_dir = os.path.join(args.output, "audio_segments")
    audio_files = engine.generate_from_script(script, audio_dir)
    if not audio_files:
        print_error("No audio files generated. Check TTS engine configuration.")
        return 1
    print_success(f"   Generated {len(audio_files)} audio segments")

    # Step 4: Merge
    if not args.no_merge:
        print_info("🔗 Step 4/4: Merging audio segments...")
        merger = AudioMerger()
        output_file = os.path.join(args.output, f"podcast.{args.format}")
        result = merger.merge(audio_files, output_file, format=args.format)
        if result:
            print_success(f"   Podcast saved: {output_file}")
        else:
            print_warning("   Audio merging skipped (missing dependencies)")
            print_info("   Individual segments available in: " + audio_dir)
    else:
        print_info("⏭️  Step 4/4: Audio merging skipped (--no-merge)")

    # Generate metadata
    meta_gen = MetadataGenerator(title=args.title if hasattr(args, 'title') else None, lang=args.lang)
    meta_path = os.path.join(args.output, "metadata.json")
    meta_gen.generate(content, script, meta_path)
    print_success(f"   Metadata saved: {meta_path}")

    print_banner()
    print_success("🎉 Podcast generation complete!")
    print_info(f"   Output directory: {os.path.abspath(args.output)}")
    return 0


def cmd_script(args):
    """Generate podcast script only."""
    print_banner()
    print_info("✍️  Generating podcast script...")

    parser = InputParser()
    content = parser.parse(args.input)
    if not content or len(content.strip()) < 50:
        print_error("Input content too short or empty. Need at least 50 characters.")
        return 1

    generator = ScriptGenerator(style=args.style, lang=args.lang, max_turns=args.max_turns)
    script = generator.generate(content)

    if args.output:
        os.makedirs(os.path.dirname(args.output) if os.path.dirname(args.output) else ".", exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(script)
        print_success(f"✅ Script saved to: {args.output}")
    else:
        print(script)
    return 0


def cmd_tts(args):
    """Generate audio from script."""
    print_banner()
    print_info("🎙️  Generating audio from script...")

    script_path = Path(args.script)
    if not script_path.exists():
        print_error(f"Script file not found: {args.script}")
        return 1

    with open(script_path, "r", encoding="utf-8") as f:
        script = f.read()

    engine = TTSEngine(voice1=args.voice1, voice2=args.voice2, lang=args.lang, speed=args.speed, engine_name=args.engine)
    audio_files = engine.generate_from_script(script, args.output)

    if audio_files:
        print_success(f"✅ Generated {len(audio_files)} audio segments in: {os.path.abspath(args.output)}")
    else:
        print_error("No audio files generated.")
        return 1
    return 0


def cmd_merge(args):
    """Merge audio segments."""
    print_banner()
    print_info("🔗 Merging audio segments...")

    audio_dir = Path(args.audio_dir)
    if not audio_dir.exists():
        print_error(f"Audio directory not found: {args.audio_dir}")
        return 1

    merger = AudioMerger()
    output_file = args.output or f"podcast_merged.{args.format}"
    result = merger.merge(
        sorted(str(f) for f in audio_dir.glob("*") if f.suffix in (".mp3", ".wav", ".ogg")),
        output_file,
        format=args.format,
        gap=args.gap,
        intro=args.intro,
        outro=args.outro,
    )

    if result:
        print_success(f"✅ Merged podcast saved: {output_file}")
    else:
        print_warning("Audio merging requires additional dependencies (pydub)")
        print_info("Install with: pip install pydub")
        return 1
    return 0


def cmd_meta(args):
    """Generate metadata."""
    print_banner()
    print_info("📋 Generating podcast metadata...")

    parser = InputParser()
    content = parser.parse(args.input)
    if not content:
        print_error("Could not parse input content.")
        return 1

    # Read script if available
    script = ""
    meta_gen = MetadataGenerator(title=args.title, author=args.author, lang=args.lang)

    output_file = args.output or "metadata.json"
    meta_gen.generate(content, script, output_file)
    print_success(f"✅ Metadata saved: {output_file}")
    return 0


def cmd_list_voices(args):
    """List available TTS voices."""
    print_banner()
    engine = TTSEngine(lang=args.lang, engine_name=args.engine)
    voices = engine.list_voices()
    if voices:
        print_info(f"Available voices ({len(voices)} total):")
        for v in voices[:50]:
            print(f"   🎤 {v}")
        if len(voices) > 50:
            print(f"   ... and {len(voices) - 50} more voices")
    else:
        print_warning("No voices found. Check TTS engine installation.")
    return 0


def cmd_version(args):
    """Show version info."""
    print(f"🎙️ PodForge-CLI v{__version__}")
    print(f"   Python {sys.version.split()[0]}")
    print(f"   Platform: {sys.platform}")
    return 0


def cli():
    """Main CLI entry point."""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    commands = {
        "generate": cmd_generate,
        "script": cmd_script,
        "tts": cmd_tts,
        "merge": cmd_merge,
        "meta": cmd_meta,
        "list-voices": cmd_list_voices,
        "version": cmd_version,
    }

    handler = commands.get(args.command)
    if handler:
        return handler(args)
    else:
        parser.print_help()
        return 1
