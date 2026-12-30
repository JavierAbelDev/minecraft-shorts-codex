"""Revisión técnica de un corto de Tee."""
import argparse
import json
import subprocess
from fractions import Fraction
from pathlib import Path

from planos import intervals, read_plan


def samples(plan, risks, total):
    shots = intervals(read_plan(plan), 60)
    if shots[-1][1] != total:
        raise ValueError(f"El plan termina en {shots[-1][1]} fotogramas y el vídeo tiene {total}")
    labels = {}
    for i, (start, stop, _) in enumerate(shots, 1):
        for frame, phase in [(start, "inicio"), ((start + stop) // 2, "mitad"), (stop - 1, "fin")]:
            labels.setdefault(frame, []).append(f"T{i:02} {phase}")
    for frame in risks:
        if not 0 <= frame < total:
            raise ValueError(f"Riesgo fuera del vídeo: {frame}")
        labels.setdefault(frame, []).append("riesgo")
    return dict(sorted(labels.items()))


cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("video", type=Path)
cli.add_argument("--clip", action="store_true")
cli.add_argument("--muestras", nargs=2, type=Path, metavar=("PLAN", "CARPETA"),
                 help="Guarda tres vistas por plano del máster en una carpeta nueva")
cli.add_argument("--riesgo", type=int, action="append", default=[],
                 help="Fotograma adicional desde cero. Se puede repetir")
args = cli.parse_args()
if args.riesgo and not args.muestras:
    cli.error("--riesgo requiere --muestras")
if args.clip and args.muestras:
    cli.error("--muestras requiere un máster completo")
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
cmd = ["ffmpeg", "-v", "error", "-xerror", "-i", path]
if args.muestras:
    plan, folder = args.muestras
    if not v.get("nb_frames") or Fraction(v["r_frame_rate"]) != 60:
        cli.error("Se requiere un máster de 60 fps con recuento de fotogramas")
    try:
        labels = samples(plan, args.riesgo, int(v["nb_frames"]))
        folder.mkdir(parents=True, exist_ok=False)
    except (ValueError, OSError, TypeError, ArithmeticError, AttributeError) as exc:
        cli.error(str(exc))
    expr = "+".join(f"eq(n,{n})" for n in labels)
    cmd += ["-map", "0:v:0", "-vf", f"select='{expr}',scale=360:640",
            "-fps_mode", "passthrough", "-start_number", "0", str(folder / "%04d.png"),
            "-map", "0:a"]
subprocess.run(cmd + ["-f", "null", "-"], check=True)
if args.muestras:
    index = {}
    for i, (frame, marks) in enumerate(labels.items()):
        image = folder / f"{i:04}.png"
        if not image.is_file() or not image.stat().st_size:
            cli.error(f"Falta captura del fotograma {frame}")
        index[image.name] = {"fotograma": frame, "segundo": round(frame / 60, 4), "marcas": marks}
    (folder / "indice.json").write_text(json.dumps(index, indent=2), encoding="utf-8")
    print(len(index), "capturas en", folder)
print("OK", v["width"], v["height"], duration, "s")
