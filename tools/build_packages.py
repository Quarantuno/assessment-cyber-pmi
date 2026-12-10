"""Allinea la skill inclusa nel plugin e genera gli ZIP di distribuzione."""
import json
import os
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
NAME = "assessment-cyber-pmi"
SOURCE = ROOT / NAME
PLUGIN = ROOT / "plugins" / NAME
MANIFEST = Path(".codex-plugin/plugin.json")


def source_files():
    files = []
    for path in sorted(SOURCE.rglob("*")):
        relative = path.relative_to(SOURCE)
        if any(part.startswith(".") or part == "__pycache__" for part in relative.parts):
            continue
        if path.is_symlink():
            raise ValueError(f"Collegamento simbolico inatteso: {relative}")
        if path.is_file() and path.suffix in {".md", ".yaml", ".py", ".csv"}:
            files.append(relative)
    return files


def write_zip(output, files):
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as tmp:
        filename = tmp.name
    try:
        with ZipFile(filename, "w") as archive:
            for name, path in sorted(files.items()):
                entry = ZipInfo(name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
        os.replace(filename, output)
    finally:
        Path(filename).unlink(missing_ok=True)


def main():
    dest = ROOT / "dist"
    dest.mkdir(exist_ok=True)
    version = json.loads((PLUGIN / MANIFEST).read_text())["version"]
    skill_files = source_files()
    bundled = PLUGIN / "skills" / NAME
    for rel in skill_files:
        target = bundled / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((SOURCE / rel).read_bytes())
    extra = {p.relative_to(bundled) for p in bundled.rglob("*") if p.is_file()} - set(skill_files)
    if extra:
        raise ValueError(f"File estranei nella copia del plugin: {sorted(map(str, extra))}")
    standalone = {f"{NAME}/{rel.as_posix()}": SOURCE / rel for rel in skill_files}
    contents = {f"skills/{name}": path for name, path in standalone.items()}
    for rel in [MANIFEST, Path("assets/logo.svg")]:
        contents[rel.as_posix()] = PLUGIN / rel
    write_zip(dest / f"{NAME}.zip", standalone)
    write_zip(dest / f"{NAME}-plugin-{version}.zip", contents)


if __name__ == "__main__":
    main()
