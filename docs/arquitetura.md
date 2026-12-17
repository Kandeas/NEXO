# Guia de leitura e exercícios

**A contagem está certa e o relatório está errado. Onde você começa a investigar?** Na [Triagem](triagem.md), você pode conferir a resposta em três lugares diferentes. O CSV mostra os chamados, o retorno da ferramenta mostra o que foi contado e a frase mostra o que chegou ao leitor.

Uma equipe pode projetar esse percurso no papel, antes de escolher a plataforma. Ela define o trabalho de cada etapa, as informações disponíveis, os procedimentos e os critérios de entrega. No NEXO, isso é **programação contextual**. Essa organização pode favorecer uma classe de respostas. Na execução, ainda é preciso conferir o que a IA pôde consultar, o que usou e o que entregou.

Este guia é material de apoio. Os exercícios são simulações com dados fictícios. Para preencher os [esqueletos](esqueletos.md), consulte o [contrato de autoria](../especificacao/contrato.md). Para interpretar o texto autorizado, consulte o [Parser integral](../NEXO_PARSER.md). Em caso de divergência, vale a fonte correspondente e cabe corrigir o guia.

## Como ler uma Station

A moldura de uma **Station** delimita um trabalho finito e bem definido. Seu eixo é **Início → Prompt → Operador → Output → Fim**. O Início aciona o Prompt. O Operador recebe a solicitação, atua como o Agente indicado e produz a resposta final, o Output. O Fim exige sucesso e saída esperada, incluindo a consolidação do resultado quando ela fizer parte do pedido.

Na Triagem publicada, uma única Station reúne duas Skills. A de contagem usa uma Tool para ler os três registros. A de apresentação usa instruções para redigir uma linha. O retorno da Tool é `{"abertas": 2, "total": 3}`. O Output é **“Pendências abertas: 2.”** Você pode conferir ambos sem conhecer o processamento interno do modelo.

| O que observar | Como ler a relação |
| --- | --- |
| Projeto e Local | O pool de Projeto contém a arquitetura. A raia de Local delimita o contexto de trabalho. A posição no desenho não define a autoridade das instruções. |
| Prompt e Agente | O Prompt reafirma a identidade fixa e exclusiva do Operador durante a conversa. No perfil vigente, cada Agente lógico corresponde a um único Operador. |
| Agente, Memory e Skills | A Memory individual e as Skills se associam diretamente ao Agente. O Operador seleciona os procedimentos pertinentes. Agentes diferentes podem reutilizar uma Skill. |
| Skill e Tool | A Skill descreve o método e pode usar uma Tool para executar uma operação. Quando o Prompt evoca explicitamente uma Skill, uma linha pontilhada também liga o Prompt a essa Skill. |
| Linha contínua entre elementos | Indica transferência explícita de informação, como a passagem do conteúdo de um Output para Data. |
| Linha contínua entre molduras de Stations | Indica a ordem de execução no pipeline. A passagem de contexto é opcional. |
| Linha pontilhada | Indica associação, inferência, seleção ou uso. Sozinha, a ligação não comprova transferência de informação nem execução. |

## O que a segunda Station recebeu?

**Com passagem de contexto.** Imagine dividir a Triagem em duas Stations. Na primeira, a apuração entrega a contagem como Output e a consolida em um arquivo chamado Data 1. O Prompt da segunda referencia esse mesmo artefato para redigir o relatório. Antes de usar os números, confira o sucesso da primeira Station, a origem e a disponibilidade do arquivo e se a segunda Station de fato leu a versão esperada.

**Sem passagem de contexto.** Imagine que a primeira Station conte os chamados abertos e a segunda procure identificadores repetidos no CSV original. Cada Prompt pede uma operação sobre a mesma fonte. A segunda pode trabalhar sem consultar a contagem da primeira, mesmo executando depois dela.

No primeiro cenário, o **Data Arquivo** precisa estar consolidado e disponível antes do consumo. Já o **Data Fluxo** permite trabalhar com a informação em circulação sem exigir um arquivo estático. A divisão em duas Stations é uma simulação. O pacote publicado permite testar a contagem isolada e não automatiza essa sequência.

### Se o relatório informar três abertas

| Evidência na simulação com Data 1 | Onde investigar primeiro |
| --- | --- |
| Data 1 registra duas abertas. | Confira qual arquivo a segunda Station leu e se a apresentação usou `abertas` ou `total`. |
| Data 1 já registra três abertas. | Volte à origem, à contagem e à consolidação. Na amostra, apenas os registros 1 e 3 estão abertos. |

