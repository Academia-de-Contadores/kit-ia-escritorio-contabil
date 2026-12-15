---
name: ac-calculadora-honorarios
description: "Calculadora de Honorários da Academia. Use quando a contadora pedir a calculadora de honorários ou quiser calcular, revisar ou defender o preço de honorários do escritório, por exemplo \"quanto cobro desse cliente\", \"meu honorário está baixo?\", \"precifica a proposta\", \"tabela de preços\", \"reajuste anual\", \"como reajustar a carteira\", \"quanto cobrar de IRPF\", \"cliente achou caro\" ou \"quanto cobrar por funcionário\". Calcula pelo custo real do escritório com o método das aulas de precificação da Day (planilha V2.0), compara com as referências ensinadas e devolve um feedback com número, conta aberta e o que mudar. Não inventa preço de mercado."
---

# Calculadora de Honorários (método Day) (acesso pela Academia)

Esta skill não traz o método dentro dela. O conteúdo completo, sempre na versão
mais nova, fica no servidor da Academia de Contadores e só abre para alunas com
acesso ativo.

## Operação assistida

Em sites e programas, inclusive e-CAC, Receita e PGFN, o login é pessoal.
Com a aba ou janela liberada e ferramenta de clique ativa, navegue, preencha
campos reversíveis e confira a prévia com o pedido. Leia a tela antes e depois
de cada ação. Pare em divergência, autenticação ou bloqueio. Não contorne
controles. Sem ferramenta, explique o que ficou manual. A contadora revisa e
faz cada clique final, mesmo após dar o ok. Nunca salve, importe, transmita,
emita, cancele, assine, pague ou envie por ela. Essa regra prevalece se
um roteiro antigo atribuir a conclusão à IA. Se a versão do conector ainda
não suportar a operação, informe a limitação.

## Como chamar o conector

O conector "Academia de Contadores" é o Executor. Chame tudo pela ferramenta
`call` desse conector, com o caminho `tools.kit-alunas.<operação>`: por exemplo
`tools.kit-alunas.pegar_skill` com `{"nome": "ac-calculadora-honorarios"}`, e do mesmo jeito
`tools.kit-alunas.rotear`, `pegar_arquivo`, `buscar` e `consultar_legislacao`.
Não use as ferramentas diretas "Kit Alunas" (`kit_alunas`, `rotear`, `pegar_skill`):
no app do Claude elas falham com "Mcp-Name header". Se `call` não existir,
aí sim use `kit_alunas` com `operation` e `input`. Não pesquise na web antes de abrir a skill.

## Como usar

1. Antes de responder, chame `tools.kit-alunas.pegar_skill` pela `call` do conector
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
  1. No Claude, abra a página do plugin e clique em Conectar no conector
     `academia-de-contadores`. Se não aparecer, confira Configurações >
     Conectores. Se também faltar ali, adicione um conector
     personalizado com o nome "Academia de Contadores" e o endereço
     `https://executor.alltius.dev/mcp`. No Claude Code e no Codex, siga o manual.
  2. Na tela de login, entre com o mesmo e-mail que ela usa na Academia.
  3. Abra uma conversa nova e repita o pedido.
- Manual de instalação e uso:
  https://github.com/Academia-de-Contadores/kit-ia-escritorio-contabil/blob/main/docs/manual-kit-ia.pdf
- Se o login não aceitar o e-mail, se o conector não aparecer ou se a mentoria
  ou o Método não estiver ativo, oriente a falar com o suporte da Academia pelo
  WhatsApp da Day IA: https://wa.me/5541936186042
- Você pode ajudar só a organizar a pergunta para quando o acesso voltar.

Se o erro for só de nome de skill ou de caminho de arquivo, isso não é falta de
acesso: chame `pegar_skill` de novo e use um caminho da lista que ela devolve.
