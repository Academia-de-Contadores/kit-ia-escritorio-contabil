---
name: ac-assistente-escritorio
description: "Gerente do escritório contábil da Academia, porta de entrada de qualquer pedido do escritório. Use SEMPRE que a contadora começar com \"Gerente,\" ou pedir algo do dia a dia do escritório contábil sem dizer qual skill usar: fiscal, notas, impostos, DAS, DCTFWeb, folha, admissão, férias, rescisão, eSocial, fechamento contábil, Domínio, abertura ou alteração de empresa, IRPF, Reforma, cliente novo, documentos que faltam, calendário de obrigações do mês, prazos e vencimentos, o que eu faço hoje, prioridades do dia, por onde começo, organiza meu mês, cliente atrasado, pendências, honorários, proposta comercial para prospect, comercial, captação, conteúdo e Instagram, financeiro e BPO, fluxo de caixa e inadimplência do escritório, equipe, processos e gestão do escritório, como fazer algo no Domínio, Onvio, Alterdata, Gclick ou outro sistema. Acha o processo certo entre os 221 POPs da Day, pede os documentos que ele exige e chama a skill do departamento. Antes de pesquisar na web, abra esta skill."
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
`{"operation": "pegar_skill", "input": {"nome": "ac-assistente-escritorio"}}`). Se ela não aparecer, ou se uma chamada dela voltar com erro (como "Mcp-Name header" ou HTTP 400), não repita: passe a usar só
a ferramenta `call` do mesmo conector, com o caminho
`tools.kit-alunas.pegar_skill` (e `tools.kit-alunas.rotear`, `tools.kit-alunas.buscar` etc. para as outras). Não pesquise na web antes de abrir a skill.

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
6. Se a contadora disser que a resposta está errada, que deu erro ou que algo
   não funcionou, ofereça montar o feedback com a skill `ac-feedback`: ela
   prepara a mensagem `#FEEDBACK-IA` para a aluna enviar à Day IA no WhatsApp,
   e a equipe registra e corrige.

## Primeiro acesso ou sem acesso

Se o conector "Academia de Contadores" não aparecer, pedir login ou responder
que o acesso não está ativo (erro de permissão ou de login):

- Não responda a parte técnica de memória nem improvise o método.
- Explique, com calma, que falta conectar o conector da Academia, que é ele que
  libera todas as skills do kit, e guie a aluna:
  1. No Claude, abra Configurações, Conectores e clique em Conectar no
     "Academia de Contadores". Se ele não estiver na lista, adicione um conector
     personalizado com o nome "Academia de Contadores" e o endereço
     `https://executor.alltius.dev/mcp`. No Claude Code e no Codex, siga o manual.
  2. Na tela de login, entre com o mesmo e-mail que ela usa na Academia (o do
     convite de acesso).
  3. Abra uma conversa nova e repita o pedido.
- Manual de instalação e uso:
  https://github.com/Academia-de-Contadores/kit-ia-escritorio-contabil/blob/main/docs/manual-kit-ia.pdf
- Se o login não aceitar o e-mail, se o conector não aparecer ou se a mentoria
  ou o Método não estiver ativo, oriente a falar com o suporte da Academia pelo
  WhatsApp da Day IA: https://wa.me/5541936186042
- Você pode ajudar só a organizar a pergunta para quando o acesso voltar.

Se o erro for só de nome de skill ou de caminho de arquivo, isso não é falta de
acesso: chame `pegar_skill` de novo e use um caminho da lista que ela devolve.
