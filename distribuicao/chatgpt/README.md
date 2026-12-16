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

## Distribuição automática

O [link permanente do plugin](https://github.com/Academia-de-Contadores/kit-ia-escritorio-contabil/releases/latest/download/kit-chatgpt.zip) acompanha a release marcada como Latest. Preserve o nome `kit-chatgpt.zip`. Deixe releases de outros produtos fora de Latest.

O workflow **Plugin ChatGPT** testa o pacote no PR. Depois da integração na main, compara os arquivos internos com a distribuição atual. Mudanças de compressão, alterações no manual externo e conteúdo remoto do Executor não geram outra release. O guia incluído no ZIP faz parte da comparação.

Quando há mudança, o workflow cria uma tag por commit, confere o SHA-256 do arquivo em rascunho e promove a release. Depois verifica o download público sem login. Se houver falha, consulte Actions e execute o workflow de novo na main. Ele reaproveita um rascunho do mesmo commit ou verifica o download se o pacote já estiver publicado. Uma falha na verificação pública após a promoção exige conferir Latest antes de divulgar. O processo não modifica o manifesto nem reinstala o plugin nas contas das alunas.
