"""
Unified Human-in-the-Loop post-production prep pipeline (read-only on source media).

Chains verified local tools into one output folder:
  1. PySceneDetect + OpenTimelineIO -> <stem>_roughcut.otio (Resolve-ready V1+A1)
  2. video_qc_inspector -> <stem>_scope.png + loudness/VFR/color QC JSON
  3. Optional --transcribe -> faster-whisper + 9:16 active-word <stem>_captions.ass
  4. Summary -> pipeline_report.json

Usage:
  python auto_edit_pipeline.py input.mp4 --out-dir ./out [--preset youtube] [--transcribe]
  python auto_edit_pipeline.py --self-test
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import opentimelineio as otio  # noqa: E402
from otio_roughcut_builder import build_otio_timeline  # noqa: E402
from video_qc_inspector import (  # noqa: E402
    PRESETS,
    generate_scope_png,
    measure_loudness,
    probe_media,
)
from whisper_word_to_ass import build_ass, transcribe_with_faster_whisper  # noqa: E402


def run_pipeline(
    src: Path,
    out_dir: Path,
    preset: str = "youtube",
    threshold: float = 27.0,
    transcribe: bool = False,
    model_size: str = "small",
    words_per_line: int = 3,
) -> dict[str, object]:
    """Execute read-only prep pipeline and write all artifacts into out_dir."""
    if not src.is_file():
        raise FileNotFoundError(f"Source media not found: {src}")
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = src.stem

    # 1. OTIO rough-cut timeline
    otio_path = out_dir / f"{stem}_roughcut.otio"
    tl = build_otio_timeline(src, threshold=threshold)
    otio.adapters.write_to_file(tl, str(otio_path), adapter_name="otio_json")

    # 2. Technical QC + Waveform/Vectorscope PNG
    p_cfg = PRESETS[preset]
    probe = probe_media(src)
    loudness = measure_loudness(src, p_cfg["I"], p_cfg["TP"])
    scope_png = out_dir / f"{stem}_scope.png"
    generate_scope_png(src, scope_png, at_sec=0.5)

    # 3. Optional faster-whisper -> 9:16 active-word ASS captions
    ass_path: Path | None = None
    word_count = 0
    if transcribe:
        words = transcribe_with_faster_whisper(src, model_size)
        word_count = len(words)
        ass_path = out_dir / f"{stem}_captions.ass"
        ass_path.write_text(build_ass(words, words_per_line=words_per_line), encoding="utf-8")

    report: dict[str, object] = {
        "source": str(src.resolve()),
        "preset": preset,
        "scenes_detected": len(tl.tracks[0]),
        "duration_sec": round(tl.duration().to_seconds(), 3),
        "input_lufs": loudness.get("input_i"),
        "input_tp_db": loudness.get("input_tp"),
        "target_lufs": p_cfg["I"],
        "streams": len(probe.get("streams", [])),  # type: ignore[arg-type]
        "outputs": {
            "otio": str(otio_path),
            "scope_png": str(scope_png),
            "captions_ass": str(ass_path) if ass_path else None,
        },
        "transcribed_words": word_count,
    }
    report_path = out_dir / "pipeline_report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def run_self_test() -> int:
    """Create a synthetic 3-scene MP4, run full prep pipeline (no model dl), verify outputs."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        src = tmp_dir / "demo_3scene.mp4"
        out_dir = tmp_dir / "out"
        vf = (
            "color=c=red:s=320x180:d=1.5:r=24[c0];"
            "color=c=blue:s=320x180:d=1.5:r=24[c1];"
            "color=c=green:s=320x180:d=1.5:r=24[c2];"
            "[c0][c1][c2]concat=n=3:v=1:a=0[v]"
        )
        subprocess.check_call([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-filter_complex", vf,
            "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=4.5",
            "-map", "[v]", "-map", "0:a",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
            str(src),
        ])
        report = run_pipeline(src, out_dir, preset="reels", threshold=20.0, transcribe=False)
        outputs = report["outputs"]  # type: ignore[index]
        otio_ok = Path(outputs["otio"]).is_file() and Path(outputs["otio"]).stat().st_size > 100
        png_ok = Path(outputs["scope_png"]).is_file() and Path(outputs["scope_png"]).stat().st_size > 1000
        json_ok = (out_dir / "pipeline_report.json").is_file()
        ok = otio_ok and png_ok and json_ok and report["scenes_detected"] == 3
        print(json.dumps({"self_test": "PASS" if ok else "FAIL", **report}, indent=2))
        return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Run unified HITL video prep pipeline.")
    parser.add_argument("input", nargs="?", help="Input video file path")
    parser.add_argument("--out-dir", default="pipeline_out", help="Output folder for artifacts")
    parser.add_argument("--preset", choices=sorted(PRESETS.keys()), default="youtube")
    parser.add_argument("--threshold", type=float, default=27.0)
    parser.add_argument("--transcribe", action="store_true", help="Also generate 9:16 ASS captions")
    parser.add_argument("--model", default="small", help="faster-whisper model size")
    parser.add_argument("--words-per-line", type=int, default=3)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()
    if not args.input:
        parser.error("Provide an input video path or use --self-test.")

    report = run_pipeline(
        Path(args.input),
        Path(args.out_dir),
        preset=args.preset,
        threshold=args.threshold,
        transcribe=args.transcribe,
        model_size=args.model,
        words_per_line=args.words_per_line,
    )
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
