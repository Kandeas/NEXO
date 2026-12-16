# Configure o agente antes de enviar a tarefa

**Carregue o conteúdo integral de [NEXO_PARSER.md](../NEXO_PARSER.md) na configuração de instruções do agente. Use o campo System instructions quando essa for a interface oferecida pela plataforma. Depois, envie o Prompt operacional como mensagem do usuário.**

Esse é o modo recomendado de uso do NEXO. A configuração estabelece como interpretar os textos. O Prompt preenchido com os esqueletos apresenta o trabalho concreto e os recursos necessários para realizá-lo.

## Por que a posição do Parser importa?

Quando o ambiente fornece o Parser em um canal de configuração com autoridade sobre as solicitações do usuário, suas regras orientam a interpretação dessas solicitações. O modelo recebe primeiro o contrato que define como ler os escopos, reconhecer as naturezas, combinar as condições e resolver os conflitos.

O autor do NEXO relata bons resultados nos testes em que carregou o Parser como configuração de sistema. Essa observação orienta a recomendação de uso. Para reproduzir o resultado em outro ambiente, registre o modelo, o canal efetivamente usado, os recursos fornecidos e as respostas observadas.

## Como configurar

1. Abra o [Parser integral](../NEXO_PARSER.md) em texto bruto e copie todo o conteúdo.
2. Abra a configuração de instruções do agente na plataforma em uso. Carregue o texto no campo System instructions ou no mecanismo documentado de instruções da aplicação.
3. Salve a configuração e confira como o ambiente a inclui nas execuções. Em uma integração por API, mantenha o Parser no canal de configuração em cada chamada que dependa dele.
4. Disponibilize os recursos referenciados pelo Prompt, incluindo a definição do Agente, sua Memory, as Skills pertinentes e os dados necessários.
5. Envie o Prompt operacional como entrada do usuário e confira a entrega pelos critérios da tarefa.

Se o campo tiver limite de tamanho, confirme que o Parser inteiro foi incluído. Em uma integração própria, a aplicação pode ler o arquivo e inserir seu conteúdo no canal de configuração antes de enviar a solicitação.

## Escolha o canal real da plataforma

| Ambiente | Onde colocar o Parser | Onde colocar a tarefa |
| --- | --- | --- |
| Interface que oferece System instructions | Conteúdo integral no campo de configuração do agente. | Prompt preenchido na entrada do usuário. |
| Integração que oferece mensagens de sistema | Mensagem com papel `system`, conforme o contrato do provedor. | Mensagem com papel `user`. |
| OpenAI Responses API | Campo `instructions` ou mensagem `developer`, conforme a integração documentada. | Prompt operacional em `input` como solicitação do usuário. |
| Ambiente que oferece Developer instructions | Conteúdo integral no mecanismo de configuração indicado pelo ambiente. | Solicitação operacional pelo mecanismo de entrada do usuário. |

Os nomes dos canais variam entre produtos. A autoridade vem do papel efetivamente atribuído pela plataforma. Escrever “SYSTEM” no início de uma mensagem de usuário conserva o papel dessa mensagem.

Na OpenAI Responses API, a [documentação de geração de texto](https://developers.openai.com/api/docs/guides/text#message-roles-and-instruction-following) descreve a prioridade de `instructions` sobre as mensagens de usuário e o uso de mensagens `developer` para regras da aplicação.

## Confira o que sua experiência está medindo

| Situação | O que foi fornecido ao modelo |
| --- | --- |
| Você pediu uma explicação do GitHub. | Documentação para conhecer e descrever o projeto. |
| Você enviou o Parser numa mensagem comum. | Conteúdo no canal do usuário, com a autoridade que esse canal possui. |
| Você carregou o Parser nas instruções do agente e enviou um Prompt depois. | Configuração de interpretação e solicitação operacional em seus respectivos papéis. |

Para experimentar a configuração recomendada, use o [teste mínimo de leitura](../exemplo/leitura.md). Compare a resposta esperada com a observada. Se repetir a experiência em diferentes condições, registre onde o Parser foi colocado. Isso permite avaliar o efeito da configuração.

[Início](../README.md) · [Como o Parser interpreta as seções](parser.md) · [Modelos para o Prompt](esqueletos.md)