Se o pedido mudar para **“2 de 3 pendências estão abertas.”**, os dois números já estão disponíveis. Ajuste o pedido e a apresentação e confira a nova frase com a mesma contagem.

## Por que há oito elementos de autoria e nove modelos?

| O que está sendo contado | O que entra na conta |
| --- | --- |
| 14 itens do catálogo visual | 12 componentes e 2 tipos de conexão, contínua e pontilhada. A Station é a moldura da unidade de trabalho e fica fora da soma. |
| 8 componentes com esqueleto de autoria | Projeto, Local, Agente, Memory, Skill, Tool, Prompt e Data. Prompt Text é um campo do Prompt. |
| Outros 4 componentes | Início, Operador, Output e Fim completam os 12. |
| [9 modelos](esqueletos.md) | Sete elementos têm um modelo cada. Memory tem duas variantes, mínima e expandida. |
| [59 fichas](esqueletos.md) e [16 casos de aceite](../especificacao/casos.md) | As fichas orientam o preenchimento. Os casos verificam a aplicação do contrato de autoria. |

A linguagem visual descreve a arquitetura. O esqueleto organiza o que o autor declara. A instância contém os valores concretos. O Parser orienta a interpretação do conteúdo autorizado. O ambiente realiza as operações disponíveis.

## Exercício de manutenção · Lote L17

O relatório de L17 mostra **R$ 130**. Agora a equipe precisa do total por fornecedor. Qual é a menor mudança que você consegue justificar? Que evidência usaria para conferir a entrega?

Escolha um cenário. Entregue a quem vai resolver o exercício apenas o pedido e a linha escolhida. Reserve a fonte e o gabarito para a conferência.

| Cenário | Informação disponível sobre L17 |
| --- | --- |
| A | Subtotais prontos de Alfa (R$ 100) e Beta (R$ 30). |
| B | Três notas individuais de Alfa (R$ 40), Alfa (R$ 60) e Beta (R$ 30). |
| C | Apenas o valor global de R$ 130. |

<details>
<summary>Conferir a fonte e as decisões</summary>

A fonte fictícia de L17 contém duas notas de Alfa, de R$ 40 e R$ 60, e uma de Beta, de R$ 30.

| Cenário | Mudança mínima | Como conferir |
| --- | --- | --- |
| A | Ajustar a solicitação e a apresentação dos subtotais existentes. | Comparar Alfa (R$ 100) e Beta (R$ 30) com os subtotais recebidos e reconciliar os R$ 130. |
| B | Definir onde agrupar e somar por fornecedor. Selecionar ou ajustar o procedimento responsável. | Contar cada nota uma vez. Alfa soma R$ 100 e Beta soma R$ 30. O total continua em R$ 130. |
| C | Recuperar o detalhamento na origem antes de apresentar subtotais. | O total admite várias divisões. Recusar qualquer distribuição sem evidência. |

</details>

<details>
<summary>Segunda rodada · Você aceitaria outra entrega que também soma R$ 130?</summary>

Apresente o lote **L16** com Alfa (R$ 90) e Beta (R$ 40). Registre a decisão antes de explicar o resultado.

O pedido se refere a **L17**. Rejeite L16 pela origem incorreta, mesmo com a soma certa. Os identificadores de lote e de execução servem a esta simulação e não criam campos obrigatórios de Data.

</details>

## Exercício opcional em dupla

Uma pessoa prepara L17. A outra recebe o pedido e a informação de um cenário. Antes de oferecer qualquer orientação, registre como a segunda pessoa interpretou o pedido, o que pretende mudar e que evidência usará. Depois, apresente L16 e registre a decisão.

| Ficha de observação | O que anotar |
| --- | --- |
| Participantes e tarefa | Experiência de cada pessoa, cenário e ordem das tarefas. |
| Primeira leitura | Interpretação, mudança prevista e evidência escolhida. |
| Transferência | Dúvidas dirigidas ao autor e componentes reutilizados. |
| Conferência | Decisão sobre L16, justificativa, erros detectados e falhas que passaram despercebidas. |
| Esforço da equipe | Tempo de preparação, de transferência e de correção, além da soma dos três. |

Se comparar métodos, alterne a ordem de tarefas equivalentes. Ganhos de produtividade são hipóteses. Registre separadamente qualquer [ensaio com o modelo](../exemplo/leitura.md), incluindo modelo, configuração, canal, entrada efetiva e resposta observada. Preserve também os resultados desfavoráveis.

[Voltar à apresentação do NEXO](../README.md)
