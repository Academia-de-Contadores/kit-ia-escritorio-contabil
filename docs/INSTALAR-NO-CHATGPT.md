# Testar o kit no aplicativo ChatGPT

**Piloto 0.3.5-chatgpt.1 — importação e login no ChatGPT ainda precisam de teste real.** Esta distribuição não substitui o pacote Claude nem o instalador Codex. O ZIP reúne as mesmas 27 skills públicas e a configuração OAuth do Executor. Não contém credenciais nem o conteúdo privado do método.

## Antes de começar

Use uma conta de teste com acesso já concedido ao Kit Alunas. O pacote não concede matrícula nem permissões no Executor. Se o kit já estiver instalado, confira nome e origem antes de importar outra cópia: não instale duplicatas sem necessidade. Não apague configurações ou dados de outros plugins.

## Importar e conectar

1. Obtenha o ZIP piloto preparado pela equipe e confira o SHA-256 do recibo que acompanha essa entrega. Não use o ZIP automático de todo o repositório do GitHub.
2. No ChatGPT, abra **Plugins** e procure a opção para adicionar um arquivo ZIP (por exemplo, **Adicionar → Enviar arquivo compactado do plugin** ou **Add ZIP file**). Os nomes variam por interface. Se a opção não aparecer no aplicativo, confira Plugins no ChatGPT web; em workspace gerenciado, a importação depende das permissões da conta. Não cole comandos do instalador Codex no chat para substituir essa etapa.
3. Selecione o ZIP. Confira o nome **Kit CEO Contábil com IA**, a versão piloto e as skills incluídas. Se o importador rejeitar o formato, anote o erro literal e pare; não trate upload como instalação concluída.
4. Abra o plugin instalado e conclua a conexão **academia-de-contadores**, se solicitada. O destino é `https://executor.alltius.dev/mcp`. Faça o login pessoal com o e-mail que já tem acesso à Academia e conclua a autorização. Nunca envie senha, token ou código ao chat.
5. Abra uma conversa nova no aplicativo ChatGPT, selecione o plugin se necessário e faça o teste abaixo. Se o pacote aparecer como **Desktop only**, use-o no aplicativo; a importação pelo navegador não garante execução no navegador ou celular.

O pacote declara o MCP junto com as skills. Se as ferramentas não aparecerem, registre o estado da conexão e a versão do aplicativo antes de cadastrar um segundo servidor. Não é necessário criar `executor-admin`: esse acesso administrativo não faz parte do kit das alunas.

## Teste de aceitação

Use somente exemplos fictícios. Copie em uma conversa nova:

> Use o Kit CEO Contábil com IA instalado. Verifique se o conector Academia de Contadores está disponível e carregue a skill ac-assistente-escritorio pelo Executor. Depois abra o arquivo de cardápio indicado pela skill e me mostre o que a Gerente pode fazer. Informe a versão retornada e quais arquivos foram consultados. Se faltar conexão ou acesso, mostre o erro exato e não improvise o método.

A equipe deve verificar:

- O plugin aparece instalado e habilitado, com as 27 skills.
- O login pessoal terminou e uma consulta real a `pegar_skill` teve sucesso.
- O cardápio foi recuperado por `pegar_arquivo`; o texto identifica áreas e serviços.
- Uma tarefa fictícia de um departamento carrega a executora e seus arquivos conforme a Gerente.
- Activity no Executor registra o usuário correto, horário, ferramenta e sucesso. Quando disponíveis, confira argumentos/resultados para provar qual skill foi carregada. Sucesso no transporte sozinho não prova conteúdo correto.
- Sem autenticação ou em uma conta de teste já sem acesso, o método não é entregue; o modelo orienta conectar/solicitar suporte. Não remova permissões de uma aluna real para testar.

Anote versão do aplicativo, sistema operacional, versão do pacote, horário com fuso, ferramentas chamadas e erro literal (sem credenciais ou dados pessoais). A homologação só termina depois desse teste na conta de destino; geração do ZIP não a substitui.

## Capacidades e limites

O servidor entrega as instruções e referências. Cálculos, arquivos, navegação e operação de tela dependem das ferramentas disponíveis na conversa e das permissões da titular. Instalar o plugin não cria terminal ou controle de computador em uma superfície que não os oferece. Preserve as regras da skill: autenticação, revisão e cada ato definitivo continuam com a contadora.

## Atualizações

O ZIP pessoal importado é uma cópia e não recebe automaticamente novas versões do pacote. As 25 skills remotas continuam consultando o conteúdo do Executor, sujeito ao acesso da conta. Uma mudança nas descrições, nos arquivos locais ou na configuração de conexão exige atualização do pacote. Não reinstale só para obter conteúdo remoto atualizado.

## É possível instalar pelo link do GitHub?

**Em workspace com importação de marketplace, sim.** Um administrador pode usar **Admin → Plugins → Add → Import marketplace**, informar o repositório e escolher branch, tag ou commit. O repositório atual já contém um marketplace Claude compatível; isso não equivale à homologação do ZIP piloto e não foi testado neste ciclo. Para um teste controlado, fixe um commit e confira o resultado da importação. A sincronização por branch pode propagar futuras alterações: não a ative como parte deste piloto sem a decisão do responsável.

Em conta/interface sem essa opção, o link do repositório não substitui a importação. O GitHub pode fornecer o download do ZIP, mas a pessoa ainda precisa importá-lo e autorizar o Executor. Não existe link de instalação universal do kit no catálogo público nesta entrega.

## Fontes oficiais consultadas em 16/12/2026

- [Plugins e importação ZIP](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)
- [Formato de pacote e OAuth](https://developers.openai.com/plugins/build/plugins)
- [Importação e sincronização GitHub](https://learn.chatgpt.com/docs/enterprise/plugin-management)
- [Reutilizar plugin Claude e servidor MCP](https://developers.openai.com/plugins/guides/submit-claude-plugin)
