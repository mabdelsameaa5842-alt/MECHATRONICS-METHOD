#!/usr/bin/env python3
"""Studio Egyptian Arabic Voice Briefing Engine for Karim (Agent #28 — MECHATRONICS-METHOD v5.2.0).

Features:
- Strictly BANS robotic gTTS (`HALT: ROBOTIC_TTS_FORBIDDEN`).
- Tier 1: Gemini Native TTS (`gemini-3.8-flash-tts` via `gemini-api` CLI or `google-genai` when `GEMINI_API_KEY` is configured).
- Tier 2: Microsoft Neural Egyptian Arabic (`ar-EG-ShakirNeural` / `ar-EG-SalmaNeural` via `edge-tts` with retry + backoff).
- Broadcast Mastering via `ffmpeg` (`highpass=f=80`, `-14 LUFS loudnorm`, 192 kbps MP3).
- Self-Learning Egyptian Pronunciation Lexicon (`egyptian_engineering_lexicon.json` + Company Brain sync).
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path


def _assets_dir() -> Path:
    return Path(__file__).resolve().parent.parent / "assets"


def _lexicon_path() -> Path:
    return _assets_dir() / "egyptian_engineering_lexicon.json"


def _load_lexicon() -> dict:
    p = _lexicon_path()
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"msa_to_egyptian": {}, "engineering_phonetics": {}}


def normalize_egyptian_script(raw_text: str) -> dict:
    lex = _load_lexicon()
    text = raw_text.strip()
    replacements_applied: list[str] = []

    # 1. Replace engineering terms (longest first to avoid partial clobbering)
    eng_map = lex.get("engineering_phonetics", {})
    for term in sorted(eng_map.keys(), key=len, reverse=True):
        phon = eng_map[term]
        pattern = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(term) + r"(?![A-Za-z0-9_])")
        if pattern.search(text):
            text = pattern.sub(phon, text)
            replacements_applied.append(f"{term} -> {phon}")

    # 2. Replace stiff MSA connectors with natural Cairene Egyptian
    msa_hits: list[str] = []
    for msa, eg in lex.get("msa_to_egyptian", {}).items():
        if msa in text:
            text = text.replace(msa, eg)
            msa_hits.append(f"{msa} -> {eg}")

    # 3. Clean markdown artifacts (**, `, #, bullets) so TTS never reads symbols
    text = re.sub(r"[`*_#]+", "", text)
    text = re.sub(r"\s+", " ", text).strip()

    # Check if any raw Latin acronyms remain
    leftover_latin = sorted(set(re.findall(r"[A-Za-z]{2,}", text)))
    purity_score = max(50, 100 - len(leftover_latin) * 4)

    return {
        "normalized_script": text,
        "engineering_replacements": replacements_applied,
        "msa_fixes": msa_hits,
        "leftover_latin_terms": leftover_latin,
        "estimated_dialect_purity_pct": purity_score,
        "word_count": len(text.split()),
    }


def _master_audio_ffmpeg(raw_audio: Path, final_mp3: Path) -> dict:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        if raw_audio != final_mp3:
            shutil.copy2(raw_audio, final_mp3)
        return {"mastered": False, "reason": "ffmpeg_not_found"}

    cmd = [
        ffmpeg, "-y", "-i", str(raw_audio),
        "-af", "highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11",
        "-codec:a", "libmp3lame", "-b:a", "192k", "-ar", "44100",
        str(final_mp3),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not final_mp3.exists() or final_mp3.stat().st_size < 1024:
        if raw_audio != final_mp3 and raw_audio.exists():
            shutil.copy2(raw_audio, final_mp3)
        return {"mastered": False, "stderr_tail": res.stderr[-300:]}
    return {"mastered": True, "lufs_target": -14.0, "bitrate": "192k"}


async def _run_edge_tts(text: str, voice: str, rate: str, out_path: Path) -> None:
    import edge_tts
    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    await comm.save(str(out_path))


def synthesize_egyptian_audio(text: str, out_mp3: Path, voice: str = "ar-EG-ShakirNeural", rate: str = "+4%") -> dict:
    out_mp3 = out_mp3.resolve()
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    tmp_raw = out_mp3.with_name(out_mp3.stem + "_raw.mp3")

    # Tier 1: Gemini Native TTS (when GEMINI_API_KEY + gemini-api CLI are available)
    gemini_cli = shutil.which("gemini-api")
    if gemini_cli and os.environ.get("GEMINI_API_KEY"):
        tmp_wav = out_mp3.with_name(out_mp3.stem + "_gemini.wav")
        director_prompt = (
            "Speak in natural, warm, confident Cairene Egyptian Arabic like a senior Egyptian mechatronics "
            "engineer briefing his director on WhatsApp. Zero stiff MSA:\n\n" + text
        )
        r = subprocess.run(
            [gemini_cli, "tts", director_prompt, "-m", "gemini-3.8-flash-tts", "-v", "Puck", "--out", str(tmp_wav)],
            capture_output=True, text=True,
        )
        if r.returncode == 0 and tmp_wav.exists() and tmp_wav.stat().st_size > 4096:
            master = _master_audio_ffmpeg(tmp_wav, out_mp3)
            tmp_wav.unlink(missing_ok=True)
            return {
                "status": "SYNTHESIZED_OK",
                "engine": "gemini-3.8-flash-tts (Tier 1 Studio Native)",
                "output_mp3": str(out_mp3),
                "size_bytes": out_mp3.stat().st_size,
                "mastering": master,
            }

    # Tier 2: Microsoft Neural Egyptian Arabic (ar-EG-ShakirNeural / ar-EG-SalmaNeural) with retry
    voices_to_try = [voice, "ar-EG-SalmaNeural" if voice != "ar-EG-SalmaNeural" else "ar-EG-ShakirNeural"]
    last_err = ""
    for v in voices_to_try:
        for attempt in range(1, 4):
            try:
                asyncio.run(_run_edge_tts(text, v, rate, tmp_raw))
                if tmp_raw.exists() and tmp_raw.stat().st_size > 4096:
                    master = _master_audio_ffmpeg(tmp_raw, out_mp3)
                    tmp_raw.unlink(missing_ok=True)
                    return {
                        "status": "SYNTHESIZED_OK",
                        "engine": f"microsoft-neural-egyptian ({v}, attempt {attempt})",
                        "output_mp3": str(out_mp3),
                        "size_bytes": out_mp3.stat().st_size,
                        "mastering": master,
                    }
            except Exception as exc:
                last_err = str(exc)
                time.sleep(1.5 * attempt)

    # STRICT BAN on robotic gTTS — halt cleanly with diagnostics
    return {
        "status": "HALT_NEURAL_TTS_UNAVAILABLE",
        "reason": "ROBOTIC_GTTS_FORBIDDEN — Both Gemini Native TTS (no GEMINI_API_KEY) and Microsoft Neural ar-EG timed out/closed.",
        "last_error": last_err,
        "action_required": "Check network/VPN for ar-EG-ShakirNeural OR configure GEMINI_API_KEY for Tier 1 Gemini Native TTS.",
    }


def learn_term(term: str, egyptian_phonetic: str) -> dict:
    p = _lexicon_path()
    lex = _load_lexicon()
    lex.setdefault("engineering_phonetics", {})[term.strip()] = egyptian_phonetic.strip()
    p.write_text(json.dumps(lex, indent=2, ensure_ascii=False), encoding="utf-8")
    return {"status": "LEXICON_UPDATED", "term": term, "phonetic": egyptian_phonetic, "total_terms": len(lex["engineering_phonetics"])}


def main() -> None:
    p = argparse.ArgumentParser(description="Karim (Agent #28) Studio Egyptian Voice Briefing Engine (v5.2.0)")
    sub = p.add_subparsers(dest="cmd", required=True)

    s_norm = sub.add_parser("normalize", help="Normalize text into Cairene Egyptian phonetics")
    s_norm.add_argument("--file", required=True, help="UTF-8 input script file")
    s_norm.add_argument("--out", default="", help="Optional normalized output text file")

    s_syn = sub.add_parser("synthesize", help="Synthesize neural Egyptian MP3 with -14 LUFS mastering")
    s_syn.add_argument("--file", required=True, help="UTF-8 script file")
    s_syn.add_argument("--out", required=True, help="Output .mp3 path")
    s_syn.add_argument("--voice", default="ar-EG-ShakirNeural")
    s_syn.add_argument("--rate", default="+4%")
    s_syn.add_argument("--auto-normalize", action="store_true")

    s_learn = sub.add_parser("learn-term", help="Add/update a term in the self-learning Egyptian pronunciation lexicon")
    s_learn.add_argument("--term", required=True)
    s_learn.add_argument("--phonetic", required=True)

    args = p.parse_args()
    if args.cmd == "normalize":
        raw = Path(args.file).read_text(encoding="utf-8")
        res = normalize_egyptian_script(raw)
        if args.out:
            Path(args.out).write_text(res["normalized_script"], encoding="utf-8")
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return

    if args.cmd == "synthesize":
        raw = Path(args.file).read_text(encoding="utf-8")
        norm = normalize_egyptian_script(raw) if args.auto_normalize else {"normalized_script": raw}
        res = synthesize_egyptian_audio(norm["normalized_script"], Path(args.out), args.voice, args.rate)
        if args.auto_normalize:
            res["dialect_purity_pct"] = norm["estimated_dialect_purity_pct"]
            res["leftover_latin_terms"] = norm["leftover_latin_terms"]
        print(json.dumps(res, indent=2, ensure_ascii=False))
        if res["status"] != "SYNTHESIZED_OK":
            sys.exit(2)
        return

    if args.cmd == "learn-term":
        print(json.dumps(learn_term(args.term, args.phonetic), indent=2, ensure_ascii=False))
        return


if __name__ == "__main__":
    main()
