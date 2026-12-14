"""Instala o kit da Academia (versão com trava) no Codex. Python 3.9+, sem dependências.

Uso (o Codex roda por você):
  python3 instalar_codex.py --zip /caminho/academia-skills-contabeis-piloto.zip
  python3 instalar_codex.py --pasta /caminho/plugin            # pasta já extraída

O que faz:
1. Copia as skills de skills/<nome> para ~/.agents/skills/<nome> (ou --dest).
   Se já existir uma skill com o mesmo nome e conteúdo diferente, para ANTES de
   escrever e avisa (faça backup fora da pasta de skills e rode de novo com --substituir).
2. Liga o conector da Academia no Codex (codex mcp add ... --url ...), se ainda não estiver.
3. Diz o último passo: `codex mcp login academia-de-contadores` (abre o login no navegador).
Não executa scripts das skills e não mexe em outras configurações.
"""
import argparse, filecmp, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path

NOME_MCP = "academia-de-contadores"
URL_MCP = "https://executor.alltius.dev/mcp"


def origem(args):
    if args.pasta:
        return Path(args.pasta)
    tmp = Path(tempfile.mkdtemp(prefix="kit-ac-"))
    with zipfile.ZipFile(args.zip) as z:
        for n in z.namelist():
            alvo = (tmp / n).resolve()
            if not str(alvo).startswith(str(tmp.resolve())):
                sys.exit(f"caminho inválido no zip: {n}")
        z.extractall(tmp)
    return tmp


def iguais(a, b):
    c = filecmp.dircmp(a, b)
    if c.left_only or c.right_only or c.diff_files or c.funny_files:
        return False
    return all(iguais(Path(a) / d, Path(b) / d) for d in c.common_dirs)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--zip")
    g.add_argument("--pasta")
    ap.add_argument("--dest", default=str(Path.home() / ".agents" / "skills"))
    ap.add_argument("--substituir", action="store_true", help="troca skills de mesmo nome (faça backup antes)")
    ap.add_argument("--sem-conector", action="store_true")
    a = ap.parse_args()

    base = origem(a)
    skills = sorted(p for p in (base / "skills").iterdir() if (p / "SKILL.md").exists())
    if not skills:
        sys.exit("não achei skills/<nome>/SKILL.md no pacote")
    dest = Path(a.dest)
    dest.mkdir(parents=True, exist_ok=True)

    conflitos = [s.name for s in skills if (dest / s.name).exists() and not iguais(s, dest / s.name)]
    if conflitos and not a.substituir:
        sys.exit("Já existem skills com estes nomes e conteúdo diferente em " + str(dest) + ":\n  " + "\n  ".join(conflitos)
                 + "\nFaça backup fora da pasta de skills e rode de novo com --substituir. Nada foi alterado.")
    for s in skills:
        if (dest / s.name).exists():
            shutil.rmtree(dest / s.name)
        shutil.copytree(s, dest / s.name)
    print(f"{len(skills)} skills instaladas em {dest}")

    if a.sem_conector:
        return
    if not shutil.which("codex"):
        print(f"Codex CLI não encontrado. Para ligar o conector depois: codex mcp add {NOME_MCP} --url {URL_MCP}")
        return
    lista = subprocess.run(["codex", "mcp", "list"], capture_output=True, text=True)
    if NOME_MCP in lista.stdout:
        print(f"Conector {NOME_MCP} já estava ligado.")
    else:
        r = subprocess.run(["codex", "mcp", "add", NOME_MCP, "--url", URL_MCP], capture_output=True, text=True)
        print(r.stdout.strip() or r.stderr.strip() or f"Conector {NOME_MCP} ligado.")
    print(f"Último passo: rode `codex mcp login {NOME_MCP}` e faça login com o e-mail da Academia. Depois abra uma conversa nova.")


if __name__ == "__main__":
    main()
