---
name: ac-calculadora-honorarios
description: "Calculadora de Honorários da Academia. Use quando a contadora pedir a calculadora de honorários ou quiser calcular, revisar ou defender o preço de honorários do escritório, por exemplo \"quanto cobro desse cliente\", \"meu honorário está baixo?\", \"precifica a proposta\", \"tabela de preços\", \"reajuste anual\", \"como reajustar a carteira\", \"quanto cobrar de IRPF\", \"cliente achou caro\" ou \"quanto cobrar por funcionário\". Calcula pelo custo real do escritório com o método das aulas de precificação da Day (planilha V2.0), compara com as referências ensinadas e devolve um feedback com número, conta aberta e o que mudar. Não inventa preço de mercado."
---

# Calculadora de Honorários (método Day) (acesso pela Academia)

Esta skill não traz o método dentro dela. O conteúdo completo, sempre na versão
mais nova, fica no servidor da Academia de Contadores e só abre para alunas com
acesso ativo.

## Como chamar o conector

O conector "Academia de Contadores" é o Executor. Nele, as ferramentas desta skill
ficam dentro da ferramenta `kit_alunas`: chame `kit_alunas` com
`operation` igual a `pegar_skill`, `pegar_arquivo`, `buscar` ou
`consultar_legislacao` e os dados em `input` (por exemplo
`{"operation": "pegar_skill", "input": {"nome": "ac-calculadora-honorarios"}}`). Se ela não aparecer, ou se uma chamada dela voltar com erro (como "Mcp-Name header" ou HTTP 400), não repita: passe a usar só
a ferramenta `call` do mesmo conector, com o caminho
`tools.kit-alunas.pegar_skill` (e `tools.kit-alunas.rotear`, `tools.kit-alunas.buscar` etc. para as outras). Não pesquise na web antes de abrir a skill.

## Como usar

1. Antes de responder, chame a ferramenta `pegar_skill` do conector
   "Academia de Contadores" com `nome: "ac-calculadora-honorarios"`. Ela devolve as instruções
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
