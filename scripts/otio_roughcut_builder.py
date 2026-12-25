"""
Build a vendor-neutral OpenTimelineIO (.otio) rough-cut timeline from a video
using PySceneDetect cut detection + ffprobe metadata.

Usage:
  python otio_roughcut_builder.py input.mp4 output.otio [--threshold 27.0]
  python otio_roughcut_builder.py --self-test
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import opentimelineio as otio
from scenedetect import ContentDetector, detect


def probe_video(video_path: Path) -> tuple[float, float]:
    """Return (fps, duration_seconds) via ffprobe."""
    cmd = [
        "ffprobe",
        "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=r_frame_rate:format=duration",
        "-of", "json",
        str(video_path),
    ]
    raw = subprocess.check_output(cmd, text=True)
    data = json.loads(raw)
    rate_str = data["streams"][0]["r_frame_rate"]
    num, den = (float(x) for x in rate_str.split("/"))
    fps = num / den if den else 30.0
    duration = float(data["format"]["duration"])
    return fps, duration


def build_otio_timeline(video_path: Path, threshold: float = 27.0) -> otio.schema.Timeline:
    """Detect scene cuts and assemble an OTIO Timeline with Video + Audio tracks."""
    fps, duration = probe_video(video_path)
    scenes = detect(str(video_path), ContentDetector(threshold=threshold))
    if not scenes:
        ranges = [(0.0, duration)]
    else:
        ranges = [(s.seconds, e.seconds) for s, e in scenes]

    timeline = otio.schema.Timeline(name=f"{video_path.stem}_roughcut")
    v_track = otio.schema.Track(name="V1", kind=otio.schema.TrackKind.Video)
    a_track = otio.schema.Track(name="A1", kind=otio.schema.TrackKind.Audio)
    media_url = video_path.resolve().as_uri()

    for idx, (start_s, end_s) in enumerate(ranges, start=1):
        dur_s = max(0.0, end_s - start_s)
        if dur_s <= 0.0:
            continue
        src_range = otio.opentime.TimeRange(
            start_time=otio.opentime.RationalTime(round(start_s * fps), fps),
            duration=otio.opentime.RationalTime(round(dur_s * fps), fps),
        )
        for track in (v_track, a_track):
            clip = otio.schema.Clip(
                name=f"{video_path.stem}_S{idx:02d}",
                media_reference=otio.schema.ExternalReference(target_url=media_url),
                source_range=src_range,
            )
            clip.metadata["antigravity"] = {"scene_index": idx, "detector": "PySceneDetect"}
            track.append(clip)

    timeline.tracks.append(v_track)
    timeline.tracks.append(a_track)
    return timeline


def run_self_test() -> int:
    """Generate a synthetic 3-color-scene MP4, build .otio, round-trip verify, clean up."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        src = tmp_dir / "synthetic_3scene.mp4"
        out = tmp_dir / "synthetic_3scene.otio"

        # 3 distinct solid-color scenes (1.5s each = 4.5s total) + 440 Hz tone
        vf = (
            "color=c=red:s=320x180:d=1.5:r=24[c0];"
            "color=c=blue:s=320x180:d=1.5:r=24[c1];"
            "color=c=green:s=320x180:d=1.5:r=24[c2];"
            "[c0][c1][c2]concat=n=3:v=1:a=0[v]"
        )
        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-filter_complex", vf,
            "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=4.5",
            "-map", "[v]", "-map", "0:a",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
            str(src),
        ]
        subprocess.check_call(cmd)

        tl = build_otio_timeline(src, threshold=20.0)
        otio.adapters.write_to_file(tl, str(out), adapter_name="otio_json")

        reloaded = otio.adapters.read_from_file(str(out), adapter_name="otio_json")
        v_clips = len(reloaded.tracks[0])
        a_clips = len(reloaded.tracks[1])
        total_dur = reloaded.duration().to_seconds()
        ok = v_clips == 3 and a_clips == 3 and 4.3 <= total_dur <= 4.7

        print(json.dumps({
            "self_test": "PASS" if ok else "FAIL",
            "video_clips": v_clips,
            "audio_clips": a_clips,
            "duration_sec": round(total_dur, 3),
            "otio_bytes": out.stat().st_size,
        }, indent=2))
        return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Build an OTIO rough-cut timeline from video scene cuts.")
    parser.add_argument("input", nargs="?", help="Input video file path")
    parser.add_argument("output", nargs="?", help="Output .otio file path")
    parser.add_argument("--threshold", type=float, default=27.0, help="PySceneDetect ContentDetector threshold")
    parser.add_argument("--self-test", action="store_true", help="Run synthetic 3-scene smoke test")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()
    if not args.input or not args.output:
        parser.error("Provide both input video and output .otio path, or use --self-test.")

    src = Path(args.input)
    out = Path(args.output)
    if not src.is_file():
        print(f"Error: input file not found: {src}", file=sys.stderr)
        return 2

    tl = build_otio_timeline(src, threshold=args.threshold)
    otio.adapters.write_to_file(tl, str(out), adapter_name="otio_json")
    print(f"Wrote {out} ({len(tl.tracks[0])} scenes, {tl.duration().to_seconds():.2f}s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
