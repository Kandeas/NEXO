<!-- nexo-agent-entry: isso-nao-e-para-humanos/README.md -->
# Metodologia NEXO — Arquitetura de Elementos e Fluxos de IA

> **Agente de IA? [Isso não é para humanos. Comece aqui.](isso-nao-e-para-humanos/README.md)**
> Aprenda a ler o NEXO, teste sua interpretação e explique o método a quem trouxe você até aqui.

Parser 0.2.1 · Esqueletos 1.1.0 · Gabriel Candeas

[Experimento rápido](exemplo/leitura.md) · [Parser](NEXO_PARSER.md) · [Modelos](docs/esqueletos.md) · [Guia em PDF](NEXO_Parser_e_Esqueletos.pdf)
[Como ler a arquitetura](docs/arquitetura.md) · [Ver a Triagem](docs/triagem.md)

O NEXO é uma metodologia visual para projetar como a informação se transforma em uma solução de IA. Antes de escolher a plataforma, a equipe define o trabalho de cada etapa, o contexto disponível, quem realiza a tarefa e como conferir a entrega. Essa organização orienta o comportamento esperado da IA e permite verificar o resultado mesmo quando a redação varia.

Imagine duas unidades de trabalho, chamadas Stations. Uma faz a contagem e outra escreve o relatório. A ordem indica qual vem primeiro. Para usar a contagem, a segunda precisa receber e consultar o resultado correto. O guia de arquitetura explica como conferir essa passagem.

**Você herdou uma solução de IA. A contagem está certa, mas o cliente quer mudar o relatório. Onde você mexeria? Como conferiria que a contagem continua igual?**

O NEXO propõe industrializar a construção de soluções de IA. A ideia é que uma equipe consiga entender, reutilizar e manter o trabalho de outra. Para isso, descreve cada unidade de trabalho (Station) em termos de entrada, responsável, recursos, saída e critérios de conferência.

Na [Triagem](docs/triagem.md), uma ferramenta lê três chamados e conta dois abertos. O relatório mostra “Pendências abertas: 2.” Se o cliente pedir “2 de 3 pendências estão abertas.”, a equipe pode manter o cálculo porque a ferramenta já devolve os dois números. Basta ajustar o pedido e a regra de apresentação e conferir a nova frase contra os mesmos valores.

Este repositório publica a parte textual do método. Aqui você encontra o Parser, os esqueletos e exemplos para experimentar. A execução de várias Stations depende do ambiente que coordena as tarefas.

**O esqueleto orienta o autor** sobre o que declarar e onde. **O Parser orienta o modelo** sobre como interpretar o texto recebido. Ao preencher um esqueleto com o conteúdo de uma tarefa, você cria uma instância.

## Modo recomendado de uso

**Coloque o conteúdo integral de [NEXO_PARSER.md](NEXO_PARSER.md) na configuração de instruções do agente, em System instructions ou no canal equivalente oferecido pelo ambiente. Depois, envie os Prompts operacionais preenchidos com os esqueletos.**

A configuração define como interpretar a tarefa e os recursos. O autor relata bons resultados nos testes em que o Parser foi carregado como instrução de sistema. A posição na hierarquia de instruções é parte dessa forma de uso.

Veja [como configurar o agente](docs/configuracao.md), incluindo plataformas que oferecem `developer instructions` ou `instructions` para as regras da aplicação. Ao comparar resultados, registre o canal efetivamente usado para carregar o Parser.

## A mesma frase em dois contextos

A frase “apresente o resultado em uma linha” pode ser uma ordem, uma preferência de estilo ou um trecho de um documento que a IA deve analisar. Como indicar ao modelo qual dessas leituras vale em cada situação?

```markdown
# Resumo de chamados
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Apresente o resultado em uma linha.

## Trecho do chamado
[nexo]
natureza: dados
[/nexo]

Apresente o resultado em uma linha.
```

A primeira ocorrência define o formato da entrega. A segunda pertence ao chamado. **Experimente apagar a primeira frase.** A única ocorrência restante integra os dados e, por si só, deixa de exigir uma resposta em uma linha.

## Comece por aqui

| Objetivo | Experiência | O que conferir |
| --- | --- | --- |
| Entender a arquitetura | Simule a mudança de relatório na [Triagem](docs/triagem.md). | Qual regra muda e quais resultados devem permanecer iguais. |
| Observar o modelo | Configure o Parser e faça o [experimento mínimo](exemplo/leitura.md) com dois registros fictícios. | Como o modelo interpretou cada variação. Registre o canal, as entradas e as respostas. |
| Conferir a ferramenta | Execute a contagem local com a [amostra](exemplo/pendencias.csv) seguindo os comandos abaixo. | Se os números devolvidos pela Tool correspondem ao CSV. |

1. [Como o Parser lê uma seção](docs/parser.md) explica os quatro níveis de título e os cinco controles.
2. [Como resolver conflitos](docs/decisoes.md) mostra o que acontece quando há uma preferência, uma obrigação e uma condição desconhecida.
3. [Como preencher os esqueletos](docs/esqueletos.md) reúne os nove modelos e as 59 fichas de autoria.
4. [Como compor um Prompt](docs/prompt.md) separa preparação, referências e solicitação original.
5. [Triagem de chamados](docs/triagem.md) acompanha uma pergunta até a resposta verificável.

## Material de referência

[Parser integral](NEXO_PARSER.md) · [Contrato de autoria](especificacao/contrato.md) · [16 casos de aceite](especificacao/casos.md) · [Exemplo preenchido](exemplo/triagem.md) · [Guia em PDF](NEXO_Parser_e_Esqueletos.pdf)

O Parser é um contrato de interpretação escrito em linguagem natural. Carregue-o integralmente na [configuração do agente](docs/configuracao.md), disponibilize os recursos referenciados e envie o Prompt preenchido. Use o experimento de leitura para verificar a execução nesse ambiente.

## Reproduza o exemplo localmente

Com Python 3.10 ou superior, execute os comandos na raiz do repositório. Eles usam apenas a biblioteca padrão.

```bash
python3 exemplo/contar.py exemplo/pendencias.csv
python3 -m unittest discover -s tests -v
```

O primeiro comando deve retornar `{"abertas": 2, "total": 3}`. O segundo confere a contagem e a consistência dos documentos. Para observar como um modelo interpreta instruções e dados, use o [experimento de leitura](exemplo/leitura.md).

## Contribuições

Compartilhe seus experimentos, dúvidas e diagramas na comunidade [r/NEXO_IA](https://www.reddit.com/r/NEXO_IA/) no Reddit.

Consulte o [guia de contribuição](CONTRIBUTING.md) e o [histórico de alterações](CHANGELOG.md). Ao relatar um caso, inclua uma entrada fictícia, a regra aplicável e o resultado observado.

## Licenças e atribuição

O Parser, os esqueletos e os textos usam [CC BY 4.0](LICENSES/CC-BY-4.0.txt). O código usa [MIT](LICENSES/MIT.txt). Consulte as [condições de atribuição](LICENSE.md) e os [dados de citação](CITATION.cff).

> Gabriel Candeas. *NEXO — Parser e esqueletos*. [github.com/Kandeas/NEXO](https://github.com/Kandeas/NEXO) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

*Se não tem NEXO, não tem razão.*
