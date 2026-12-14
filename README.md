# Kit de IA para escritório contábil · Academia de Contadores

Skills de rotina do escritório contábil (fiscal, CFOP, DP, contábil, societário, IRPF, Reforma Tributária, notas, portais, Domínio, entrada de clientes, coleta de documentos e gestão) para o Claude e o Codex.

As skills deste repositório são curtas. O método fica no servidor da Academia e chega por um conector com login, só para alunas ativas.

**Como instalar:** veja [INSTALL.md](INSTALL.md). No Claude Code, em um passo:

```
/plugin install kit-ia-escritorio-contabil --marketplace academia-de-contadores/kit-ia-escritorio-contabil
```

Conteúdo:
- `.claude-plugin/marketplace.json`: marketplace para o Claude.
- `plugin/`: o plugin (`.claude-plugin/plugin.json`, `.mcp.json` com o conector e `skills/`; cada skill tem `agents/openai.yaml` para o Codex).
- `instalar_codex.py`: instalador para o Codex (Python 3.9+, sem dependências).

Este repositório é gerado a partir da fonte interna da Academia. Não edite à mão.

© Academia de Contadores. Uso exclusivo de alunas ativas.
