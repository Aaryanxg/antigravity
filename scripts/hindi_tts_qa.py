#!/usr/bin/env python3
"""
Hindi/Hinglish TTS Pronunciation QA helper.
Splits display `caption_text` from phonetic Devanagari `tts_text`,
generates speech via edge-tts (rate <= +12% by default),
and verifies intelligibility via local faster-whisper round-trip check.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import tempfile
from pathlib import Path

# Common nukta/conjunct/loanword overrides that Indian neural TTS voices stumble on
PHONETIC_OVERRIDES: list[tuple[str, str]] = [
    (r"ख़त्म|खत्म|khatam", "खतम"),
    (r"बिल्कुल", "बिलकुल"),
    (r"ज़रूर", "जरूर"),
    (r"ज़्यादा", "ज्यादा"),
    (r"फ़्री", "फ्री"),
    (r"फ़ाइल", "फाइल"),
    (r"\bVRAM\b", "वी रैम"),
    (r"\bGPU\b", "जी पी यू"),
    (r"\bCPU\b", "सी पी यू"),
    (r"\bAPI\b", "ए पी आई"),
    (r"\bSFX\b", "एस एफ एक्स"),
    (r"\bTTS\b", "टी टी एस"),
    (r"\bAI\b", "ए आई"),
    (r"\blimit\b", "लिमिट"),
]


def apply_phonetic_fixes(text: str) -> str:
    out = text
    for pattern, repl in PHONETIC_OVERRIDES:
        out = re.sub(pattern, repl, out, flags=re.IGNORECASE)
    return out


async def synthesize(tts_text: str, out_path: str, voice: str, rate: str) -> None:
    import edge_tts

    comm = edge_tts.Communicate(tts_text, voice=voice, rate=rate)
    await comm.save(out_path)


def verify_with_whisper(audio_path: str, model_size: str = "tiny", language: str = "hi") -> dict:
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, info = model.transcribe(audio_path, language=language, vad_filter=True)
    text = " ".join(seg.text.strip() for seg in segments).strip()
    return {
        "detected_language": info.language,
        "duration_s": round(info.duration, 2),
        "transcript": text,
    }


def run_qa(caption_text: str, out_audio: str, voice: str, rate: str, model_size: str, lang: str) -> dict:
    tts_text = apply_phonetic_fixes(caption_text)
    asyncio.run(synthesize(tts_text, out_audio, voice=voice, rate=rate))
    check = verify_with_whisper(out_audio, model_size=model_size, language=lang)
    return {
        "caption_text": caption_text,
        "tts_text": tts_text,
        "voice": voice,
        "rate": rate,
        "audio_file": out_audio,
        "audio_bytes": os.path.getsize(out_audio),
        "whisper_check": check,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Hindi/Hinglish TTS generator + faster-whisper QA")
    parser.add_argument("--text", help="Display caption_text to convert and verify")
    parser.add_argument("--out", help="Output MP3 path")
    parser.add_argument("--voice", default="hi-IN-SwaraNeural")
    parser.add_argument("--rate", default="+10%", help="Recommended <= +12%% for Hinglish clarity")
    parser.add_argument("--model", default="tiny", help="faster-whisper model size (tiny/base)")
    parser.add_argument("--lang", default="hi")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        sample = "क्या आपकी AI video limit ख़त्म हो गई है? अब free और unlimited तरीका देखो!"
        with tempfile.TemporaryDirectory() as tmp:
            out_file = str(Path(tmp) / "qa_selftest.mp3")
            result = run_qa(sample, out_file, args.voice, args.rate, args.model, args.lang)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            if result["audio_bytes"] < 2000 or not result["whisper_check"]["transcript"]:
                print("SELF-TEST FAIL")
                return 1
            print("SELF-TEST PASS")
            return 0

    if not args.text or not args.out:
        parser.error("Provide --text and --out, or use --self-test")

    result = run_qa(args.text, args.out, args.voice, args.rate, args.model, args.lang)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
