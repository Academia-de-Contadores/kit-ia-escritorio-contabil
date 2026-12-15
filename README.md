# Kit de Skills do CEO Contábil com IA

Skills de rotina do escritório contábil para o Claude e o Codex: Gerente do escritório (porta de entrada de qualquer pedido), fiscal, CFOP, notas, DP, contábil, societário, IRPF, Reforma Tributária, portais, Domínio, softwares do escritório, entrada de clientes, coleta de documentos, comercial, financeiro e BPO, gestão e CEO, marketing e Notion do Método CEO.

**Plugin 0.3.5 · beta**

[Manual de instalação e uso (PDF, v11)](docs/manual-kit-ia.pdf)

Comece com **“Gerente, o que você pode fazer por mim?”** para ver as áreas do kit.
Para operar um aplicativo, use Computer use no Claude para computador. Para
uma aba web, use Claude in Chrome ou o navegador integrado com permissão de clique.
Você faz o login e confirma cada ato. No e-CAC e no Portal de Serviços da Receita,
você também faz todos os cliques. No Emissor Nacional, faça o ensaio até o resumo,
sem emitir, enquanto as telas novas estiverem em validação.

As skills deste repositório são curtas. O método fica no servidor da Academia e chega por um conector com login, só para alunas ativas.

**Como instalar:** veja [INSTALL.md](INSTALL.md). No Claude Code, rode os dois comandos em ordem.

```
/plugin marketplace add Academia-de-Contadores/kit-ia-escritorio-contabil
/plugin install kit-ia-escritorio-contabil@academia-de-contadores
```

Conteúdo:
- `.claude-plugin/marketplace.json`: marketplace para o Claude.
- `plugin/`: o plugin (`.claude-plugin/plugin.json`, `.mcp.json` com o conector e `skills/`; cada skill tem `agents/openai.yaml` para o Codex).
- `docs/manual-kit-ia.pdf`: manual de instalação e uso para a aluna.
- `instalar_codex.py`: instalador para o Codex (Python 3.9+, sem dependências).

**Primeiro acesso:** depois de instalar, conecte o conector "Academia de Contadores" e entre com o mesmo e-mail que você usa na Academia. É ele que libera todas as skills. Dificuldade? Fale com o suporte pela Day IA no WhatsApp: https://wa.me/5541936186042

**Achou erro?** Peça "Gerente, quero mandar um feedback". A skill `ac-feedback` monta a mensagem `#FEEDBACK-IA` para você enviar à Day IA.

Este repositório é gerado a partir da fonte interna da Academia. Não edite à mão.

© Academia de Contadores. Uso exclusivo de alunas ativas.
