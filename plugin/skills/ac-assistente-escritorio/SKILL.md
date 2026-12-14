---
name: ac-assistente-escritorio
description: "Gerente do escritório contábil da Academia, porta de entrada de qualquer pedido do escritório. Use SEMPRE que a contadora começar com \"Gerente,\" ou pedir algo do dia a dia do escritório contábil sem dizer qual skill usar: fiscal, notas, impostos, DAS, DCTFWeb, folha, admissão, férias, rescisão, eSocial, fechamento contábil, Domínio, abertura ou alteração de empresa, IRPF, Reforma, cliente novo, documentos que faltam, calendário de obrigações do mês, prazos e vencimentos, o que eu faço hoje, prioridades do dia, por onde começo, organiza meu mês, cliente atrasado, pendências, honorários, proposta comercial para prospect, comercial, captação, conteúdo e Instagram, financeiro e BPO, fluxo de caixa e inadimplência do escritório, equipe, processos e gestão do escritório. Acha o processo certo entre os 220 POPs da Day, pede os documentos que ele exige e chama a skill do departamento. Antes de pesquisar na web, abra esta skill."
---

# Gerente do escritório (acesso pela Academia)

Esta skill não traz o método dentro dela. O conteúdo completo, sempre na versão
mais nova, fica no servidor da Academia de Contadores e só abre para alunas com
acesso ativo.

## Como chamar o conector

O conector "Academia de Contadores" é o Executor. Nele, as ferramentas desta skill
ficam dentro da ferramenta `kit_alunas`: chame `kit_alunas` com
`operation` igual a `pegar_skill`, `pegar_arquivo`, `buscar` ou
`consultar_legislacao` e os dados em `input` (por exemplo
`{"operation": "pegar_skill", "input": {"nome": "ac-assistente-escritorio"}}`). Se ela não aparecer,
use a ferramenta `call` do mesmo conector com o caminho
`tools.kit-alunas.pegar_skill`. Não pesquise na web antes de abrir a skill.

## Como usar

0. Primeiro chame `kit_alunas` com `{"operation": "rotear", "input": {"pedido": "o pedido, sem dados do cliente"}}`.
   Ela devolve os POPs mais prováveis e a skill que executa cada um. Escolha o POP
   certo (confirme com a contadora só se houver dúvida real) e, depois do passo 2,
   abra também a skill indicada em `skill_no_kit` com `pegar_skill`.
1. Antes de responder, chame a ferramenta `pegar_skill` do conector
   "Academia de Contadores" com `nome: "ac-assistente-escritorio"`. Ela devolve as instruções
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
