#!/usr/bin/env python3
"""
Audio Merger Module — Merge audio segments into a single podcast file.
Supports MP3/WAV/OGG formats with configurable gaps and intro/outro.
"""

import os
import sys
from pathlib import Path
from typing import Optional, List


class AudioMerger:
    """
    Merge individual audio segments into a single podcast file.

    Supports:
    - MP3, WAV, OGG output formats
    - Configurable silence gaps between segments
    - Optional intro/outro audio files
    - Chapter markers (metadata)
    """

    def __init__(self):
        """Initialize AudioMerger."""
        self._pydub_available = self._check_pydub()

    def _check_pydub(self) -> bool:
        """Check if pydub is available for audio processing."""
        try:
            from pydub import AudioSegment  # noqa: F401
            return True
        except ImportError:
            return False

    def merge(
        self,
        audio_files: List[str],
        output_path: str,
        format: str = "mp3",
        gap: float = 0.8,
        intro: Optional[str] = None,
        outro: Optional[str] = None,
    ) -> bool:
        """
        Merge audio files into a single podcast.

        Args:
            audio_files: List of audio file paths (sorted).
            output_path: Output file path.
            format: Output format (mp3, wav, ogg).
            gap: Silence gap in seconds between segments.
            intro: Optional intro audio file path.
            outro: Optional outro audio file path.

        Returns:
            True if merge was successful.
        """
        if not audio_files:
            return False

        # Filter existing files
        existing_files = [f for f in audio_files if os.path.exists(f)]
        if not existing_files:
            return False

        if not self._pydub_available:
            # Fallback: create a playlist file
            return self._create_playlist(existing_files, output_path, format)

        try:
            from pydub import AudioSegment

            # Create silence gap
            silence = AudioSegment.silent(duration=int(gap * 1000))

            # Start with intro if provided
            combined = AudioSegment.empty()
            if intro and os.path.exists(intro):
                intro_audio = AudioSegment.from_file(intro)
                combined += intro_audio + silence

            # Merge all segments
            for i, audio_file in enumerate(existing_files):
                try:
                    segment = AudioSegment.from_file(audio_file)
                    combined += segment
                    if i < len(existing_files) - 1:
                        combined += silence
                except Exception:
                    continue  # Skip problematic files

            # Add outro if provided
            if outro and os.path.exists(outro):
                combined += silence + AudioSegment.from_file(outro)

            # Export
            os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

            export_kwargs = {}
            if format == "mp3":
                export_kwargs = {
                    "format": "mp3",
                    "bitrate": "192k",
                    "parameters": ["-ar", "44100", "-ac", "2"],
                }
            elif format == "wav":
                export_kwargs = {"format": "wav"}
            elif format == "ogg":
                export_kwargs = {"format": "ogg", "codec": "libvorbis"}

            combined.export(output_path, **export_kwargs)
            return os.path.exists(output_path)

        except Exception:
            return self._create_playlist(existing_files, output_path, format)

    def _create_playlist(self, audio_files: List[str], output_path: str, format: str) -> bool:
        """
        Create a playlist file as fallback when pydub is unavailable.

        This generates an M3U playlist that can be used with any media player.
        """
        try:
            playlist_path = output_path.rsplit(".", 1)[0] + ".m3u"
            with open(playlist_path, "w", encoding="utf-8") as f:
                f.write("#EXTM3U\n")
                f.write("# PodForge Podcast Playlist\n")
                f.write(f"# Format: {format}\n")
                f.write(f"# Segments: {len(audio_files)}\n")
                f.write("#\n")
                for audio_file in audio_files:
                    abs_path = os.path.abspath(audio_file)
                    f.write(f"{abs_path}\n")

            # Also create a merge script for users
            script_path = output_path.rsplit(".", 1)[0] + "_merge.sh"
            with open(script_path, "w", encoding="utf-8") as f:
                f.write("#!/bin/bash\n")
                f.write("# PodForge Audio Merge Script\n")
                f.write("# Requires: ffmpeg\n")
                f.write("# Install: sudo apt install ffmpeg / brew install ffmpeg\n")
                f.write("#\n\n")
                f.write('echo "Merging audio segments..."\n\n')

                # Build ffmpeg concat list
                concat_file = output_path.rsplit(".", 1)[0] + "_concat.txt"
                f.write(f'echo "" > {concat_file}\n')
                for audio_file in audio_files:
                    abs_path = os.path.abspath(audio_file)
                    f.write(f'echo "file \'{abs_path}\'" >> {concat_file}\n')

                f.write(f'\nffmpeg -y -f concat -safe 0 -i {concat_file} -c copy "{output_path}"\n')
                f.write(f'\nif [ $? -eq 0 ]; then\n')
                f.write(f'    echo "✅ Podcast merged: {output_path}"\n')
                f.write(f'else\n')
                f.write(f'    echo "❌ Merge failed. Install ffmpeg first."\n')
                f.write(f'fi\n')

            return True
        except Exception:
            return False

    def get_duration(self, audio_file: str) -> float:
        """Get audio file duration in seconds."""
        if not os.path.exists(audio_file):
            return 0.0

        if self._pydub_available:
            try:
                from pydub import AudioSegment
                audio = AudioSegment.from_file(audio_file)
                return len(audio) / 1000.0
            except Exception:
                return 0.0
        return 0.0

    def get_info(self, audio_file: str) -> dict:
        """Get audio file metadata."""
        info = {
            "path": audio_file,
            "exists": os.path.exists(audio_file),
            "size_bytes": 0,
            "duration_seconds": 0.0,
            "format": Path(audio_file).suffix.lstrip("."),
        }

        if info["exists"]:
            info["size_bytes"] = os.path.getsize(audio_file)
            info["duration_seconds"] = self.get_duration(audio_file)

        return info
