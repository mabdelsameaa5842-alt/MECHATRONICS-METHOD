#!/usr/bin/env python3
"""Deterministic Engineering Motion, Animated Graph & Screen-Recording Engine for Ziad (Agent #32 — MECHATRONICS-METHOD v6.0.0).

Subcommands:
- `stitch-frames`: Stitches numbered PNG frames into 1080p H.264 yuv420p .mp4 (PowerPoint & WhatsApp ready).
- `record-window`: Records a live Windows engineering app window (SOLIDWORKS, QEMU, Revit, Navisworks, PharaohTwin.NET) via ffmpeg gdigrab.
- `verify-video`: Audits MP4 stream integrity via ffprobe and extracts a 3x2 (6-keyframe) contact sheet PNG for Claire's read_file visual QA.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def _require_bin(name: str) -> str:
    hit = shutil.which(name)
    if not hit:
        print(json.dumps({"status": "HALT", "reason": f"{name}_NOT_FOUND"}), file=sys.stderr)
        sys.exit(2)
    return hit


def stitch_frames(frames_pattern: str, out_mp4: Path, fps: int = 30, crf: int = 20) -> dict:
    ffmpeg = _require_bin("ffmpeg")
    out_mp4 = out_mp4.resolve()
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg, "-y", "-framerate", str(fps), "-i", frames_pattern,
        "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2",
        "-c:v", "libx264", "-preset", "medium", "-crf", str(crf),
        "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(out_mp4),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not out_mp4.exists():
        return {"status": "FAIL", "stderr_tail": r.stderr[-400:]}
    return {"status": "VIDEO_STITCHED_OK", "mp4_path": str(out_mp4), "size_bytes": out_mp4.stat().st_size, "fps": fps}


def record_window(window_title: str, out_mp4: Path, duration_s: int = 12, fps: int = 30) -> dict:
    ffmpeg = _require_bin("ffmpeg")
    out_mp4 = out_mp4.resolve()
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg, "-y", "-f", "gdigrab", "-framerate", str(fps),
        "-t", str(duration_s), "-i", f"title={window_title}",
        "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(out_mp4),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not out_mp4.exists() or out_mp4.stat().st_size < 4096:
        return {"status": "FAIL", "window_title": window_title, "stderr_tail": r.stderr[-400:]}
    return {"status": "WINDOW_RECORDED_OK", "mp4_path": str(out_mp4), "size_bytes": out_mp4.stat().st_size, "duration_s": duration_s}


def verify_video(mp4_path: Path, contact_sheet_png: Path | None = None) -> dict:
    ffprobe = _require_bin("ffprobe")
    ffmpeg = _require_bin("ffmpeg")
    mp4_path = mp4_path.resolve()
    if not mp4_path.exists():
        return {"status": "HALT", "reason": "VIDEO_FILE_MISSING", "path": str(mp4_path)}

    probe = subprocess.run(
        [ffprobe, "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=codec_name,width,height,r_frame_rate,pix_fmt,duration,nb_frames",
         "-of", "json", str(mp4_path)],
        capture_output=True, text=True,
    )
    if probe.returncode != 0:
        return {"status": "HALT", "reason": "FFPROBE_FAILED", "stderr": probe.stderr[-300:]}
    streams = json.loads(probe.stdout).get("streams", [])
    if not streams:
        return {"status": "HALT", "reason": "NO_VIDEO_STREAM"}
    st = streams[0]
    dur = float(st.get("duration", 0.0) or 0.0)

    sheet_out = contact_sheet_png.resolve() if contact_sheet_png else mp4_path.with_name(mp4_path.stem + "_qa_keyframes.png")
    fps_sample = max(0.2, 6.0 / max(1.0, dur))
    subprocess.run(
        [ffmpeg, "-y", "-i", str(mp4_path),
         "-vf", f"fps={fps_sample:.3f},scale=640:-1,tile=3x2",
         "-frames:v", "1", str(sheet_out)],
        capture_output=True, text=True,
    )
    return {
        "status": "VIDEO_QA_PASS" if dur >= 1.5 and st.get("pix_fmt") == "yuv420p" else "VIDEO_QA_WARN",
        "mp4_path": str(mp4_path),
        "size_kb": round(mp4_path.stat().st_size / 1024, 1),
        "codec": st.get("codec_name"),
        "resolution": f"{st.get('width')}x{st.get('height')}",
        "pix_fmt": st.get("pix_fmt"),
        "duration_s": round(dur, 2),
        "qa_contact_sheet_png": str(sheet_out) if sheet_out.exists() else None,
        "next_action": "Inspect qa_contact_sheet_png via read_file (Claire Visual QA Gate) before final PASS.",
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Ziad (Agent #32) Engineering Motion & Video Capture Engine (v6.0.0)")
    sub = p.add_subparsers(dest="cmd", required=True)

    s1 = sub.add_parser("stitch-frames", help="Stitch PNG frame sequence into H.264 MP4")
    s1.add_argument("--pattern", required=True, help="e.g. frames/frame_%04d.png")
    s1.add_argument("--out", required=True)
    s1.add_argument("--fps", type=int, default=30)
    s1.add_argument("--crf", type=int, default=20)

    s2 = sub.add_parser("record-window", help="Record live Windows app window via gdigrab")
    s2.add_argument("--title", required=True)
    s2.add_argument("--out", required=True)
    s2.add_argument("--duration", type=int, default=12)
    s2.add_argument("--fps", type=int, default=30)

    s3 = sub.add_parser("verify-video", help="Verify MP4 with ffprobe and generate 6-keyframe QA tile sheet")
    s3.add_argument("--video", required=True)
    s3.add_argument("--sheet", default="")

    args = p.parse_args()
    if args.cmd == "stitch-frames":
        print(json.dumps(stitch_frames(args.pattern, Path(args.out), args.fps, args.crf), indent=2))
    elif args.cmd == "record-window":
        print(json.dumps(record_window(args.title, Path(args.out), args.duration, args.fps), indent=2))
    elif args.cmd == "verify-video":
        sh = Path(args.sheet) if args.sheet else None
        print(json.dumps(verify_video(Path(args.video), sh), indent=2))


if __name__ == "__main__":
    main()
