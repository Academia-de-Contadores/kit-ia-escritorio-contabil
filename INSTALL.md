# Instalar o Kit de Skills do CEO Contábil com IA

O kit é para alunas ativas da Academia. As skills são curtas: a cada uso elas buscam o conteúdo atualizado no conector da Academia, que pede o seu login. Sem login de aluna ativa, as skills não funcionam.

Link do kit: https://github.com/Academia-de-Contadores/kit-ia-escritorio-contabil

Manual completo, com prints: [docs/manual-kit-ia.pdf](https://github.com/Academia-de-Contadores/kit-ia-escritorio-contabil/blob/main/docs/manual-kit-ia.pdf)

## Claude (app, Cowork e Claude Code)

Instale pelo app, para valer em todos os lugares da sua conta (chat, Cowork e Claude Code).

1. Abra **Personalizar** e depois **Plugins**.
2. Clique em **Adicionar marketplace** e cole o link do kit acima.
3. Na lista que aparece, clique em **Instalar** no plugin `kit-ia-escritorio-contabil`.
4. **Primeiro acesso:** na página do plugin, clique em **Conectar** no conector `academia-de-contadores` e entre com o mesmo e-mail que você usa na Academia. É esse conector que libera todas as skills. Se ele não aparecer, confira **Configurações > Conectores**. Se também faltar ali, adicione um conector personalizado com o nome "Academia de Contadores" e o endereço `https://executor.alltius.dev/mcp`.
5. Abra uma conversa nova e pergunte **“Gerente, o que você pode fazer por mim?”**.

Precisa de plano pago e da opção de execução de código ligada em Configurações.

Para operar um programa, ative o Computer use no app do Claude para computador
ou use a ferramenta de computador disponível no Codex. Para sites, use o
navegador integrado, Claude in Chrome ou a ferramenta de navegador disponível.
Com acesso autorizado, a Gerente pode navegar, preencher e conferir a prévia,
inclusive no e-CAC, Portal de Serviços da Receita e PGFN. Faça o login e o clique
final de cada ato você mesma, mesmo depois de aprovar a prévia. Senha,
certificado, captcha e códigos ficam com você. Se houver bloqueio ou divergência,
a Gerente para e pede sua orientação. Não tente contornar bloqueios.

Só no Claude Code (terminal), se preferir por comando:

```
/plugin marketplace add Academia-de-Contadores/kit-ia-escritorio-contabil
/plugin install kit-ia-escritorio-contabil@academia-de-contadores
```

Instalado assim, ele fica só naquele computador e não aparece no Cowork.

## Codex (CLI, app ou IDE)

Copie e cole no Codex:

```
Instale o Kit de Skills do CEO Contábil com IA:
1. Clone https://github.com/Academia-de-Contadores/kit-ia-escritorio-contabil numa pasta temporária.
2. Rode: python3 instalar_codex.py --pasta plugin  (dentro da pasta clonada)
3. Se ele avisar que já existe skill com o mesmo nome e conteúdo diferente, pare e me pergunte antes de usar --substituir.
4. Mostre o aviso e o link de login do Codex enquanto o comando aguarda.
```

O instalador pode abrir o navegador e esperar. Entre com o e-mail que usa na Academia.
Se a conexão foi cadastrada e o login ficou pendente, rode
`codex mcp login academia-de-contadores`. Depois abra uma conversa nova.

## Atualizar

O conteúdo das skills vem do servidor, então chega atualizado sem reinstalar. Quando houver plugin novo, o Claude mostra a atualização na lista de plugins. No Codex, rode o mesmo prompt de novo.

## Acesso

O acesso acompanha a sua matrícula. Se o login não aceitar o seu e-mail, se o conector não aparecer ou se ele disser que você não tem acesso, fale com o suporte da Academia pela Day IA no WhatsApp: https://wa.me/5541936186042

## Feedback

Se uma skill errar ou não funcionar, peça "Gerente, quero mandar um feedback". A skill `ac-feedback` monta a mensagem `#FEEDBACK-IA` com o que você pediu, o que aconteceu e o que esperava. Você envia para a Day IA no WhatsApp e a equipe registra e corrige.

## ChatGPT — ZIP piloto

Há uma distribuição de teste separada para o aplicativo ChatGPT, gerada das mesmas skills públicas. Consulte [Instalar e testar no ChatGPT](docs/INSTALAR-NO-CHATGPT.md) para importação, login e verificação. O piloto ainda depende de homologação na conta de destino; não altera os caminhos Claude e Codex acima.

Para a equipe preparar o arquivo, consulte [a embalagem ChatGPT](distribuicao/chatgpt/README.md). Importar um ZIP pessoal cria uma cópia; não significa publicação no catálogo nem atualização automática do pacote.
