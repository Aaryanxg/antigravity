"""
Convert word-level timestamps (faster-whisper or JSON) into 9:16 mobile safe-zone
active-word highlight .ass karaoke subtitles (1080x1920).

Usage:
  python whisper_word_to_ass.py input.mp4 output.ass [--model small] [--words-per-line 3]
  python whisper_word_to_ass.py --from-json words.json output.ass
  python whisper_word_to_ass.py --self-test
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path
from typing import TypedDict


class WordStamp(TypedDict):
    word: str
    start: float
    end: float


def format_ass_time(seconds: float) -> str:
    """Format seconds as ASS timestamp H:MM:SS.cc."""
    s = max(0.0, seconds)
    hrs = int(s // 3600)
    mins = int((s % 3600) // 60)
    secs = int(s % 60)
    cs = int(round((s - int(s)) * 100))
    if cs >= 100:
        secs += 1
        cs = 0
    return f"{hrs}:{mins:02d}:{secs:02d}.{cs:02d}"


def ass_header(font: str = "Arial", font_size: int = 76, margin_v: int = 460) -> str:
    """1080x1920 vertical header keeping text clear of bottom Reels/Shorts UI."""
    return (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        "PlayResX: 1080\n"
        "PlayResY: 1920\n"
        "ScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, "
        "BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, "
        "BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Active,{font},{font_size},&H0000FFFF,&H00FFFFFF,&H00111111,&H80000000,"
        f"-1,0,0,0,100,100,1,0,1,5,2,2,90,90,{margin_v},1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )


def build_ass(
    words: list[WordStamp],
    words_per_line: int = 3,
    highlight_bgr: str = "&H0000FFFF&",
    base_bgr: str = "&H00FFFFFF&",
) -> str:
    """Chunk words into short punchy lines with active-word color pop."""
    lines = [ass_header()]
    chunk_size = max(1, words_per_line)
    for i in range(0, len(words), chunk_size):
        chunk = words[i : i + chunk_size]
        for active_idx, cur in enumerate(chunk):
            start = format_ass_time(cur["start"])
            end = format_ass_time(max(cur["end"], cur["start"] + 0.08))
            styled_tokens = []
            for j, tok in enumerate(chunk):
                clean = tok["word"].strip().replace("{", "").replace("}", "")
                color = highlight_bgr if j == active_idx else base_bgr
                scale = r"\fscx108\fscy108" if j == active_idx else r"\fscx100\fscy100"
                styled_tokens.append(rf"{{\1c{color}{scale}}}{clean}")
            lines.append(f"Dialogue: 0,{start},{end},Active,,0,0,0,,{' '.join(styled_tokens)}\n")
    return "".join(lines)


def transcribe_with_faster_whisper(media_path: Path, model_size: str) -> list[WordStamp]:
    """Run local faster-whisper with word_timestamps=True."""
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(media_path), word_timestamps=True, vad_filter=True)
    words: list[WordStamp] = []
    for seg in segments:
        for w in seg.words or []:
            text = w.word.strip()
            if text:
                words.append({"word": text, "start": float(w.start), "end": float(w.end)})
    return words


def run_self_test() -> int:
    """Verify ASS generation + real FFmpeg libass burn on 1080x1920 synthetic clip."""
    sample: list[WordStamp] = [
        {"word": "Nobody", "start": 0.1, "end": 0.55},
        {"word": "notices", "start": 0.55, "end": 1.05},
        {"word": "the", "start": 1.05, "end": 1.25},
        {"word": "cut.", "start": 1.25, "end": 1.75},
        {"word": "Everybody", "start": 1.85, "end": 2.35},
        {"word": "feels", "start": 2.35, "end": 2.75},
        {"word": "it.", "start": 2.75, "end": 3.0},
    ]
    ass_text = build_ass(sample, words_per_line=3)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        ass_path = tmp_dir / "captions.ass"
        out_mp4 = tmp_dir / "burned.mp4"
        ass_path.write_text(ass_text, encoding="utf-8")

        # Escape Windows path for FFmpeg libass filter
        esc_ass = str(ass_path).replace("\\", "/").replace(":", r"\:")
        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", "color=c=#111827:s=1080x1920:d=3.2:r=30",
            "-vf", f"ass='{esc_ass}'",
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            str(out_mp4),
        ]
        subprocess.check_call(cmd)

        probe = subprocess.check_output([
            "ffprobe", "-v", "error",
            "-show_entries", "stream=width,height,codec_name:format=duration",
            "-of", "json", str(out_mp4),
        ], text=True)
        info = json.loads(probe)
        stream = info["streams"][0]
        ok = stream["width"] == 1080 and stream["height"] == 1920 and out_mp4.stat().st_size > 1000
        print(json.dumps({
            "self_test": "PASS" if ok else "FAIL",
            "dialogue_events": ass_text.count("Dialogue:"),
            "resolution": f"{stream['width']}x{stream['height']}",
            "duration_sec": round(float(info["format"]["duration"]), 3),
            "burned_bytes": out_mp4.stat().st_size,
        }, indent=2))
        return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 9:16 active-word ASS captions.")
    parser.add_argument("input", nargs="?", help="Video/audio path (or JSON when --from-json)")
    parser.add_argument("output", nargs="?", help="Output .ass file path")
    parser.add_argument("--from-json", action="store_true", help="Read word timestamps from JSON list")
    parser.add_argument("--model", default="small", help="faster-whisper model size")
    parser.add_argument("--words-per-line", type=int, default=3, help="Max words per caption chunk")
    parser.add_argument("--self-test", action="store_true", help="Run synthetic libass burn test")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()
    if not args.input or not args.output:
        parser.error("Provide input and output paths, or use --self-test.")

    src = Path(args.input)
    out = Path(args.output)
    if args.from_json:
        words: list[WordStamp] = json.loads(src.read_text(encoding="utf-8"))
    else:
        words = transcribe_with_faster_whisper(src, args.model)

    out.write_text(build_ass(words, words_per_line=args.words_per_line), encoding="utf-8")
    print(f"Wrote {out} ({len(words)} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
