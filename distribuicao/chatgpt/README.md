# Pacote piloto para ChatGPT

Os manifestos desta pasta são modelos para a geração. A saída usa
`.codex-plugin/plugin.json`, `.mcp.json`, `skills/` e o ícone provisório.
A fonte das skills continua em `plugin/skills/`. O símbolo é ilustrativo e
não representa a identidade oficial da Academia.

O formato de compatibilidade OpenAI foi escolhido porque a extensão de
autenticação OAuth documentada pela OpenAI não consta do schema portátil
consultado. Em 16/12/2026, foi observado no ChatGPT web de uma conta Plus o
upload do ZIP, a criação separada do servidor MCP personalizado e o retorno
do cardápio da Gerente. As demais rotinas e outras contas não foram testadas.

Na raiz do repositório, com Python 3.10 ou superior:

```bash
python3 scripts/gerar_zip_chatgpt.py
```

A saída padrão fica em `dist/chatgpt/kit-chatgpt.zip`, com recibo
`kit-chatgpt.zip.json` contendo hashes e origens. Use `--output CAMINHO`
para escolher outro destino. O guia de instalação acompanha o ZIP. O arquivo
importado é uma cópia; o conteúdo das 25 skills remotas é buscado no Executor
na próxima consulta. Novos arquivos ou instruções do pacote exigem nova
importação para refletir essas mudanças, sem recriar um MCP que já funciona.
Não há publicação automática ou alteração das fontes.
