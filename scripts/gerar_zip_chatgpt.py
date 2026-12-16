"""Gera o pacote piloto ChatGPT sem modificar as fontes (Python 3.10+)."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {".md", ".yaml", ".yml"}
SKIP = {"__pycache__", ".git", ".cache", "node_modules", ".venv", ".pytest_cache"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def collect(root):
    skills = root / "plugin/skills"
    distribution = root / "distribuicao/chatgpt"
    for path in (root / "plugin", skills, root / "distribuicao", distribution):
        if path.is_symlink():
            raise ValueError(f"Link simbólico proibido: {path}")
    files = {}
    for name in (".codex-plugin/plugin.json", ".mcp.json", "icon.svg"):
        path = distribution / ("plugin.json" if name == ".codex-plugin/plugin.json" else name)
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Arquivo inválido: {path}")
        files[name] = (path.read_bytes(), path.relative_to(root).as_posix())
    guide = root / "docs/INSTALAR-NO-CHATGPT.md"
    if guide.is_symlink() or guide.parent.is_symlink() or not guide.is_file():
        raise ValueError("Guia inválido")
    files[guide.name] = (guide.read_bytes(), guide.relative_to(root).as_posix())
    count = 0
    for base, dirs, names in os.walk(skills, followlinks=False):
        base = Path(base)
        for name in dirs + names:
            if (base / name).is_symlink():
                raise ValueError(f"Link simbólico proibido: {base / name}")
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith("."))
        for name in sorted(names):
            path = base / name
            if name.startswith(".") or path.suffix.lower() not in ALLOWED:
                continue
            if not path.is_file():
                raise ValueError(f"Arquivo inválido: {path}")
            rel = path.relative_to(skills)
            if len(rel.parts) == 2 and name == "SKILL.md":
                count += 1
            files["skills/" + rel.as_posix()] = (path.read_bytes(), path.relative_to(root).as_posix())
    if count != 27:
        raise ValueError(f"Esperadas 27 skills, encontradas {count}")
    for name in {p.split("/")[1] for p in files if p.startswith("skills/")}:
        if f"skills/{name}/SKILL.md" not in files:
            raise ValueError(f"Skill sem SKILL.md: {name}")
    return files


def build(root, output):
    root = Path(root).resolve()
    output = Path(output).absolute()
    if output.suffix.lower() != ".zip":
        raise ValueError("O destino deve terminar em .zip")
    if output.is_symlink() or output.parent.resolve() != output.parent:
        raise ValueError("Destino com link simbólico")
    for source in (root / "plugin", root / "distribuicao"):
        if output.is_relative_to(source):
            raise ValueError("Destino dentro das fontes")
    receipt_path = output.with_suffix(output.suffix + ".json")
    if receipt_path.is_symlink():
        raise ValueError("Recibo é link simbólico")
    files = collect(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, (data, _) in sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, data, compresslevel=9)
    receipt = {
        "zip_sha256": digest(output.read_bytes()),
        "files": {name: {"sha256": digest(data), "source": source}
                  for name, (data, source) in sorted(files.items())},
    }
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/chatgpt/kit-chatgpt.zip")
    args = parser.parse_args()
    receipt = build(ROOT, args.output)
    print(f"ZIP: {args.output} SHA-256: {receipt['zip_sha256']}")


if __name__ == "__main__":
    main()
