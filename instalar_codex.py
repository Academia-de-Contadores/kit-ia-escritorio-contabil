"""Instala o kit da Academia (versão com trava) no Codex. Python 3.9+, sem dependências.

Uso (o Codex roda por você):
  python3 instalar_codex.py --zip /caminho/academia-skills-contabeis-piloto.zip
  python3 instalar_codex.py --pasta /caminho/plugin            # pasta já extraída

O que faz:
1. Copia as skills de skills/<nome> para ~/.agents/skills/<nome> (ou --dest).
   Se já existir uma skill com o mesmo nome e conteúdo diferente, para ANTES de
   escrever e avisa (faça backup fora da pasta de skills e rode de novo com --substituir).
2. Liga o conector da Academia no Codex (codex mcp add ... --url ...), se ainda não estiver.
3. Mostra o login do Executor ao vivo, quando `codex mcp add` pedir autorização.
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
    if lista.returncode:
        print("Não consegui conferir os conectores do Codex. Veja o erro do CLI e tente de novo.", file=sys.stderr)
        if lista.stderr:
            print(lista.stderr.strip(), file=sys.stderr)
        return lista.returncode
    if any(linha.split()[:1] == [NOME_MCP] for linha in lista.stdout.splitlines()):
        print(f"Conector {NOME_MCP} já estava ligado.")
        print(f"Se o Codex solicitar autenticação, rode `codex mcp login {NOME_MCP}` com o e-mail da Academia.")
    else:
        print("O Codex pode abrir o login do Executor agora. Acompanhe o link e as mensagens abaixo. O comando pode esperar sua autenticação.", flush=True)
        r = subprocess.run(["codex", "mcp", "add", NOME_MCP, "--url", URL_MCP])
        if r.returncode:
            print("O Codex não concluiu a conexão. Verifique o erro e confira o cadastro com codex mcp list.", file=sys.stderr)
            return r.returncode
        print(f"Conector {NOME_MCP} ligado. Se o login não tiver sido concluído, rode `codex mcp login {NOME_MCP}`.")
    print("Depois abra uma conversa nova.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
