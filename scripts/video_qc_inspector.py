"""Automated video & audio QC inspector using local FFmpeg/ffprobe.

Checks:
- Container, codec, resolution, fps (flags VFR risk), pixel format, color tags
- Audio codec, sample rate (flags non-48kHz), channels
- Integrated loudness (LUFS), true peak (dBTP), LRA vs platform preset
- Optional Waveform + Vectorscope QC snapshot PNG

Zero third-party dependencies. Safe read-only on source media.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

PRESETS: dict[str, dict[str, float]] = {
    "youtube": {"I": -14.0, "TP": -1.0, "tolerance_lu": 1.5},
    "reels": {"I": -15.0, "TP": -1.0, "tolerance_lu": 1.5},
    "ebu_r128": {"I": -23.0, "TP": -1.0, "tolerance_lu": 1.0},
    "atsc_a85": {"I": -24.0, "TP": -2.0, "tolerance_lu": 1.0},
}

JSON_BLOCK_RE = re.compile(r"\{[^{}]*\"input_i\"[^{}]*\}", re.DOTALL)


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed:\n{' '.join(cmd)}\n{proc.stderr.strip()}")
    return proc


def probe_media(path: Path) -> dict[str, object]:
    proc = run_cmd(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=format_name,duration,size,bit_rate:"
            "stream=index,codec_type,codec_name,width,height,pix_fmt,"
            "r_frame_rate,avg_frame_rate,color_space,color_transfer,"
            "color_primaries,sample_rate,channels",
            "-of",
            "json",
            str(path),
        ]
    )
    return json.loads(proc.stdout)


def measure_loudness(path: Path, target_i: float, target_tp: float) -> dict[str, str]:
    af = f"loudnorm=I={target_i}:TP={target_tp}:LRA=11:print_format=json"
    proc = run_cmd(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-vn", "-af", af, "-f", "null", "-"]
    )
    match = JSON_BLOCK_RE.search(proc.stderr)
    if not match:
        raise RuntimeError("Could not parse loudnorm JSON output.")
    return json.loads(match.group(0))


def generate_scope_png(video_path: Path, out_png: Path, at_sec: float = 0.5) -> None:
    vf = (
        "split=3[main][w][v];"
        "[w]waveform=mode=column:components=1,scale=320:200[wf];"
        "[v]vectorscope=mode=color2,scale=200:200[vs];"
        "[main]scale=640:-2[base];"
        "[base][wf]overlay=10:10[tmp];"
        "[tmp][vs]overlay=W-w-10:10"
    )
    run_cmd(
        [
            "ffmpeg",
            "-hide_banner",
            "-y",
            "-ss",
            str(at_sec),
            "-i",
            str(video_path),
            "-vf",
            vf,
            "-frames:v",
            "1",
            str(out_png),
        ]
    )


def evaluate_qc(path: Path, preset_name: str, scope_out: Path | None) -> dict[str, object]:
    preset = PRESETS[preset_name]
    meta = probe_media(path)
    streams = meta.get("streams", [])
    warnings: list[str] = []

    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    if v_stream:
        if v_stream.get("r_frame_rate") != v_stream.get("avg_frame_rate"):
            warnings.append("Variable Frame Rate (VFR) detected — lip-sync drift risk.")
        if not v_stream.get("color_space"):
            warnings.append("Missing color_space metadata tag (consider tagging bt709).")
    else:
        warnings.append("No video stream detected.")

    loudness = None
    if a_stream:
        if a_stream.get("sample_rate") != "48000":
            warnings.append(f"Audio sample rate is {a_stream.get('sample_rate')} Hz (recommend 48000 Hz).")
        loudness = measure_loudness(path, preset["I"], preset["TP"])
        in_i = float(loudness["input_i"])
        in_tp = float(loudness["input_tp"])
        if abs(in_i - preset["I"]) > preset["tolerance_lu"]:
            warnings.append(
                f"Integrated loudness {in_i:.2f} LUFS outside {preset['I']:.1f} ± {preset['tolerance_lu']:.1f}."
            )
        if in_tp > preset["TP"]:
            warnings.append(f"True peak {in_tp:.2f} dBTP exceeds ceiling {preset['TP']:.1f} dBTP.")
    else:
        warnings.append("No audio stream detected.")

    if scope_out and v_stream:
        generate_scope_png(path, scope_out)

    return {
        "file": str(path),
        "preset": preset_name,
        "target": preset,
        "passed": len(warnings) == 0,
        "warnings": warnings,
        "video": v_stream,
        "audio": a_stream,
        "loudness": loudness,
        "scope_png": str(scope_out) if scope_out else None,
    }


def self_test(preset_name: str) -> int:
    with tempfile.TemporaryDirectory(prefix="video_qc_test_") as tmp:
        d = Path(tmp)
        sample = d / "sample_9x16.mp4"
        scope = d / "scope.png"
        run_cmd(
            [
                "ffmpeg",
                "-hide_banner",
                "-y",
                "-f",
                "lavfi",
                "-i",
                "testsrc2=size=1080x1920:rate=30:duration=2",
                "-f",
                "lavfi",
                "-i",
                "sine=frequency=440:duration=2",
                "-af",
                "loudnorm=I=-14:TP=-1.0:LRA=7",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-colorspace",
                "bt709",
                "-color_primaries",
                "bt709",
                "-color_trc",
                "bt709",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-ar",
                "48000",
                str(sample),
            ]
        )
        report = evaluate_qc(sample, preset_name, scope)
        report["scope_png_bytes"] = scope.stat().st_size if scope.exists() else 0
        print(json.dumps(report, indent=2))
        return 0 if report["scope_png_bytes"] > 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only video/audio QC inspector.")
    parser.add_argument("input", nargs="?", type=Path, help="Video/audio file to inspect")
    parser.add_argument("--preset", choices=sorted(PRESETS.keys()), default="youtube")
    parser.add_argument("--scope-out", type=Path, help="Optional PNG output for waveform+vectorscope")
    parser.add_argument("--self-test", action="store_true", help="Run synthetic self-test")
    args = parser.parse_args()

    if args.self_test:
        return self_test(args.preset)
    if not args.input or not args.input.is_file():
        parser.error("Provide an existing input file or use --self-test.")
    print(json.dumps(evaluate_qc(args.input, args.preset, args.scope_out), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
