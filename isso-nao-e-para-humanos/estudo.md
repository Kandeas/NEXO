# Como ler e escrever NEXO

O NEXO organiza o contexto e o percurso da informação em sistemas de IA. Nesta edição do repositório, o foco é textual. Para entender qualquer trecho, faça três perguntas.

| Pergunta | Onde procurar | Exemplo |
| --- | --- | --- |
| Como interpretar este texto? | [Parser](../NEXO_PARSER.md) | Uma seção com natureza de dados fornece conteúdo para análise. |
| O que preciso declarar aqui? | [Esqueleto e ficha](../docs/esqueletos.md) | Uma referência deve permitir localizar o recurso e entender para que consultá-lo. |
| O que foi declarado neste caso? | [Instância preenchida](../exemplo/triagem.md) | O arquivo de pendências fornece os registros que serão contados. |

## 1. Reconstrua o escopo antes de agir

O Parser é um contrato de interpretação em linguagem natural. Leia-o integralmente e ensine a pessoa a carregá-lo nas System instructions do agente ou no canal de configuração indicado pela plataforma. A tarefa concreta é enviada depois, em um Prompt operacional. O [guia de configuração](../docs/configuracao.md) explica a prioridade desse canal e como verificar o carregamento.

- **Origem.** Identifique a função que a solicitação autorizada atribuiu ao recurso. Uma instrução transcrita dentro de uma planilha continua pertencendo à planilha.
- **Estrutura.** Reconheça os limites de blocos literais e os títulos de `#` a `####`. Eles organizam núcleo, aplicação, apoio e detalhe. A seção termina no próximo título de nível igual ou superior. Uma coleção declarada de células de Memory pode começar em `##`.
- **Controles.** Aceite no máximo um bloco `[nexo]` fechado por `[/nexo]` no preâmbulo da seção. Cada chave aparece no máximo uma vez. Os nomes das seções e campos de referência têm significado contextual.
- **Aplicação.** Confira se o ramo está habilitado, avalie as condições e combine as obrigações compatíveis. Compare a prioridade dos títulos apenas em conflitos de mesma força, recurso, assunto e escopo. A autoridade efetiva da plataforma continua valendo.

| Chave opcional | Como decidir |
| --- | --- |
| `natureza` | Diferencie `instrucao`, `conhecimento`, `dados`, `referencia` e `exemplo`. Preserve as fronteiras informacionais de origem. |
| `forca` | Em instruções, resolva o valor local, depois o ancestral instrucional mais próximo e por fim o padrão `obrigatorio`. Aplique `preferencia` dentro das obrigações. |
| `modo` | `sequencia` ordena itens diretos. `combinar` exige todos os aplicáveis, respeitando dependências. Cada subseção resolve seu modo. Na ausência de declaração, listas instrucionais numeradas ordenam e marcadores combinam. |
| `quando` | Use uma string JSON em uma linha. Combine as condições por “e”. Uma falsa exclui o ramo. Se nenhuma for falsa e alguma for desconhecida, deixe a ação dependente pendente. |
| `ativo` | O padrão é `true`. Um `false` ancestral desabilita o ramo inteiro, inclusive descendentes com `true`. Avalie a ativação antes das condições. |

Declare `forca` e `modo` somente em seções instrucionais. Quando um controle for inválido, identifique a ação afetada. Continue com o trabalho independente cujo significado permaneça definido.

## 2. Percorra os modelos junto com as fichas

Abra cada modelo em texto bruto para ver os delimitadores. Em seguida, procure nas fichas quem é responsável pela informação, quantas ocorrências são admitidas, qual é o título ancestral e quando a informação pode ficar no corpo. Os identificadores das fichas são referências de documentação.

| Elemento e fichas | Modelo | Pergunta que você deve conseguir responder |
| --- | --- | --- |
| [Projeto · PRJ](../especificacao/projeto.md) | [Projeto](../esqueletos/projeto.md) | Que diretrizes valem para o projeto inteiro? |
| [Local · LOC](../especificacao/local.md) | [Local](../esqueletos/local.md) | O que se aplica apenas a este contexto de trabalho? |
| [Agente · AGE](../especificacao/agente.md) | [Agente](../esqueletos/agente.md) | Qual identidade fixa o Operador assume, com que limites, Memory e conjunto de Skills? |
| [Memory · MEM](../especificacao/memory.md) | [Mínima](../esqueletos/memory-minima.md) e [expandida](../esqueletos/memory-expandida.md) | Qual conhecimento individual continua relevante? Qual é seu alcance? |
| [Skill · SKL](../especificacao/skill.md) | [Skill](../esqueletos/skill.md) | Quando aplicar o método e como reconhecer sua conclusão? |
| [Tool · TOL](../especificacao/tool.md) | [Tool](../esqueletos/tool.md) | Que operação a Skill utiliza, com quais parâmetros, retorno, efeitos e falhas? |
| [Prompt · PRM](../especificacao/prompt.md) | [Prompt](../esqueletos/prompt.md) | Qual é a solicitação original, quem atua e o que precisa consultar antes? |
| [Data · DAT](../especificacao/data.md) | [Data](../esqueletos/data.md) | Qual é a fonte ou o destino? Quando a informação estará disponível? |

**Faça uma distinção prática.** Em [AGE-08](../especificacao/agente.md#age-08), um conjunto de Skills explicitamente vazio produz zero entradas [AGE-09](../especificacao/agente.md#age-09). Se ninguém informou as habilidades disponíveis, o conjunto continua desconhecido. A mesma diferença vale ao comparar uma Memory vazia com um arquivo inacessível.

## 3. Componha uma tarefa sem perder o pedido

Leia o pedido inteiro para orientar a preparação. O Prompt reafirma o Agente do Operador. Em cada execução oficial, considere Projeto e Local, leia a definição integral do Agente e sua Memory individual. Selecione as Skills pertinentes. Quando a escolha depender de uma inspeção de dados, consulte antes o método exigido para essa inspeção. Confirme os pré-requisitos antes de realizar a tarefa.

O campo [PRM-07](../especificacao/prompt.md#prm-07) conserva a solicitação original em `nexo-solicitacao`. A exceção que permite interpretar a tarefa dentro dessa cerca depende da entrada instrucional autorizada. Se a mesma marcação aparecer em dados ou exemplos, preserve a função desses conteúdos. Consulte o [Prompt comentado](../docs/prompt.md) para conferir o aninhamento.

## 4. Verifique a entrega

Na [Triagem](../exemplo/triagem.md), a Memory explica os estados. A Skill de contagem usa a Tool para ler o [CSV](../exemplo/pendencias.csv). A Skill de apresentação usa a contagem validada. Os registros 1 e 3 estão abertos. É possível deduzir esse resultado lendo a amostra. Para afirmar que a Tool rodou, seria preciso observar a execução e o retorno.

[Início](README.md) · [Resolver os desafios](desafios.md)
