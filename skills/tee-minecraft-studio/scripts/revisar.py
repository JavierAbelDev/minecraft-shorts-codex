"""Revisión técnica de un corto de Tee."""
import argparse
import json
import subprocess
from fractions import Fraction
from pathlib import Path

cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("video", type=Path)
cli.add_argument("--clip", action="store_true")
args = cli.parse_args()
path = str(args.video.resolve(strict=True))
meta = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path]))
streams = meta["streams"]
v = next((s for s in streams if s["codec_type"] == "video"), None)
if not v or v["codec_name"] != "h264" or v["width"] * 16 != v["height"] * 9:
    cli.error("Se requiere vídeo H.264 vertical 9:16")
duration = float(meta["format"]["duration"])
if not args.clip:
    if v["width"] != 1440 or Fraction(v["avg_frame_rate"]) != 60:
        cli.error("Se esperaba 1440x2560 a 60 fps")
    if not 45 <= duration <= 115:
        cli.error("Duración fuera del rango")
    if not any(s["codec_name"] == "aac" for s in streams):
        cli.error("Falta audio AAC")
subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", path, "-f", "null", "-"], check=True)
print("OK", v["width"], v["height"], duration, "s")
