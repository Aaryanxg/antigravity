"""Reusable FFmpeg 9:16 ASS caption burn-in + 3-layer procedural SFX smoke test.

Builds a 3-second 1080x1920 vertical clip with:
- Procedural low-end thud + mid whoosh + high UI tick layered in FFmpeg
- Safe-zone ASS kinetic subtitle (PlayResX=1080, PlayResY=1920)
- Optional ffprobe JSON verification

Cleans up all intermediate temp files automatically when run with --self-test.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

ASS_TEMPLATE = """[Script Info]
Title: Vertical Safe-Zone Test
ScriptType: v4.00+
Collisions: Normal
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial Black,56,&H00FFFFFF,&H0000FFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,120,300,520,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.20,0:00:01.40,Default,,0,0,0,,{\\pos(540,1100)\\c&H0000FFFF&}STOP{\\c&H00FFFFFF&} scrolling
Dialogue: 0,0:00:01.48,0:00:02.90,Default,,0,0,0,,{\\pos(540,1100)}Clean {\\c&H0000FFFF&}9:16{\\c&H00FFFFFF&} captions
"""


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed:\n{' '.join(cmd)}\n{proc.stderr.strip()}")
    return proc


def escape_ass_path(path: Path) -> str:
    return str(path.resolve()).replace("\\", "/").replace(":", "\\:")


def render_vertical_test(output_mp4: Path, work_dir: Path) -> dict[str, object]:
    ass_path = work_dir / "safezone.ass"
    ass_path.write_text(ASS_TEMPLATE, encoding="utf-8")

    # 3-layer procedural SFX: low thud (90 Hz), mid body (320 Hz), high tick (2400 Hz)
    filter_complex = (
        f"[0:v]ass='{escape_ass_path(ass_path)}'[vout];"
        "[1:a]afade=t=out:st=0.05:d=0.35,volume=0.5[low];"
        "[2:a]afade=t=in:st=0.0:d=0.05,afade=t=out:st=0.10:d=0.25,adelay=200|200,volume=0.25[mid];"
        "[3:a]afade=t=out:st=0.01:d=0.08,adelay=1480|1480,volume=0.18[hi];"
        "[low][mid][hi]amix=inputs=3:duration=longest:normalize=0,apad=whole_dur=3.0,"
        "loudnorm=I=-15:TP=-1.0:LRA=7[aout]"
    )

    run_cmd(
        [
            "ffmpeg",
            "-hide_banner",
            "-y",
            "-f",
            "lavfi",
            "-i",
            "color=c=#18181B:s=1080x1920:d=3:r=30",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=90:duration=0.4",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=320:duration=0.35",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=2400:duration=0.09",
            "-filter_complex",
            filter_complex,
            "-map",
            "[vout]",
            "-map",
            "[aout]",
            "-t",
            "3.0",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            "20",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            "48000",
            str(output_mp4),
        ]
    )

    probe = run_cmd(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration,size:stream=codec_type,codec_name,width,height,sample_rate",
            "-of",
            "json",
            str(output_mp4),
        ]
    )
    return json.loads(probe.stdout)


def main() -> int:
    parser = argparse.ArgumentParser(description="Test 9:16 ASS caption + layered SFX render.")
    parser.add_argument("--output", type=Path, help="Keep rendered MP4 at this path")
    parser.add_argument("--self-test", action="store_true", help="Render to temp dir and verify")
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="ass_sfx_test_") as tmp:
        work_dir = Path(tmp)
        target_mp4 = args.output if args.output else work_dir / "vertical_test.mp4"
        info = render_vertical_test(target_mp4, work_dir)
        print(json.dumps({"ok": True, "output": str(target_mp4), "probe": info}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
