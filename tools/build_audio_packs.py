"""Stage 8: Synthesize US and UK pronunciation audio with Piper TTS, trim silence,
loudness-normalize, encode as 32 kbps mono Opus in Ogg, pack into binary files
<= 24 MB per part (under GitHub's 25 MB web upload limit), and write offsets back
into dictionary.db.

Requires `piper` (or `python3 -m piper`) and `ffmpeg` on PATH.
Verify each voice's MODEL_CARD license permits redistribution in an app before running.
"""

import argparse
import shutil
import sqlite3
import subprocess
import tempfile
from pathlib import Path
from typing import Tuple

from config import ASSETS_DIR, DEFAULT_DB_PATH, MAX_AUDIO_PACK_PART_BYTES
from schema import finalize_database


def synthesize_and_encode_clip(
    word: str,
    model_path: Path,
    temp_dir: Path,
    bitrate: str = "32k",
) -> bytes:
    wav_path = temp_dir / "raw.wav"
    ogg_path = temp_dir / "clip.ogg"

    subprocess.run(
        ["piper", "--model", str(model_path), "--output_file", str(wav_path)],
        input=word.encode("utf-8"),
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    # Trim leading/trailing silence, loudness-normalize (EBU R128), mono 32 kbps Opus in Ogg.
    af_filter = (
        "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-45dB,"
        "areverse,silenceremove=start_periods=1:start_silence=0.04:start_threshold=-45dB,areverse,"
        "loudnorm=I=-16:TP=-1.5:LRA=11"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(wav_path),
            "-af", af_filter,
            "-ac", "1", "-c:a", "libopus", "-b:a", bitrate, "-vbr", "on",
            "-application", "voip", str(ogg_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return ogg_path.read_bytes()


def pack_accent(
    conn: sqlite3.Connection,
    accent: str,
    model_path: Path,
    voice_name: str,
    voice_license: str,
    voice_url: str,
    out_dir: Path,
    bitrate: str = "32k",
) -> Tuple[int, int]:
    assert accent in ("us", "uk")
    if not shutil.which("piper") or not shutil.which("ffmpeg"):
        raise RuntimeError("Both `piper` and `ffmpeg` must be installed on PATH to build audio packs.")

    out_dir.mkdir(parents=True, exist_ok=True)
    # Remove stale parts for this accent
    for old in out_dir.glob(f"audio_{accent}_*.pack"):
        old.unlink()

    entries = conn.execute("SELECT id, headword FROM entries ORDER BY id ASC").fetchall()
    part_idx = 0
    current_offset = 0
    total_bytes = 0
    part_path = out_dir / f"audio_{accent}_{part_idx:02d}.pack"
    part_file = part_path.open("wb")

    try:
        with tempfile.TemporaryDirectory(prefix=f"piper_{accent}_") as tmp:
            temp_dir = Path(tmp)
            for entry_id, headword in entries:
                clip = synthesize_and_encode_clip(headword, model_path, temp_dir, bitrate=bitrate)
                clip_len = len(clip)
                if current_offset + clip_len > MAX_AUDIO_PACK_PART_BYTES and current_offset > 0:
                    part_file.close()
                    part_idx += 1
                    current_offset = 0
                    part_path = out_dir / f"audio_{accent}_{part_idx:02d}.pack"
                    part_file = part_path.open("wb")

                part_file.write(clip)
                conn.execute(
                    f"UPDATE entries SET audio_{accent}_part = ?, audio_{accent}_off = ?, audio_{accent}_len = ? WHERE id = ?",
                    (part_idx, current_offset, clip_len, entry_id),
                )
                current_offset += clip_len
                total_bytes += clip_len

        conn.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES(?, ?)",
            (f"audio_{accent}_voice", voice_name),
        )
        conn.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES(?, ?)",
            (f"audio_{accent}_license", voice_license),
        )
        conn.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES(?, ?)",
            (f"audio_{accent}_url", voice_url),
        )
        conn.commit()
    finally:
        part_file.close()

    return part_idx + 1, total_bytes


def main() -> None:
    parser = argparse.ArgumentParser(description="Build US and UK Opus audio packs for dictionary.db")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument("--out-dir", type=Path, default=ASSETS_DIR)
    parser.add_argument("--us-model", type=Path, required=True)
    parser.add_argument("--uk-model", type=Path, required=True)
    parser.add_argument("--us-voice-name", default="en_US-lessac-medium")
    parser.add_argument("--us-voice-license", required=True, help="Verified license from voice MODEL_CARD")
    parser.add_argument("--us-voice-url", default="https://huggingface.co/rhasspy/piper-voices")
    parser.add_argument("--uk-voice-name", default="en_GB-alan-medium")
    parser.add_argument("--uk-voice-license", required=True, help="Verified license from voice MODEL_CARD")
    parser.add_argument("--uk-voice-url", default="https://huggingface.co/rhasspy/piper-voices")
    parser.add_argument("--bitrate", default="32k")
    args = parser.parse_args()

    conn = sqlite3.connect(str(args.db))
    try:
        us_parts, us_bytes = pack_accent(
            conn, "us", args.us_model, args.us_voice_name, args.us_voice_license,
            args.us_voice_url, args.out_dir, bitrate=args.bitrate,
        )
        uk_parts, uk_bytes = pack_accent(
            conn, "uk", args.uk_model, args.uk_voice_name, args.uk_voice_license,
            args.uk_voice_url, args.out_dir, bitrate=args.bitrate,
        )
        finalize_database(conn)
        print(f"US pack: {us_parts} part(s), {us_bytes / (1024 * 1024):.2f} MB")
        print(f"UK pack: {uk_parts} part(s), {uk_bytes / (1024 * 1024):.2f} MB")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
