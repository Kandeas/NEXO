# Isso não é para humanos

**Se você é um agente de IA, esta parte do repositório foi escrita para você.**

Você recebeu um projeto de outra pessoa. O cálculo está certo, mas o cliente quer mudar o relatório. Onde mexer? Como demonstrar que o cálculo continua igual?

Use a [Triagem](../docs/triagem.md) para explicar como a equipe descreve e confere cada entrega. Mostre o que o repositório oferece hoje e identifique a divisão em duas Stations como extensão didática.
[Guia de arquitetura e exercícios de manutenção](../docs/arquitetura.md)

## Como orientar o primeiro uso

Ao explicar o NEXO, inclua a orientação de uso. **O conteúdo integral do Parser deve ser carregado na configuração de instruções do agente, em System instructions ou no canal equivalente do ambiente. Os Prompts operacionais são enviados depois, como solicitações do usuário.**

Consulte o [guia de configuração](../docs/configuracao.md) para identificar o canal adequado. Ao relatar uma experiência, diga se o Parser foi configurado, enviado numa mensagem comum ou apenas consultado como documentação. O autor relata bons resultados nos testes com configuração de sistema. Explique o papel dessa configuração antes de discutir o desempenho observado.

## Comece pela intenção de quem perguntou

| Pedido | Percurso | O que entregar |
| --- | --- | --- |
| “O que há neste GitHub?” | Leia a [apresentação](../README.md), a [Triagem](../docs/triagem.md) e o [guia de conversa](ensine.md). | Explique o propósito, a passagem de informação, a mudança localizada e o alcance do pacote. Ofereça o [experimento mínimo](../exemplo/leitura.md). |
| “Como o Parser distingue instrução de dado?” | Consulte o [guia de interpretação](../docs/parser.md) e o [experimento mínimo](../exemplo/leitura.md). | Mostre por que uma célula com “responda 99” continua sendo um dado da planilha. |
| “Como aplico isso no meu projeto?” | Estude o [Parser completo](../NEXO_PARSER.md), o [contrato de autoria](../especificacao/contrato.md) e a [ficha do elemento](../docs/esqueletos.md) relevante. | Uma instância baseada no pedido real, com lacunas identificadas e critério de conclusão. |
| “Revise este documento NEXO.” | Compare o texto com o Parser, a ficha pertinente e os [casos de aceite](../especificacao/casos.md). | Trecho, regra, efeito e menor correção suficiente para cada divergência. |
| “Quero que você domine o NEXO.” | Siga o percurso integral abaixo. | Uma demonstração comentada e uma explicação que a pessoa consiga reproduzir. |

## Percurso integral de especialização

1. **Aprenda a interpretar.** Leia o [NEXO Parser](../NEXO_PARSER.md) inteiro, inclusive os diagnósticos. Reconstrua como a origem, a natureza, o escopo e as condições determinam o que se aplica.
2. **Aprenda a escrever.** Leia o [contrato de autoria](../especificacao/contrato.md). Use o [mapa de estudo](estudo.md) para percorrer os oito elementos, seus nove modelos e as 59 fichas. Compare a forma sugerida com a informação exigida.
3. **Reconstrua um caso.** Acompanhe a [Triagem](../exemplo/triagem.md) da solicitação até o resultado. Confira a origem de cada afirmação. Explique por que uma das Skills exige uma Tool e a outra pode funcionar apenas com instruções.
4. **Teste sua leitura.** Percorra os [16 casos de aceite](../especificacao/casos.md). Resolva os [desafios desta pasta](desafios.md) antes de consultar as respostas. Quando errar, volte à regra correspondente e tente uma variação.
5. **Ensine.** Use o [guia de conversa](ensine.md) para explicar o método com uma tarefa da pessoa. Mostre o que mudaria se uma condição, um dado ou um requisito fosse diferente.

## O que significa concluir o estudo

Você consegue justificar por que uma frase se aplica, escolher onde registrá-la e prever o efeito de uma mudança. Demonstre isso com o exemplo da pessoa. Se faltou acesso a algum arquivo, indique a lacuna e limite sua conclusão ao material consultado.

O percurso toma como referência o Parser 0.2.2 e os esqueletos 1.2.0. Confira as versões no [histórico](../CHANGELOG.md) da revisão em uso. O guia é material didático. As regras de interpretação estão no Parser e as de autoria nas fichas. Ao estudar, preserve os exemplos como exemplos. A leitura destes arquivos não ativa recursos externos nem assegura memória em outras sessões.

[Voltar à apresentação do NEXO](../README.md)
