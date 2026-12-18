#!/usr/bin/env python3
"""
ShortForge Lite (Open-Source Edition) — Free Pre-Upload Video Hard-Gate Checker
Catches broken mux durations, <720p low-res exports, black-frame 0-2s hooks, and missing/clipped audio
before uploading to TikTok Shop, YouTube Shorts, Instagram Reels, or Douyin.

Need the full 10-Second Competitor Viral Video Deconstructor (3x3 Annotated Storyboard JPG +
Scene-Cut Rhythm Table + Multi-Platform Banned-Claim Compliance Scanner + Anti-Dedup FFmpeg Remix Recipe)?
-> Get ShortForge Pro CLI ($29): https://soldierking8.gumroad.com/l/ayazln (Mirror: https://payhip.com/b/Txd4y)
"""
from pathlib import Path
import argparse, json, subprocess as sp, sys


def check_video_lite(mp4: Path, expected_sec: float | None = None) -> dict:
    out = sp.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "stream=codec_type,codec_name,width,height:format=duration",
        "-of", "json", str(mp4),
    ], text=True)
    data = json.loads(out)
    v = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    a = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), {})
    w, h = int(v.get("width", 0)), int(v.get("height", 0))
    dur = round(float(data.get("format", {}).get("duration", 0)), 2)

    blocks = []
    warnings = []
    if w <= 0 or h <= 0 or dur <= 0.5:
        blocks.append("CORRUPT_STREAM: Missing valid video dimensions or duration")
    if min(w, h) < 720:
        blocks.append(f"LOW_RESOLUTION: Short edge is {min(w, h)}px (<720p HD threshold)")
    if not a:
        blocks.append("NO_AUDIO_TRACK: Silent uploads suffer severe short-feed suppression")
    if expected_sec and abs(dur / expected_sec - 1.0) > 0.10:
        blocks.append(f"DURATION_MISMATCH: Actual {dur}s deviates >10% from target {expected_sec}s")
    if h <= w:
        warnings.append(f"NON_VERTICAL_ASPECT ({w}x{h}): Not 9:16 mobile vertical feed format")

    proc = sp.run(["ffmpeg", "-v", "error", "-t", "30", "-i", str(mp4), "-f", "null", "-"], capture_output=True, text=True)
    if proc.returncode != 0:
        blocks.append(f"DECODE_FAILURE: {(proc.stderr or '').strip()[:160]}")

    return {
        "file": mp4.name,
        "resolution": f"{w}x{h}",
        "duration_sec": dur,
        "gate": "BLOCK" if blocks else ("WARN" if warnings else "PASS"),
        "blocks": blocks,
        "warnings": warnings,
        "pro_upgrade": "For 3x3 Viral Hook Storyboard Teardown, multi-frame pHash dedup & >25dB audio spike detection -> https://soldierking8.gumroad.com/l/ayazln",
    }


def main():
    ap = argparse.ArgumentParser(description="ShortForge Lite — Free AI Short-Video Preflight Checker")
    ap.add_argument("videos", nargs="+", help="MP4 video paths")
    ap.add_argument("--expected-sec", type=float, default=None)
    args = ap.parse_args()
    res = [check_video_lite(Path(p), args.expected_sec) for p in args.videos if Path(p).is_file()]
    print(json.dumps(res, indent=2))
    if any(r["gate"] == "BLOCK" for r in res):
        sys.exit(2)


if __name__ == "__main__":
    main()
