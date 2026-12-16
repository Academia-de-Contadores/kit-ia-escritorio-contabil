# Pacote piloto para ChatGPT

Os manifestos desta pasta são modelos para a geração. A saída usa
`.codex-plugin/plugin.json`, `.mcp.json`, `skills/` e o ícone provisório.
A fonte das skills continua em `plugin/skills/`. O símbolo é ilustrativo e
não representa a identidade oficial da Academia.

O formato de compatibilidade OpenAI foi escolhido porque a extensão de
autenticação OAuth documentada pela OpenAI não consta do schema portátil
consultado. A importação e a autorização no aplicativo ainda precisam ser
homologadas com a conta da titular.

Na raiz do repositório, com Python 3.10 ou superior:

```bash
python3 scripts/gerar_zip_chatgpt.py
```

A saída padrão fica em `dist/chatgpt/kit-chatgpt.zip`, com recibo
`kit-chatgpt.zip.json` contendo hashes e origens. Use `--output CAMINHO`
para escolher outro destino. O guia de instalação acompanha o ZIP. Não há
publicação automática ou alteração das fontes.
