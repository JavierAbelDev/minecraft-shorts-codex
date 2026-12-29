"""Instala localmente los paquetes exactos de G5. Requiere Python 3.9+."""
import argparse
import hashlib
import json
import shutil
import tempfile
import urllib.request
import zipfile
from pathlib import Path

PACKS = {
    "classique": (
        "texture-pack-classique-26.4-and-below.zip",
        "https://mediafilez.forgecdn.net/files/10362/961/texture-pack-classique-26.4-and-below.zip",
        "dd01976206c86e4c6f813416b53d4de69957deb438cc3ef13c62154c7d42ac39e6b0d4beea68efe6c0298fea3c81f58d90a13b9fd9347ddd759f684db483a27d"),
    "weskerson": (
        "Weskerson's 3D Items.zip",
        "https://cdn.modrinth.com/data/pUsTu0Hi/versions/Y7lmVtnz/Weskerson%27s%203D%20Items.zip",
        "984b8a118d197238796322b83124b5072ec1cc8b12833ec625d52a385a9186103d909972d793f36da3f7c9ec134397305ca3b9dac941947d891065d9042b18c9")
}


def install(name, root, source):
    filename, url, digest = PACKS[name]
    target = root / name
    if target.exists():
        index = target / "index.json"
        if index.is_file():
            info = json.loads(index.read_text(encoding="utf8"))
            if info["sha512"] == digest and all(
                hashlib.sha256((target / p).read_bytes()).hexdigest() == checksum
                for p, checksum in info["files"].items()
            ):
                print(name, "OK", len(info["files"]))
                return
        raise ValueError(f"Revisa {target} o usa otra carpeta. Se conserva el contenido.")
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        archive = Path(tmp) / "pack.zip"
        if source:
            shutil.copyfile(source / filename, archive)
        else:
            with urllib.request.urlopen(url, timeout=45) as response:
                archive.write_bytes(response.read(10_000_000))
        if hashlib.sha512(archive.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Versión inesperada de {filename}. No se extrajo.")
        stage = Path(tmp) / name
        files = {}
        with zipfile.ZipFile(archive) as z:
            for item in z.infolist():
                key = item.filename
                if item.is_dir() or not (key.startswith("assets/") or key == "pack.mcmeta"):
                    continue
                dest = stage / key
                if not dest.resolve().is_relative_to(stage.resolve()):
                    raise ValueError(key)
                dest.parent.mkdir(parents=True, exist_ok=True)
                data = z.read(item)
                dest.write_bytes(data)
                files[key] = hashlib.sha256(data).hexdigest()
        if not any(k.endswith(".png") for k in files):
            raise ValueError("Sin texturas")
        (stage / "index.json").write_text(json.dumps(
            dict(source=url, sha512=digest, filter="nearest", files=files)), encoding="utf8")
        stage.rename(target)
        print(name, len(files), "archivos instalados")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--dest", type=Path, default=Path("packs"))
    cli.add_argument("--offline", type=Path, help="Directorio con los ZIP originales")
    args = cli.parse_args()
    args.dest.mkdir(parents=True, exist_ok=True)
    for pack in PACKS:
        try:
            install(pack, args.dest, args.offline)
        except (OSError, ValueError, zipfile.BadZipFile) as error:
            cli.error(f"{pack} - {error}")
