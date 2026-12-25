"""Reusable two-pass FFmpeg loudness measurement & mastering helper.

Supports platform presets: youtube (-14 LUFS), reels (-15 LUFS),
ebu_r128 (-23 LUFS), and atsc_a85 (-24 LKFS).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

PRESETS: dict[str, dict[str, float]] = {
    "youtube": {"I": -14.0, "TP": -1.0, "LRA": 11.0},
    "reels": {"I": -15.0, "TP": -1.0, "LRA": 7.0},
    "ebu_r128": {"I": -23.0, "TP": -1.0, "LRA": 11.0},
    "atsc_a85": {"I": -24.0, "TP": -2.0, "LRA": 11.0},
}

JSON_BLOCK_RE = re.compile(r"\{[^{}]*\"input_i\"[^{}]*\}", re.DOTALL)


def measure_loudness(input_path: Path, target: dict[str, float]) -> dict[str, str]:
    af = f"loudnorm=I={target['I']}:TP={target['TP']}:LRA={target['LRA']}:print_format=json"
    cmd = ["ffmpeg", "-hide_banner", "-i", str(input_path), "-vn", "-af", af, "-f", "null", "-"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg measure pass failed:\n{proc.stderr.strip()}")
    match = JSON_BLOCK_RE.search(proc.stderr)
    if not match:
        raise RuntimeError("Could not find loudnorm JSON block in FFmpeg output.")
    return json.loads(match.group(0))


def normalize_audio(
    input_path: Path, output_path: Path, target: dict[str, float], stats: dict[str, str]
) -> None:
    af = (
        f"loudnorm=I={target['I']}:TP={target['TP']}:LRA={target['LRA']}:linear=true:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}"
    )
    is_wav = output_path.suffix.lower() == ".wav"
    audio_codec = ["-c:a", "pcm_s24le"] if is_wav else ["-c:a", "aac", "-b:a", "192k"]
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-y",
        "-i",
        str(input_path),
        "-c:v",
        "copy",
        "-af",
        af,
        "-ar",
        "48000",
        *audio_codec,
        str(output_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg normalize pass failed:\n{proc.stderr.strip()}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Two-pass FFmpeg loudness QC & mastering.")
    parser.add_argument("input", type=Path, help="Input audio or video file")
    parser.add_argument("--preset", choices=sorted(PRESETS.keys()), default="youtube")
    parser.add_argument("--output", type=Path, help="Output file path")
    parser.add_argument("--measure-only", action="store_true", help="Only print loudness metrics")
    args = parser.parse_args()

    if not args.input.is_file():
        print(f"Error: file not found: {args.input}", file=sys.stderr)
        return 1

    target = PRESETS[args.preset]
    stats = measure_loudness(args.input, target)
    print(json.dumps({"preset": args.preset, "target": target, "measured": stats}, indent=2))

    if args.measure_only:
        return 0

    output_path = args.output or args.input.with_name(f"{args.input.stem}_{args.preset}{args.input.suffix}")
    normalize_audio(args.input, output_path, target, stats)
    after = measure_loudness(output_path, target)
    print(json.dumps({"output": str(output_path), "verified": after}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
