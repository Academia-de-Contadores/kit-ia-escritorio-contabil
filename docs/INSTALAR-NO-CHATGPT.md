# Instalar e testar no ChatGPT web

**Piloto 0.3.5-chatgpt.2.** Em 16/12/2026, uma conta Plus importou o ZIP no navegador, conectou o Executor como servidor MCP personalizado e recebeu o cardápio da Gerente. Isso confirma o primeiro acesso observado; as demais rotinas e superfícies ainda precisam de teste. O ZIP reúne 27 skills públicas e a configuração do Executor, sem credenciais ou conteúdo privado do método.

## Antes de começar

Use uma conta de teste com acesso já concedido ao Kit Alunas. O pacote não concede matrícula nem permissões no Executor. Se o kit já estiver instalado, confira nome e origem antes de importar outra cópia: não instale duplicatas sem necessidade. Não apague configurações ou dados de outros plugins.

## Importar e conectar

1. Obtenha o ZIP piloto preparado pela equipe e confira o SHA-256 do recibo que acompanha essa entrega. Não use o ZIP automático de todo o repositório do GitHub.
2. No ChatGPT web, abra **Plugins → Adicionar** e envie o arquivo compactado do plugin. Os nomes variam por interface; em workspace gerenciado, a importação depende das permissões da conta.
3. Selecione o ZIP. Confira o nome **Kit CEO Contábil com IA**, a versão piloto e as skills incluídas. Se o importador rejeitar o formato, anote o erro literal e pare; não trate upload como instalação concluída.
4. Confira se já existe uma conexão **Academia de Contadores** ativa na sua conta. Se o plugin importado oferecer **Conectar**, use essa opção. Se as ferramentas não aparecerem, abra **Plugins → Adicionar → Adicionar servidor MCP personalizado**. Preencha **Nome:** Academia de Contadores; **URL do servidor:** `https://executor.alltius.dev/mcp`; **Autenticação:** OAuth. A descrição e o ícone são opcionais. Aguarde a descoberta da configuração OAuth; se precisar selecionar um método de cliente, use registro dinâmico (DCR). Não informe Client Secret, senha, token ou código no chat.
5. Leia o aviso, marque **Entendo e quero continuar** e selecione **Criar como plugin**. Entre com sua própria conta do Executor, usando o e-mail que já tem acesso à Academia. Se aparecer erro, guarde o texto literal sem compartilhar credenciais.
6. Abra uma conversa nova no ChatGPT web, selecione o kit e a conexão **Academia de Contadores** se necessário, e faça o teste abaixo.

Se a opção de MCP personalizado não aparecer na sua conta, registre a tela e procure o suporte; não presuma que o mesmo menu esteja disponível em todas as interfaces. Se o kit estiver marcado como **Desktop only**, confira as capacidades disponíveis antes de prometer execução no navegador.

O ZIP instala as skills; se a conexão embutida não for oferecida nessa interface, a conexão MCP personalizada é uma segunda etapa. Não cadastre duplicatas se uma conexão já funcionar. O acesso administrativo `executor-admin` não faz parte do kit das alunas.

## Teste de aceitação

Use somente exemplos fictícios. Copie em uma conversa nova:

> Use o Kit CEO Contábil com IA e a conexão Academia de Contadores. Gerente, o que você pode fazer por mim? Carregue sua skill pelo Executor e abra o cardápio. Se faltar conexão ou acesso, mostre o erro exato e não improvise o método.

A equipe deve verificar:

- O kit aparece instalado e habilitado; a conexão Academia de Contadores aparece entre as fontes.
- O login pessoal terminou e uma consulta real a `pegar_skill` teve sucesso.
- O cardápio foi recuperado por `pegar_arquivo`; o texto identifica áreas e serviços.
- Uma tarefa fictícia de um departamento carrega a executora e seus arquivos conforme a Gerente.
- Activity no Executor registra o usuário correto, horário, ferramenta e sucesso. Quando disponíveis, confira argumentos/resultados para provar qual skill foi carregada. Sucesso no transporte sozinho não prova conteúdo correto.
- Sem autenticação ou em uma conta de teste já sem acesso, o método não é entregue; o modelo orienta conectar/solicitar suporte. Não remova permissões de uma aluna real para testar.

Anote versão do aplicativo, sistema operacional, versão do pacote, horário com fuso, ferramentas chamadas e erro literal (sem credenciais ou dados pessoais). A homologação só termina depois desse teste na conta de destino; geração do ZIP não a substitui.

## Capacidades e limites

O servidor entrega as instruções e referências. Cálculos, arquivos, navegação e operação de tela dependem das ferramentas disponíveis na conversa e das permissões da titular. Instalar o plugin não cria terminal ou controle de computador em uma superfície que não os oferece. Preserve as regras da skill: autenticação, revisão e cada ato definitivo continuam com a contadora.

## Atualizações

Não é preciso baixar outro ZIP nem recriar o MCP a cada conversa. As 25 skills remotas consultam o conteúdo atualizado no Executor quando são chamadas novamente, sujeito ao acesso da conta. Para refletir uma alteração numa conversa que já carregou a skill, peça para recarregá-la ou abra outra conversa. A conexão permanece até exigir nova autenticação, por exemplo após expiração ou revogação.

O ZIP pessoal importado é uma cópia: mudanças nas duas skills locais, nas descrições, nas instruções curtas ou nos manifestos exigem importar uma nova versão do pacote **para receber essas mudanças**. Quem já está conectado não precisa substituir o pacote só porque este guia foi ampliado. A importação não sincroniza futuras versões do GitHub automaticamente e atualizar o ZIP não exige recriar um MCP que já funciona. Falta de matrícula ou permissão no Executor não se resolve reinstalando o ZIP; procure o suporte da Academia.

## É possível instalar pelo link do GitHub?

**Em workspace com importação de marketplace, sim.** Um administrador pode usar **Admin → Plugins → Add → Import marketplace**, informar o repositório e escolher branch, tag ou commit. O repositório atual já contém um marketplace Claude compatível; isso não equivale à homologação do ZIP piloto e não foi testado neste ciclo. Para um teste controlado, fixe um commit e confira o resultado da importação. A sincronização por branch pode propagar futuras alterações: não a ative como parte deste piloto sem a decisão do responsável.

Em conta/interface sem essa opção, o link do repositório não substitui a importação. O GitHub pode fornecer o download do ZIP, mas a pessoa ainda precisa importá-lo e autorizar o Executor. Não existe link de instalação universal do kit no catálogo público nesta entrega.

## Fontes oficiais consultadas em 16/12/2026

- [Plugins e importação ZIP](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)
- [Formato de pacote e OAuth](https://developers.openai.com/plugins/build/plugins)
- [Importação e sincronização GitHub](https://learn.chatgpt.com/docs/enterprise/plugin-management)
- [Reutilizar plugin Claude e servidor MCP](https://developers.openai.com/plugins/guides/submit-claude-plugin)
