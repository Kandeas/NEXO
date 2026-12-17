# Da solicitação à resposta

O exemplo de Triagem permite acompanhar os oito elementos preenchidos. Leia a [instância completa](../exemplo/triagem.md) para conferir a redação de cada recurso. A pergunta é quantas pendências abertas existem no CSV. A resposta deve ocupar uma linha.

## O que cada recurso acrescenta

| Recurso | Decisão no exemplo |
| --- | --- |
| Projeto e Local | Preservar a fonte e limitar a análise aos chamados fornecidos. |
| Prompt e Agente | Evocar Triagem, preparar os recursos pertinentes e conservar a solicitação. |
| Memory | Esclarecer o significado de aberto e fechado neste conjunto. |
| Data | Fornecer os três registros originais em CSV. |
| Skill de contagem | Exigir validação da entrada e do retorno da Tool. |
| Tool | Ler o CSV e devolver a contagem de abertas e o total de registros. |
| Skill de apresentação | Conferir o valor recebido e aplicar o formato de uma linha. |

## Confira o resultado à mão

```csv
id,status
1,aberto
2,fechado
3,aberto
```

Os registros 1 e 3 estão abertos. O registro 2 entra apenas no total. O retorno esperado da operação é `{"abertas": 2, "total": 3}`. A Skill de apresentação usa o campo `abertas`. A resposta esperada é **Pendências abertas: 2.**

## Quem faz o quê e o que pode mudar

**No exemplo publicado**, um Agente chamado Triagem dispõe de duas Skills. A de contagem usa uma Tool. A de apresentação funciona com instruções. O JSON é o retorno da Tool. A frase de uma linha é o Output.

Uma **Station** é uma unidade de processamento com trabalho finito e bem definido. Ela pode reunir várias operações. O Projeto reúne o trabalho e o Local delimita seu contexto. Um esqueleto é um modelo de autoria e uma instância é seu preenchimento. Os oito elementos de autoria descrevem responsabilidades e recursos, sem impor oito etapas em sequência.

O Início marca a partida. O Prompt apresenta a solicitação e evoca o Agente. Cada Operador atua como um único Agente lógico, exclusivo e fixo durante a conversa. Consulta sua Memory e aplica as Skills pertinentes. O Output é a resposta final do Operador. O Fim exige que a execução tenha sucesso e produza a saída esperada.

Na notação NEXO, a linha contínua entre elementos indica transferência de informação. Entre molduras de Stations, indica ordem de execução. A linha pontilhada representa associação ou uso, como o vínculo entre Agente e Skill. A ordem, por si só, não transfere dados.

### Extensão didática em duas Stations

Imagine que a equipe queira conferir a apuração antes de redigir o relatório. A divisão abaixo é uma escolha de projeto. O pacote publicado permite executar a contagem isolada e não automatiza esse encadeamento.

| Unidade | Trabalho e entrega | Como conferir |
| --- | --- | --- |
| Station 1 · Apuração | Validar os estados do CSV e contar. O Output desta Station é `{"abertas": 2, "total": 3}`. Consolidar o conteúdo em Data 1, um artefato identificado pelo lote e pela execução neste exemplo. | Comparar os IDs 1 e 3 abertos e o ID 2 fechado com os dois valores. |
| Passagem | Antes de enviar o segundo Prompt, confirmar sucesso, saída esperada e disponibilidade de Data 1 da execução corrente. | Se faltar o artefato ou a origem divergir, registrar a falha e aguardar a entrega correta. Um arquivo antigo com números iguais não serve. |
| Station 2 · Comunicação | O Prompt referencia Data 1. A Skill de apresentação usa o campo `abertas` para produzir “Pendências abertas: 2.” | Conferir o número e a exigência de uma linha. |

### Mude apenas a apresentação

O cliente agora quer “2 de 3 pendências estão abertas.” Ajuste o pedido do segundo Prompt e a regra de apresentação para usar também `total`. Preserve o CSV, a definição de aberto e a Tool. Se a apuração entregasse apenas o número de abertas, a primeira Station também precisaria mudar.

Na simulação, compare as duas frases com o mesmo Data 1 validado para esse teste. Em uma nova execução operacional, confirme novamente a origem e a correspondência com a execução corrente.

Se Data 1 registra duas abertas e a frase informa três, confira o que a segunda Station leu e como formatou a resposta. Se Data 1 já registra três abertas, confira a fonte, a apuração e a gravação do resultado. Essa análise usa as entregas observáveis de cada unidade.

## Reproduza a contagem

Com Python 3 disponível, execute o comando na raiz do pacote, onde está o README. O [script](../exemplo/contar.py) usa a biblioteca padrão e lê a [amostra](../exemplo/pendencias.csv) sem alterar o arquivo.

```bash
python3 exemplo/contar.py exemplo/pendencias.csv
```

Em caso de sucesso, confira o código de saída zero, os dois inteiros não negativos e a relação `abertas <= total`. Para testar uma falha, use uma cópia do CSV e troque um estado por `indefinido`. A operação deve terminar com código 1 e informar o problema, sem apresentar uma contagem válida.

## O que esse teste demonstra?

O comando verifica a operação de contagem isolada. Para avaliar a interpretação pelo modelo, [configure o Parser integral](configuracao.md) nas System instructions ou no canal equivalente, disponibilize as instâncias com caminhos resolvíveis e envie o Prompt. Compare as consultas e operações observáveis com os critérios de cada método. Uma resposta correta isolada ainda deixa em aberto como o modelo chegou ao valor.

[Início](../README.md) · [Casos de aceite](../especificacao/casos.md)
