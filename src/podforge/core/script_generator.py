#!/usr/bin/env python3
"""
Script Generator Module — Generate podcast-style dialogue scripts from content.
Creates natural two-host conversation scripts with multiple style options.
"""

import re
import random
import textwrap
from typing import Optional, List, Tuple


class ScriptGenerator:
    """
    Generate podcast-style two-host dialogue scripts from source content.

    Supports multiple styles:
    - conversational: Casual, engaging discussion
    - educational: Informative, structured teaching
    - storytelling: Narrative-driven, dramatic
    - technical: Precise, detailed explanations
    """

    # Style-specific configurations
    STYLE_CONFIGS = {
        "conversational": {
            "host_a_name": "Alex",
            "host_b_name": "Sam",
            "openings": [
                "Hey everyone, welcome back to another episode!",
                "Hi there! Thanks for tuning in today.",
                "Hello and welcome! We've got something really interesting to share.",
                "Hey folks, glad you could join us for today's deep dive!",
            ],
            "transitions": [
                "That's a great point. And you know what else is interesting?",
                "Exactly! And if we look at it from another angle...",
                "Right, and this brings us to something really fascinating.",
                "Yeah, I was thinking the same thing. Let me add...",
                "That reminds me of something really important.",
                "Absolutely. And here's where it gets really good.",
            ],
            "closings": [
                "Well, that's all for today. Thanks for listening!",
                "Thanks for joining us! See you in the next episode.",
                "That wraps it up for today. Until next time!",
                "Great discussion! Don't forget to subscribe for more.",
            ],
            "reactions": [
                "Wow, that's really interesting!",
                "Hmm, I hadn't thought of it that way before.",
                "That makes a lot of sense when you put it that way.",
                "Oh absolutely, I completely agree with that.",
                "That's a really important point, actually.",
                "Fascinating! Tell me more about that.",
            ],
        },
        "educational": {
            "host_a_name": "Professor",
            "host_b_name": "Student",
            "openings": [
                "Welcome to today's lesson. Today we'll be exploring an important topic.",
                "Good day, learners. Let's dive into today's subject matter.",
                "Hello everyone. In today's session, we'll break down a key concept.",
            ],
            "transitions": [
                "Building on that foundation, let's move to the next concept.",
                "Now that we understand that, let's look at a related idea.",
                "This leads us to an important question that we should address.",
                "Let me summarize what we've covered and introduce the next point.",
            ],
            "closings": [
                "That concludes today's lesson. Keep exploring and stay curious!",
                "Thank you for learning with us today. Review the key points and practice!",
                "Great job making it through today's material. See you next time!",
            ],
            "reactions": [
                "That's a key insight to remember.",
                "Excellent question. Let me clarify that point.",
                "This is a fundamental concept that builds on what we discussed.",
                "Note how this connects to our earlier discussion.",
            ],
        },
        "storytelling": {
            "host_a_name": "Narrator",
            "host_b_name": "Commentator",
            "openings": [
                "Once upon a time, in a world not so different from ours...",
                "Picture this: a story that changed everything.",
                "Let me take you on a journey through a remarkable tale.",
            ],
            "transitions": [
                "And then, something unexpected happened...",
                "As the story unfolds, we discover something truly remarkable.",
                "But wait — there's a twist you won't see coming.",
                "The plot thickens as we delve deeper into this narrative.",
            ],
            "closings": [
                "And so, the story comes to an end. But the lessons live on.",
                "That's the tale. What will you take away from it?",
                "The curtain falls on this story, but its impact continues.",
            ],
            "reactions": [
                "Can you believe that?",
                "This is where it gets really interesting...",
                "What a turning point in the story!",
                "The stakes couldn't be higher at this moment.",
            ],
        },
        "technical": {
            "host_a_name": "Engineer",
            "host_b_name": "Analyst",
            "openings": [
                "Welcome to the technical deep dive. Today we're analyzing a key topic.",
                "Hello everyone. Let's get into the technical details of today's subject.",
                "Greetings. In this episode, we'll break down the technical aspects.",
            ],
            "transitions": [
                "From a technical perspective, this is significant because...",
                "The implementation detail here is worth noting...",
                "Let's examine the architecture and how this fits in.",
                "The performance implications of this are noteworthy.",
            ],
            "closings": [
                "That covers the technical overview. Thanks for following along.",
                "We've covered the key technical points. Until next time.",
                "That wraps up our technical analysis. Happy coding!",
            ],
            "reactions": [
                "That's a critical design decision.",
                "The efficiency gains here are substantial.",
                "This approach has clear advantages over alternatives.",
                "Interesting trade-off. Let's analyze the implications.",
            ],
        },
    }

    def __init__(self, style: str = "conversational", lang: Optional[str] = None, max_turns: int = 0):
        """
        Initialize ScriptGenerator.

        Args:
            style: Script style (conversational, educational, storytelling, technical)
            lang: Target language code (None = auto-detect)
            max_turns: Maximum dialogue turns (0 = auto based on content length)
        """
        if style not in self.STYLE_CONFIGS:
            style = "conversational"
        self.style = style
        self.config = self.STYLE_CONFIGS[style]
        self.lang = lang
        self.max_turns = max_turns

    def generate(self, content: str) -> str:
        """
        Generate a podcast script from content.

        Args:
            content: Source text content.

        Returns:
            Formatted podcast script with two-host dialogue.
        """
        if not content or len(content.strip()) < 50:
            return ""

        # Split content into segments
        segments = self._segment_content(content)
        if not segments:
            return ""

        # Calculate number of dialogue turns
        num_turns = self._calculate_turns(len(content), len(segments))

        # Build dialogue
        dialogue = self._build_dialogue(segments, num_turns)

        # Format output
        return self._format_script(dialogue)

    def _segment_content(self, content: str) -> List[str]:
        """Split content into logical segments for dialogue."""
        # Split by paragraphs first
        paragraphs = [p.strip() for p in content.split("\n\n") if p.strip() and len(p.strip()) > 20]

        if not paragraphs:
            # Fall back to sentences
            sentences = re.split(r'(?<=[.!?。！？])\s+', content)
            paragraphs = [s.strip() for s in sentences if len(s.strip()) > 20]

        # Merge very short segments
        merged = []
        buffer = ""
        for p in paragraphs:
            if len(buffer) + len(p) < 500:
                buffer = f"{buffer} {p}".strip()
            else:
                if buffer:
                    merged.append(buffer)
                buffer = p
        if buffer:
            merged.append(buffer)

        return merged if merged else [content[:1000]]

    def _calculate_turns(self, content_length: int, num_segments: int) -> int:
        """Calculate optimal number of dialogue turns."""
        if self.max_turns > 0:
            return min(self.max_turns, num_segments * 2)

        # Base turns on content length
        if content_length < 500:
            return 6
        elif content_length < 2000:
            return 10
        elif content_length < 5000:
            return 16
        elif content_length < 10000:
            return 24
        else:
            return min(30, num_segments * 2)

    def _build_dialogue(self, segments: List[str], num_turns: int) -> List[Tuple[str, str, str]]:
        """
        Build dialogue turns from content segments.

        Returns:
            List of (speaker_name, speaker_role, text) tuples.
        """
        dialogue = []
        host_a = self.config["host_a_name"]
        host_b = self.config["host_b_name"]

        # Opening
        opening = random.choice(self.config["openings"])
        dialogue.append((host_a, "Host A", opening))

        # Distribute content across dialogue turns
        total_content_turns = num_turns - 2  # Reserve for opening and closing
        segment_idx = 0
        current_speaker = host_b

        for i in range(total_content_turns):
            if segment_idx >= len(segments):
                # Add reactions when content runs out
                reaction = random.choice(self.config["reactions"])
                dialogue.append((current_speaker, "Host B" if current_speaker == host_b else "Host A", reaction))
                current_speaker = host_a if current_speaker == host_b else host_b
                continue

            segment = segments[segment_idx]
            segment_idx += 1

            # Split long segments into dialogue-friendly chunks
            chunks = self._chunk_text(segment, max_chars=300)

            for chunk in chunks:
                if len(dialogue) >= num_turns - 1:
                    break

                # Alternate speakers
                role = "Host A" if current_speaker == host_a else "Host B"
                dialogue.append((current_speaker, role, chunk))

                # Add transition/reaction between content turns
                if random.random() < 0.4 and len(dialogue) < num_turns - 1:
                    other = host_a if current_speaker == host_b else host_b
                    other_role = "Host A" if other == host_a else "Host B"
                    transition = random.choice(self.config["transitions"])
                    dialogue.append((other, other_role, transition))

                current_speaker = host_a if current_speaker == host_b else host_b

            if len(dialogue) >= num_turns - 1:
                break

        # Closing
        closing = random.choice(self.config["closings"])
        dialogue.append((host_a, "Host A", closing))

        return dialogue

    def _chunk_text(self, text: str, max_chars: int = 300) -> List[str]:
        """Split text into dialogue-friendly chunks."""
        if len(text) <= max_chars:
            return [text]

        # Try to split at sentence boundaries
        sentences = re.split(r'(?<=[.!?。！？；;])\s*', text)
        chunks = []
        buffer = ""

        for sentence in sentences:
            if len(buffer) + len(sentence) <= max_chars:
                buffer = f"{buffer} {sentence}".strip()
            else:
                if buffer:
                    chunks.append(buffer)
                buffer = sentence

        if buffer:
            chunks.append(buffer)

        return chunks if chunks else [text[:max_chars]]

    def _format_script(self, dialogue: List[Tuple[str, str, str]]) -> str:
        """Format dialogue into a readable podcast script."""
        lines = []
        lines.append("=" * 60)
        lines.append("🎙️  PODFORGE PODCAST SCRIPT")
        lines.append(f"Style: {self.style.title()}")
        lines.append(f"Hosts: {self.config['host_a_name']} & {self.config['host_b_name']}")
        lines.append(f"Total turns: {len(dialogue)}")
        lines.append("=" * 60)
        lines.append("")

        for i, (speaker, role, text) in enumerate(dialogue, 1):
            lines.append(f"[{i:03d}] {speaker} ({role}):")
            lines.append(f"      {text}")
            lines.append("")

        lines.append("=" * 60)
        lines.append("END OF SCRIPT")
        lines.append("=" * 60)

        return "\n".join(lines)
