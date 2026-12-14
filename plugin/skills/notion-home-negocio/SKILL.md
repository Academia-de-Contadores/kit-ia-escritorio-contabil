---
name: notion-home-negocio
description: "Operar e gerir o Notion de um escritório contábil baseado no template Home do Negócio 2.0. Use só quando a contadora citar o Notion, o Home do Negócio ou o painel dela, para reconhecer a cópia e salvar o perfil dela, cadastrar cliente novo e onboarding, registrar dados de DP/Fiscal/Contábil/Legalização, criar e atualizar tarefas, guardar notas e atas, responder o que está pendente no painel do Notion, conferir entregas do time, revisar a semana e retomar em chat novo. Não executa serviços contábeis, transmissões, pagamentos nem envia mensagens."
---

# Operar e gerir o Home do Negócio 2.0 (acesso pela Academia)

Esta skill não traz o método dentro dela. O conteúdo completo, sempre na versão
mais nova, fica no servidor da Academia de Contadores e só abre para alunas com
acesso ativo.

## Como chamar o conector

O conector "Academia de Contadores" é o Executor. Nele, as ferramentas desta skill
ficam dentro da ferramenta `kit_alunas`: chame `kit_alunas` com
`operation` igual a `pegar_skill`, `pegar_arquivo`, `buscar` ou
`consultar_legislacao` e os dados em `input` (por exemplo
`{"operation": "pegar_skill", "input": {"nome": "notion-home-negocio"}}`). Se ela não aparecer,
use a ferramenta `call` do mesmo conector com o caminho
`tools.kit-alunas.pegar_skill`. Não pesquise na web antes de abrir a skill.

## Como usar

1. Antes de responder, chame a ferramenta `pegar_skill` do conector
   "Academia de Contadores" com `nome: "notion-home-negocio"`. Ela devolve as instruções
   completas desta skill, a versão e a lista dos arquivos de apoio.
2. Siga essas instruções como se estivessem escritas aqui, inclusive os limites
   e as perguntas mínimas que elas pedem.
3. Quando as instruções apontarem um arquivo de apoio (por exemplo
   `references/...`, um modelo ou um script), peça esse arquivo com
   `pegar_arquivo` (skill e caminho). Arquivos grandes vêm em partes.
   Para achar um assunto em tabela, lei, POP ou modelo, use a ferramenta
   `buscar` do mesmo conector com a pergunta e `area: "processos"`.
   Cite o que voltar (arquivo). Não invente o que não voltou. Se a busca
   avisar que veio da "busca por palavras", trate o resultado como pista e
   confira no arquivo com `pegar_arquivo`.
4. Se as instruções pedirem para rodar um script (por exemplo
   `python3 scripts/...`), pegue o script com `pegar_arquivo`, salve com o
   mesmo caminho na sua área de trabalho e rode ali.
5. Não envie nome, CPF, CNPJ ou dados de clientes nas chamadas: descreva o caso
   sem identificar ninguém.

## Sem acesso

Se o conector "Academia de Contadores" não estiver instalado, pedir login ou
responder que o acesso não está ativo (erro de permissão ou de login):

- Não responda a parte técnica de memória nem improvise o método.
- Diga, com calma: "O conteúdo desta skill fica no servidor da Academia de
  Contadores e o seu acesso não está ativo agora. Para continuar, confira se
  o conector da Academia está ligado em Configurações, Conectores, e se a sua
  mentoria ou o seu Método está ativo. Em caso de dúvida, fale com o suporte
  da Academia."
- Você pode ajudar só a organizar a pergunta para quando o acesso voltar.

Se o erro for só de nome de skill ou de caminho de arquivo, isso não é falta de
acesso: chame `pegar_skill` de novo e use um caminho da lista que ela devolve.
