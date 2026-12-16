"""Publicação do ZIP no GitHub Actions, depois dos testes da main."""
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import time
import zipfile

REPO = "Academia-de-Contadores/kit-ia-escritorio-contabil"
NAME = "kit-chatgpt.zip"
URL = f"https://github.com/{REPO}/releases/latest/download/{NAME}"
PACKAGE = Path("dist/chatgpt") / NAME


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True).strip()


def api(route, *args):
    return json.loads(gh("api", f"repos/{REPO}/{route}", *args))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def contents(data):
    # Ignore compressor and timestamps. Compare every uncompressed file.
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if len(z.namelist()) != len(set(z.namelist())):
            raise ValueError("Nomes duplicados no ZIP")
        return {name: digest(z.read(name)) for name in z.namelist()}


def download(url):
    return subprocess.check_output([
        "curl", "-q", "-fsSL", "--proto", "=https", "--max-time", "30",
        "--retry", "2", url,
    ])


def verify_public(expected):
    for delay in (0, 3, 8, 15):
        time.sleep(delay)
        try:
            if digest(download(URL)) == expected:
                print("Download público verificado", URL, expected)
                return
        except subprocess.CalledProcessError:
            pass
    raise RuntimeError("O link permanente não entregou o ZIP esperado")


def is_current(sha):
    return api("commits/main")["sha"] == sha


def publish(sha, package=PACKAGE):
    if not is_current(sha):
        print("Execução superada por outro commit da main")
        return
    data = package.read_bytes()
    expected = digest(data)
    if json.loads(package.with_suffix(".zip.json").read_text())["zip_sha256"] != expected:
        raise ValueError("ZIP diferente do recibo")
    latest = api("releases/latest")
    old = next((a for a in latest["assets"] if a["name"] == NAME), None)
    if old:
        previous = download(old["browser_download_url"])
        if contents(data) == contents(previous):
            print("Conteúdo já publicado", latest["tag_name"])
            verify_public(digest(previous))
            return

    tag = f"chatgpt-{sha[:12]}"
    # Reuse only a draft for this exact commit after an interrupted upload.
    drafts = json.loads(gh("release", "list", "--limit", "100",
                           "--json", "tagName,isDraft"))
    draft = next((r for r in drafts if r["tagName"] == tag), None)
    if draft:
        if not draft["isDraft"]:
            raise RuntimeError("Tag já publicada. Confira a release Latest.")
        current = json.loads(gh("release", "view", tag, "--json", "targetCommitish"))
        if current["targetCommitish"] != sha:
            raise RuntimeError("Rascunho de outro commit")
        gh("release", "upload", tag, str(package), "--clobber")
    else:
        notes = (f"[Baixar a versão mais recente]({URL})\n\n"
                 f"Importe {NAME} sem descompactar. "
                 f"[Guia de instalação](https://github.com/{REPO}/blob/{sha}/docs/INSTALAR-NO-CHATGPT.md)"
                 f"\n\nSHA-256 desta versão `{expected}`")
        gh("release", "create", tag, str(package), "--draft", "--target", sha,
           "--title", f"Kit para ChatGPT · {sha[:12]}", "--notes", notes)
    rid = int(gh("release", "view", tag, "--json", "databaseId", "--jq", ".databaseId"))
    release = api(f"releases/{rid}")
    if not release["draft"] or release["target_commitish"] != sha or release["tag_name"] != tag:
        raise RuntimeError("Rascunho divergente")
    assets = release["assets"]
    if (len(assets) != 1 or assets[0]["name"] != NAME or
            assets[0].get("digest") != "sha256:" + expected or assets[0]["state"] != "uploaded"):
        raise RuntimeError("Falha de integridade do arquivo no GitHub")
    if not is_current(sha):
        print("A main avançou. O rascunho não foi promovido.")
        return
    api(f"releases/{rid}", "--method", "PATCH", "-F", "draft=false",
        "-F", "prerelease=false", "-f", "make_latest=true")
    verify_public(expected)


if __name__ == "__main__":
    if (os.getenv("GITHUB_REPOSITORY") != REPO or os.getenv("GH_REPO") != REPO
            or os.getenv("GITHUB_REF") != "refs/heads/main"
            or os.getenv("GITHUB_EVENT_NAME") not in {"push", "workflow_dispatch"}):
        raise SystemExit("Publicação permitida apenas no workflow da main")
    publish(os.environ["GITHUB_SHA"])
