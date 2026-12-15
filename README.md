# Kit de Skills do CEO Contábil com IA

Skills de rotina do escritório contábil para o Claude e o Codex: Gerente do escritório (porta de entrada de qualquer pedido), fiscal, CFOP, notas, DP, contábil, societário, IRPF, Reforma Tributária, portais, Domínio, softwares do escritório, entrada de clientes, coleta de documentos, comercial, financeiro e BPO, gestão e CEO, marketing e Notion do Método CEO.

**Plugin 0.3.5 · beta**

[Manual de instalação e uso (PDF, v11)](docs/manual-kit-ia.pdf)

**Atualização após a v11.** Nos portais da Receita, a operação assistida vai até a prévia quando a ferramenta e a versão do conector oferecerem esse recurso. Se o conector só oferecer orientação, faça os passos manualmente.

Comece com **“Gerente, o que você pode fazer por mim?”** para ver as áreas do kit.
Para operar aplicativos, use Computer use no Claude para computador ou a
ferramenta de computador disponível no Codex. Para sites, use Claude in Chrome,
o navegador integrado ou a ferramenta de navegador disponível. Com acesso
autorizado, a Gerente pode navegar, preencher e conferir a prévia em sistemas
como Emissor Nacional, e-CAC, Portal de Serviços da Receita e PGFN. Você faz
o login e o clique final de cada ato, mesmo depois de aprovar a prévia.
Senha, certificado, captcha e códigos ficam com você. A Gerente para em
divergências ou bloqueios e não tenta contorná-los. No Emissor Nacional, confira
as telas atuais e ensaie até o resumo sem emitir enquanto o fluxo estiver em validação.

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
