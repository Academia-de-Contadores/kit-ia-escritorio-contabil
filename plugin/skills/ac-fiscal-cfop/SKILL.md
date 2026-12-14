---
name: ac-fiscal-cfop
description: Use quando um cliente do escritório ou a equipe perguntar qual CFOP, CST ou CSOSN usar numa NF-e ou NFC-e, o que significa um desses códigos, ou por que a SEFAZ rejeitou a nota por CFOP, CST ou CSOSN (rejeições 327, 328, 382, 383, 386, 508, 590, 591, 600, 725, 731, 732, 733, 770). Faz as perguntas mínimas em linguagem simples, consulta a tabela oficial versionada e o cardápio aprovado do cliente, confere a combinação com as regras da SEFAZ e escala para o escritório o que foge do padrão. Não emite nota e não escolhe cClassTrib.
---

# Consulta de CFOP + CST/CSOSN (acesso pela Academia)

Esta skill não traz o método dentro dela. O conteúdo completo, sempre na versão
mais nova, fica no servidor da Academia de Contadores e só abre para alunas com
acesso ativo.

## Como chamar o conector

O conector "Academia de Contadores" é o Executor. Nele, as ferramentas desta skill
ficam dentro da ferramenta `kit_alunas`: chame `kit_alunas` com
`operation` igual a `pegar_skill`, `pegar_arquivo`, `buscar` ou
`consultar_legislacao` e os dados em `input` (por exemplo
`{"operation": "pegar_skill", "input": {"nome": "ac-fiscal-cfop"}}`). Se ela não aparecer,
use a ferramenta `call` do mesmo conector com o caminho
`tools.kit-alunas.pegar_skill`. Não pesquise na web antes de abrir a skill.

## Como usar

1. Antes de responder, chame a ferramenta `pegar_skill` do conector
   "Academia de Contadores" com `nome: "ac-fiscal-cfop"`. Ela devolve as instruções
   completas desta skill, a versão e a lista dos arquivos de apoio.
2. Siga essas instruções como se estivessem escritas aqui, inclusive os limites
   e as perguntas mínimas que elas pedem.
3. Quando as instruções apontarem um arquivo de apoio (por exemplo
   `references/...`, um modelo ou um script), peça esse arquivo com
   `pegar_arquivo` (skill e caminho). Arquivos grandes vêm em partes.
   Para achar um assunto em tabela, lei, POP ou modelo, use a ferramenta
   `buscar` do mesmo conector com a pergunta e `area: "fiscal"`.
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
