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

## Reproduza a contagem

Com Python 3 disponível, execute o comando na raiz do pacote, onde está o README. O [script](../exemplo/contar.py) usa a biblioteca padrão e lê a [amostra](../exemplo/pendencias.csv) sem alterar o arquivo.

```bash
python3 exemplo/contar.py exemplo/pendencias.csv
```

Em caso de sucesso, confira o código de saída zero, os dois inteiros não negativos e a relação `abertas <= total`. Para testar uma falha, use uma cópia do CSV e troque um estado por `indefinido`. A operação deve terminar com código 1 e informar o problema, sem apresentar uma contagem válida.

## O que esse teste demonstra?

O comando verifica a operação de contagem isolada. Para avaliar a interpretação pelo modelo, forneça o Parser como instrução, disponibilize as instâncias com caminhos resolvíveis e envie o Prompt. Compare as consultas e operações observáveis com os critérios de cada método. Uma resposta correta isolada ainda deixa em aberto como o modelo chegou ao valor.

[Início](../README.md) · [Casos de aceite](../especificacao/casos.md)
