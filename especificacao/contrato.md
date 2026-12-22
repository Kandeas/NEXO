# Esqueletos 1.2.0 — Contrato de autoria

[Índice](../README.md) · [Parser 0.2.2](../NEXO_PARSER.md) · [Exemplo](../exemplo/triagem.md) · [Casos de aceite](casos.md)

Esta seleção conserva os números das seções da especificação de origem. Cada documento da seção 5 reúne um modelo, seus critérios e as fichas correspondentes da seção 13. A seção 6 apresenta o caso Triagem. As regras de autoria descrevem como preencher os modelos. As menções a um editor indicam como representar os campos em uma interface.

[Projeto](projeto.md) · [Local](local.md) · [Agente](agente.md) · [Memory](memory.md) · [Skill](skill.md) · [Tool](tool.md) · [Prompt](prompt.md) · [Data](data.md)

## 1. Objeto, fundamento e alcance

### 1.1. Objeto da formalização

Um elemento NEXO tem uma responsabilidade arquitetural. Seu conteúdo textual deve expressar essa responsabilidade de maneira suficiente para orientar ou informar o Operador, conforme a natureza atribuída ao recurso. O esqueleto organiza esse conteúdo em componentes reconhecíveis; seu preenchimento declara a instância concreta.

Há quatro operações distintas: definir a responsabilidade do elemento; escolher os componentes necessários para expressá-la; organizar esses componentes conforme o Parser; e preencher o esqueleto com conteúdo real. Um título sem conteúdo ou um caminho ainda não resolvido não representa informação efetivamente disponível.

Os exemplos preenchidos são didáticos. Seus nomes, dados, comandos e caminhos não constituem um projeto existente nem comprovam comportamento de runtime.

### 1.4. Vocabulário técnico

| Termo | Significado neste documento |
|---|---|
| Elemento | Componente da arquitetura NEXO com responsabilidade própria |
| Componente textual | Parte semântica necessária ou complementar do conteúdo de um elemento |
| Esqueleto | Organização de componentes com posições de preenchimento |
| Instância preenchida | Conteúdo concreto produzido a partir do esqueleto |
| Recurso | Arquivo, operação ou outra unidade consultada ou utilizada |
| Pertencimento | Relação lógica que declara a quem o conhecimento ou a habilidade está associado |
| Mobilização | Consulta e aplicação de um recurso na realização da atividade |
| Materialização | Representação do conteúdo em arquivos ou recursos no perfil de tradução |

## 2. Inventário dos elementos com conteúdo próprio

### 2.1. Oito elementos de autoria

| Elemento | Pergunta que seu conteúdo responde | Natureza predominante |
|---|---|---|
| Projeto | Para que existe o sistema e quais diretrizes são compartilhadas? | Instrução, com contexto factual separado |
| Local | Quais particularidades se aplicam ao ambiente efetivo de trabalho? | Instrução, com descrição ambiental separada |
| Agente | Quem atua, com que responsabilidades, conhecimento e habilidades? | Instrução, com referências aos recursos do Agente |
| Memory | Que conhecimento persistente pertence ao Agente? | Conhecimento |
| Skill | Quando e como realizar uma atividade por um método reutilizável? | Instrução |
| Tool | Que operação pode ser executada e qual é seu contrato de utilização? | Contrato de uso e implementação em formato próprio |
| Prompt | Qual trabalho foi solicitado e qual Agente deve realizá-lo? | Instrução |
| Data | Qual informação é fornecida ou recebida e em que estado? | Dados |

A natureza predominante não elimina a classificação local. Um Projeto pode apresentar contexto como conhecimento; uma Skill pode conter exemplos; um contrato de Tool pode explicar efeitos como conhecimento. As seções fazem essa separação.

### 2.3. Informação necessária e componente complementar

Um componente essencial expressa informação necessária para caracterizar o elemento. Isso não obriga criar uma seção vazia quando a informação já está expressa no próprio conteúdo. Um componente complementar aparece quando contribui para interpretação, aplicação ou verificação daquela instância.

Uma Skill sem Tool pode ser inteiramente instrucional. Uma Memory pode começar vazia. Um Prompt pode não possuir Data de entrada. Esses casos devem ser representados conforme a arquitetura, sem inventar conteúdo apenas para completar o modelo.

## 3. Organização textual conforme o NEXO Parser

### 3.1. Função dos cabeçalhos

| Nível | Função | Aplicação típica no esqueleto |
|---|---|---|
| `#` | Núcleo, finalidade e determinações fundamentais | Missão do Agente; finalidade da Skill; solicitação de execução |
| `##` | Aplicação, componentes, requisitos e procedimentos | Responsabilidades; Memory do Agente; procedimento; entradas |
| `###` | Apoio e informação subordinada | Referência de Skill; referência de Memory; exemplo |
| `####` | Detalhamento particular do componente superior | Particularidade de um recurso ou exemplo subordinado |

Níveis consecutivos expressam a árvore de escopo. Uma seção termina no próximo cabeçalho de nível igual ou superior. A coleção de células de Memory é o caso previsto de registros pares que podem começar em nível 2, com o recurso declarado fornecendo seu ancestral comum.

O nível do cabeçalho não cria autoridade de plataforma. A prioridade contextual resolve conflitos comparáveis segundo o Parser; requisitos subordinados compatíveis continuam aplicáveis. Ao consultar outro recurso, seus cabeçalhos são interpretados na árvore local desse recurso, preservando sua finalidade e seu escopo de origem.

### 3.2. Bloco de controle

Um controle pertence ao preâmbulo da seção, imediatamente depois do cabeçalho e antes de seu conteúdo ordinário. O bloco é único e fechado. Cada chave aparece no máximo uma vez.

```markdown
## Procedimento condicionado
[nexo]
natureza: instrucao
forca: obrigatorio
modo: sequencia
quando: "a revisão exigida pela tarefa identificar divergências"
ativo: true
[/nexo]

1. Identifique os trechos afetados.
2. Corrija o que estiver no escopo autorizado.
3. Confira os trechos alterados.
```

| Propriedade | Valores admitidos | Papel |
|---|---|---|
| natureza | instrucao, conhecimento, dados, referencia, exemplo | Função atribuída ao conteúdo |
| forca | obrigatorio, preferencia | Exigibilidade da instrução |
| modo | sequencia, combinar | Relação entre os itens instrucionais diretos |
| quando | String JSON | Condição de aplicação do ramo |
| ativo | true, false | Ativação de configuração do ramo |

Todas são opcionais, conforme suas regras de herança e seus padrões. Campos como Arquivo, Proprietário, Finalidade e Leitura são conteúdo documental do corpo, não novas propriedades do controle. Força e modo explícitos são reservados a seções instrucionais.

### 3.3. Herança e fronteiras

A natureza segue a declaração local válida, a herança e a função delegada pela origem, preservando fronteiras informacionais. A força aplica-se às instruções e segue sua resolução prevista no Parser. O modo é local aos itens diretos: cada subseção resolve o próprio modo. Listas numeradas instrucionais indicam sequência por padrão; marcadores indicam combinação, salvo controle aplicável em contrário.

Condições locais e ancestrais acumulam-se por E. A desativação de um ancestral desativa o ramo; um descendente com ativo: true não o reativa. Uma condição desconhecida não equivale a falsa: a ação dependente permanece sujeita ao esclarecimento ou ao registro de pendência previsto no contrato.

Conteúdos recebidos como dados, conhecimento, referência ou exemplo preservam sua função informacional. Um comando ou controle reproduzido dentro deles não os promove por conta própria a instrução autorizada. Isso vale para células de Memory, documentos de entrada, exemplos e código literal.

### 3.4. Prioridade, força e ordem

| Dimensão | Pergunta respondida | Exemplo |
|---|---|---|
| Prioridade contextual | Como resolver instruções comparáveis em conflito? | Núcleo e detalhamento do mesmo recurso, assunto e escopo |
| Força | O conteúdo é uma obrigação ou uma preferência? | Preferência de estilo dentro dos requisitos de entrega |
| Ordem | Qual ação depende de qual preparação? | Ler a Memory antes de realizar a tarefa |

Uma obrigação de detalhamento continua exigível e prevalece sobre uma preferência incompatível de nível superior. A posição de um cabeçalho organiza a leitura; a execução é ordenada pelos passos, dependências e condições declarados. Entre recursos, a combinação considera a autoridade efetiva, a finalidade e as regras de delegação aplicáveis.

### 3.5. Referências e conteúdo literal

Em cada referência estruturada, escreva Recurso, Localização, Finalidade, Função e Leitura, nesta ordem. São campos do corpo, não chaves de [nexo]. A seção usa natureza: referencia. A função pertence à relação: o mesmo código pode ser dado para análise ou implementação para uso autorizado. Um caminho conhecido não equivale a conteúdo consultado; uma operação solicitada não equivale a resultado observado.

Blocos de código comuns são literais. O campo `nexo-solicitacao` é a exceção definida pelo Parser para preservar a solicitação original em uma entrada instrucional autorizada. Dentro deste documento e de outros exemplos, o identificador permanece parte do conteúdo representado. Ao compor um Prompt real, a cerca deve preservar integralmente o texto recebido e ter comprimento suficiente para não ser encerrada por seu conteúdo.

### 3.6. Preenchimento e contenção estrutural dos campos livres

Campos de síntese recebem texto autoral compatível com o nível estrutural da seção. Conteúdo externo preservado integralmente deve ser referenciado ou delimitado como literal, conforme sua finalidade. Ao inserir conteúdo literal, escolha cercas que não possam ser encerradas pelo próprio conteúdo. Não copie cabeçalhos ou controles de uma fonte para o corpo do esqueleto sem preservar sua fronteira informacional.

A descrição autoral de Data é distinta do conteúdo efetivo do recurso. CSV, JSON e outros formatos permanecem em seus recursos quando essa for a representação adequada. Nenhuma ficha auxiliar se torna obrigatória por essa orientação. Uma amostra que explique o formato é exemplo; dados reais fornecidos para processamento permanecem dados e são identificados como parte do conjunto efetivo.

Abaixo, um fragmento de Projeto conserva uma fonte com cabeçalho de nível 1 e uma cerca de código dentro de uma cerca literal maior. Abrangência continua subordinada ao núcleo Projeto e retoma sua natureza instrucional. O conteúdo da fonte permanece conhecimento literal, incluindo suas marcações internas.

`````markdown
# Projeto — Exemplo de contenção
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Realize as atividades no escopo deste projeto.

## Contexto geral
[nexo]
natureza: conhecimento
[/nexo]

````text
# Documento externo
## Detalhe da fonte
```text
Trecho de código ou marcação preservado da fonte.
```
````

## Abrangência
Aplique as diretrizes às atividades deste projeto.
`````

A mesma fronteira é preservada na amostra da ficha de Data. O título e a cerca de código da fonte ficam dentro do literal de quatro crases. Origem e destino continua subordinada a Data; a amostra não integra os registros efetivos a processar.

`````markdown
# Data — Descrição de um documento
[nexo]
natureza: dados
[/nexo]

Recurso documental usado como entrada de análise.

## Tipo do recurso
Arquivo.

## Conteúdo
Documento externo mantido em seu recurso de origem.

## Estrutura e formato
Markdown, com cabeçalhos e blocos de código próprios.

### Exemplo de registro
[nexo]
natureza: exemplo
[/nexo]

````text
# Documento externo
## Detalhe da fonte
```text
Trecho de código ou marcação preservado da fonte.
```
````

## Origem e destino
Localização — /projetos/exemplo/data/fonte.md
Papel — conteúdo informacional a analisar conforme a tarefa.
`````

Esses preenchimentos são demonstrações de contenção, não novos formatos obrigatórios. A cerca externa de cinco crases usada neste documento permite exibir o modelo com sua cerca interna de quatro crases e o conteúdo preservado de três crases.

## 4. Pertencimento, seleção e composição dos recursos

### 4.1. Decisão de pertencimento

O Agente declara sua Memory e seu conjunto de Skills. A Memory constitui seu conhecimento persistente. As Skills constituem seu cinto de utilidades. O Operador, atuando como esse Agente, seleciona as habilidades pertinentes à atividade, considerando suas responsabilidades, seus limites e as condições dos métodos.

O Prompt apresenta o trabalho e evoca o Agente. Uma associação ou referência adicional de Memory ou Skill no Prompt preserva o pertencimento ao Agente. A disponibilidade do conjunto de Skills não depende de repetir todo o inventário em cada Prompt.

### 4.2. Declaração lógica e organização física

| Declaração | Local do conteúdo no perfil Codex | Função |
|---|---|---|
| Identidade do Agente | `.nexo/agents/<agente>/AGENT.md` | Definição do papel e declaração de seus recursos |
| Memory declarada pelo Agente | `.nexo/agents/<agente>/MEMORY.md` | Conhecimento persistente individual |
| Skill declarada no conjunto do Agente | `.agents/skills/<skill>/SKILL.md` | Método reutilizável |
| Tool indicada pela Skill | Arquivo ou operação correspondente; scripts junto à Skill quando aplicável | Capacidade executável |
| Prompt que evoca o Agente | `.nexo/prompts/execucao/<nome>.md` | Solicitação e mobilização contextual |

Conter esses recursos no conteúdo do Agente significa declarar seu pertencimento e suas referências. Não exige copiar integralmente MEMORY.md ou SKILL.md para dentro de AGENT.md. Memory é individual do Agente; uma Skill reutilizável pode integrar o conjunto de habilidades de mais de um Agente. Tools continuam vinculadas às Skills responsáveis.

### 4.3. Seleção do cinto de utilidades

A entrada de cada Skill no Agente apresenta os cinco campos comuns da referência. A finalidade descreve a capacidade e oferece informação para reconhecer pertinência. O procedimento é consultado antes da ação que depende dele. As condições do método determinam sua aplicação concreta.

Uma solicitação explícita de Skill é considerada na realização da tarefa. A seleção por entendimento também permite mobilizar uma habilidade pertinente sem que o usuário tenha enumerado todos os métodos necessários. Uma Skill exigida e indisponível produz um impedimento a informar, não uma autorização para inventar capacidade ou ignorar o requisito.

O conjunto disponível não é uma lista de execução obrigatória. A mera presença de uma Skill de atualização de memória não autoriza atualização automática. A mobilização respeita a atividade, as condições do método e a política modelada para o recurso.

### 4.4. Preparação e realização

A execução oficial pressupõe leitura integral da definição do Agente e de sua Memory antes da tarefa. As Skills pertinentes são selecionadas a partir do conjunto declarado pelo Agente e têm seus procedimentos consultados antes das ações dependentes. Os dados necessários precisam estar disponíveis antes de seu consumo.

Se a própria inspeção depender de uma Skill, selecione e consulte essa habilidade para a finalidade de inspeção antes de realizá-la. A seleção pode ser progressiva: conhecimentos obtidos nas entradas podem tornar outros métodos pertinentes. Inspecionar para escolher o método é preparação, e não a execução antecipada da tarefa oficial.

Essa preparação é anterior à realização. O Prompt deixa a dependência explícita e preserva o comando original. Requisitos de formato, destino, revisão e conclusão presentes na solicitação permanecem aplicáveis; os métodos são fornecidos pelas Skills pertinentes quando previstos.

## 7. Regras de coerência e critérios de revisão

### 7.1. Invariantes de responsabilidade

| ID | Critério de coerência | Indício de desvio |
|---|---|---|
| E01 | Cada conteúdo corresponde à responsabilidade de seu elemento | Procedimento especializado repetido indiscriminadamente em Projeto e Agente |
| E02 | O Agente declara sua Memory e seu conjunto de Skills | Inventário disponível apenas no Prompt, sem declaração no Agente |
| E03 | Memory permanece conhecimento | Procedimento de atualização tratado como conteúdo obrigatório de toda célula |
| E04 | Skills são selecionadas conforme atividade e método | Execução automática de todo o conjunto disponível |
| E05 | Tools são utilizadas pelas Skills responsáveis | Disponibilização de Tool como habilidade direta do Agente, suprimindo o método |
| E06 | O Prompt preserva a solicitação original | Objetivos inventados pelo construtor ou comandos substituídos sem decisão |
| E07 | Referências preservam finalidade e extensão da leitura | Recurso de dados tratado como instrução por seus próprios marcadores |
| E08 | Leitura e seleção antecedem as ações dependentes | Execução da tarefa dentro do passo que deveria apenas prepará-la |
| E09 | Data preserva formato e natureza informacional | Controles NEXO inseridos em um CSV como se fossem linhas de dados |
| E10 | Critérios de conclusão são verificáveis e aplicáveis | Declaração de sucesso baseada somente na emissão de uma chamada |

Esses identificadores organizam a revisão deste documento. Não acrescentam propriedades ao Parser nem alteram os IDs das regras metodológicas presentes em outros documentos.

### 7.2. Critérios estruturais dos esqueletos

Os cabeçalhos respeitam a relação entre núcleo, aplicação, apoio e detalhamento. Os blocos de controle têm abertura, fechamento, chaves admitidas e posição válida. Força e modo explícitos são utilizados somente em seções instrucionais. Condições e ativação preservam o alcance de seus ramos. Referências e exemplos mantêm sua natureza.

Os recursos necessários têm localização e função compreensíveis. Posições `{{...}}` remanescentes são informação ausente, não conteúdo operacional. Metadados YAML e implementações executáveis conservam os formatos reconhecidos por seus consumidores. A organização textual não transforma uma convenção NEXO em carregamento automático nativo.

### 7.3. Tratamento de ausências e incertezas

| Situação | Consequência para a atividade dependente |
|---|---|
| AGENT.md necessário indisponível | A preparação da identidade e de seus recursos fica impedida |
| Memory necessária indisponível | A leitura integral exigida permanece pendente |
| Memory existente e vazia | A leitura pode ser concluída; o conteúdo inicial pode ser vazio |
| Skill exigida indisponível | O método faltante e a atividade afetada são informados |
| Pré-requisito do método ausente | Aplica-se o tratamento definido pela Skill, preservando o impedimento |
| Condição desconhecida | Obtém-se informação ou registra-se a pendência antes da ação dependente |
| Resultado de operação incerto | Confere-se o estado disponível antes de repetir uma ação com efeitos |
| Dados de uma Station anterior ainda não consolidados | O consumo aguarda a disponibilização necessária |

Atividades independentes podem prosseguir quando seu significado e suas condições estiverem definidos. A conclusão comunicada deve corresponder ao estado efetivamente observado.

## 12. Contrato comum dos componentes

### 12.2. Três decisões separadas em cada ficha

| Decisão | Pergunta | Regra desta edição |
|---|---|---|
| Informação necessária | O que precisa ser conhecido ou declarado? | A responsabilidade semântica pode ser satisfeita no núcleo, no corpo ou em componente próprio quando a ficha permitir. |
| Campo do editor | O que apresentar, repetir ou solicitar ao autor? | O campo deriva da ficha e da condição de presença, sem exigir preencher conteúdo inventado. |
| Emissão textual | Que título, controle e conteúdo produzir? | Emitir somente estruturas preenchidas ou contêineres com descendentes necessários, preservando seus ancestrais. |

Uma informação obrigatória não torna universalmente obrigatório o título preferido. Por exemplo, um Projeto mínimo pode expressar finalidade e abrangência no núcleo. O editor pode capturar essas informações em campos separados e reuni-las no corpo, conforme a escolha de emissão. Isso não dispensa uma informação requerida ou uma forma explicitamente exigida por um perfil autorizado.

### 12.3. Identidade, título e nome de instância

O ID documental identifica um tipo de componente nesta especificação. O nome do componente é o termo da tabela de definição. O título emitido é a forma preferida de apresentação no modelo da seção 5. O nome de instância é o valor concreto, como Triagem, contar-pendencias ou Significado dos estados. Esses papéis não são intercambiáveis.

Cada ficha explicita a correspondência, inclusive quando o componente é corpo sem título próprio, um frontmatter ou uma entrada repetida em um grupo. Referência de Memory, por exemplo, é AGE-07; seu título preferido é Conhecimento persistente; o nome do Agente é um valor preenchido. A entrada AGE-09 tem título variável com o nome da Skill; cada Skill preenchida não cria um novo tipo de componente.

Os IDs PRJ, LOC, AGE, MEM, SKL, TOL, PRM e DAT são internos à documentação e ao editor por padrão. Não são emitidos nos prompts ou recursos operacionais e não são chaves de [nexo]. Nomes e rótulos recebem significado do contexto e da especificação aplicável; não se cria vocabulário reservado adicional.

### 12.4. Ocorrência e condições de presença

As quantidades 0..1, 1, 0..n e 1..n descrevem informação, grupo ou entrada conforme a unidade explicitada em cada ficha. Um grupo 0..1 pode conter 1..n entradas quando presente. Isso não é quantidade de ações a executar pelo Operador. Não se confundem ausência, conjunto vazio, zero, false e conteúdo desconhecido.

As fichas distinguem informação essencial de emissão em seção. Uma seção preferida pode ter ocorrência textual 0..1 e a informação correspondente continuar necessária no corpo. Grupos condicionais só são emitidos quando pertinentes; se a condição exigir informação ainda desconhecida, o editor solicita esse dado ou registra a decisão pendente e a consequência na composição. Não presume falso nem omite silenciosamente uma informação necessária.

Estas são decisões da especificação de geração condicionada, não uma inferência de obrigatoriedade a partir do nome de um título. Para arquivos existentes semanticamente válidos, a migração da seção 16 evita imposição retroativa dos rótulos preferidos.

### 12.5. Ancestralidade, natureza e controles

Os níveis indicados nas fichas descrevem o modelo preferido emitido. O ancestral é um componente da mesma árvore, salvo a coleção de Memory, que pode começar diretamente em nível 2 conforme o Parser. Um componente sem cabeçalho, como MEM-02 ou SKL-01, não recebe nível fictício.

Se um filho for emitido, seu ancestral estrutural também deve existir na árvore correspondente. Um contêiner com descendentes preenchidos não é uma seção vazia; não precisa receber prosa inventada. Se o ancestral opcional for omitido, seus filhos também são omitidos ou o autor escolhe uma composição explicitamente definida que os vincule a um ancestral semanticamente correto. Não se promovem filhos ao ramo anterior por conveniência. Uma fusão de informações no núcleo não autoriza fundir naturezas incompatíveis.

O controle fica no preâmbulo e contém somente natureza, forca, modo, quando e ativo. Força e modo explícitos são exclusivos de seções instrucionais. A natureza informacional não se torna instrucional por conter cabeçalhos, exemplos, dados ou preferências. Na emissão preferida, os controles dos modelos da seção 5 são mantidos. Uma variação autorizada de método pode declarar combinação em vez de sequência quando sua semântica o exigir; isso é uma variação de conteúdo a registrar, não alteração da gramática.

Força é resolvida por declaração local, ancestral instrucional e padrão do contrato. Modo governa itens diretos e não é herdado como ordem de todas as subseções. Condições acumulam-se por E; desativação de ancestral permanece efetiva. Quando uma ficha informacional diz não aplicável para força/modo, não significa que o editor deva emitir essas palavras como valores do controle.

### 12.6. Dependências e preenchimento seguro

A preparação é progressiva. compreender a solicitação e o Agente, cumprir a leitura de Memory, identificar dependências, inspecionar dados quando necessário, selecionar e consultar as Skills pertinentes e confirmar os pré-requisitos. Se a inspeção exigir Skill, selecioná-la e consultá-la antes dessa inspeção. Não é necessário conhecer antecipadamente todos os métodos que o conteúdo das entradas tornará pertinentes.

Na delimitação de conteúdo, campos de síntese recebem texto autoral compatível com a seção. Conteúdo externo preservado integralmente é referenciado ou delimitado por cerca que não possa ser encerrada por seu próprio conteúdo. Nomes usados como títulos são valores de linha única na emissão preferida; conteúdo com cabeçalhos próprios pertence ao corpo delimitado ou a recurso referenciado, não ao campo do título.

A referência identifica o recurso, sua localização, finalidade, função e leitura. Implementação é função documental, não natureza. A amostra ilustrativa é exemplo; a amostra efetiva para processamento é dado.

### 12.7. Ausência explícita, mínimos e perfis

No Agente, a referência à Memory individual existe mesmo quando o arquivo está vazio. Skills adicionais podem formar conjunto vazio explicitamente declarado em AGE-08, com zero entradas AGE-09. A leitura de um arquivo existente vazio é diferente de uma referência ausente ou inacessível.

Na Tool, zero argumentos e ausência de gravação são valores conhecidos do contrato, não campos vazios. Um contrato tipado nativo pode expressar parâmetros e retorno sem duplicação em Markdown. Na Skill, recursos e Tools são condicionados ao método; uma habilidade inteiramente instrucional não precisa de Tool. Em Data, o formato nativo permanece próprio e a ficha descritiva só é emitida quando acrescenta informação necessária à localização, compreensão, produção ou consumo.

Os caminhos do perfil Codex continuam representações de materialização. A identidade documental do componente é compreensível sem esses caminhos. No perfil mostrado, diretório efetivo de Local e referências resolvíveis são necessários; em outro perfil, o identificador de contexto correspondente deve ser explícito. As restrições particulares do perfil não se tornam regras universais do Parser.

### 12.9. Contrato de emissão textual e referências D04

Com a mesma arquitetura, informações autorais ordenadas, versões, perfil de execução, associações, bases de caminho e regras de derivação, a autoria manual canônica e a tradução visual devem produzir arquivos textualmente idênticos.

Nos documentos textuais gerados, use UTF-8 sem BOM, quebras LF, texto autoral comum em Unicode NFC, sem espaços finais e exatamente uma quebra final. Preserve literais, código, binários e conteúdos sensíveis conforme seus contratos. Não altere o conteúdo recebido para fazer uma comparação passar.

REF-01  Use cinco campos comuns por referência documental estruturada. Recurso identifica o que se consulta; Localização informa onde encontrar o recurso (arquivo, diretório, URL ou identificador resolvível). Finalidade explica por que ele é necessário. Função delimita seu papel. Leitura indica extensão e momento da consulta.

REF-02  Emita Recurso, Localização, Finalidade, Função e Leitura nessa ordem. Use um campo por linha, com espaço, travessão e espaço entre rótulo e valor. Não inclua explicações no valor de Função.

REF-03  Cada campo comum ocorre uma única vez por entrada, mesmo quando o título identifica o recurso. A arquitetura pode fornecer valores inequívocos, inclusive a localização resolvida e a função fixa de uma associação.

REF-04  Escolha um único valor exato: instruções, conhecimento, dados, exemplo ou implementação. Use minúsculas e acentos, sem ponto final. Instruções orientam ações autorizadas; conhecimento contextualiza escolhas; dados são processados; exemplo ilustra um padrão; implementação oferece capacidade executável. Explique o uso em Finalidade e Leitura.

REF-05  Omita o grupo opcional sem referências. Não confunda ausência conhecida com informação pendente.

REF-06  Emita uma ou mais entradas por grupo presente, respeitando os limites e as condições da ficha. Em PRM-04, represente Projeto e Local separadamente, somente quando aplicáveis.

REF-07  Separe entradas consecutivas por uma linha em branco. Mantenha o controle da seção antes do corpo.

REF-08  Não emita rótulos vazios, marcadores de modelo ou conteúdo de preenchimento artificial.

REF-09  Se faltar um valor necessário ou a base do caminho for ambígua, indique a pendência e suspenda a emissão conforme do recurso afetado. Não invente nomes, funções ou caminhos.

REF-10  Preserve os ancestrais. LOC-05 pertence a LOC-04 mesmo quando o recurso fica fora do Local. Uma referência não muda o pertencimento do destino.

REF-11  Preserve a ordem autoral, não a posição dos símbolos na tela. Mantenha referências ao mesmo recurso com funções distintas. Evite duplicação acidental entre emissão automática e manual.

REF-12  Depois de Leitura, emita apenas extensões previstas pela ficha, na ordem definida. Preserve Proprietário em AGE-07. Em SKL-06, quando declarados, Contrato e Execução complementam a referência à Tool, nessa ordem.

REF-13  Uma referência não prova disponibilidade, leitura ou execução. Antes de depender do recurso, confirme acesso, autorização e resultado conforme o caso.

Neste exemplo, a raiz do Projeto é a base do caminho relativo. Aqui o código é objeto de comparação. Se apenas ilustrar um padrão, use exemplo. Se uma Skill utilizar uma operação autorizada, aponte a capacidade como implementação. A extensão de leitura não concede permissão de execução.

```markdown
## Instruções locais
Consulte a versão de referência antes de alterar o código correspondente.

### Recursos locais
[nexo]
natureza: referencia
[/nexo]

Recurso — Implementação de referência
Localização — project/prd/
Finalidade — Comparar o código com a versão de referência.
Função — dados
Leitura — Consultar os arquivos pertinentes antes da alteração.
```

## 16. Compatibilidade e migração

### 16.1. Resultado recebido e estado vigente do Parser

A comparação de origem entre 0.2.0 e 0.2.1 documentou P-01 e P-02. A versão 0.2.2 esclarece a função delegada, incluindo a exceção de implementação, sem acrescentar chaves ou valores de natureza. Compatibilidade semântica não significa conformidade de emissão. Preserve originais anteriores interpretáveis, inclusive referências de quatro campos e rótulos como Arquivo ou Diretório. Nas novas autorias e regenerações, aplique REF-01–REF-13. Reutilize apenas valores inequívocos, peça complementação se necessário e valide a migração antes de substituir o original. A leitura de documentos anteriores não exige reescrita em massa.

### 16.3. Escolhas incorporadas e seu impacto

| Escolha nesta edição | Estatuto documental | Fundamento e impacto |
|---|---|---|
| IDs dos 59 componentes | Convenção documental da especificação | Mantidos na especificação/editor; sem carga obrigatória no prompt operacional |
| Títulos preferidos e nomes variáveis | Mapeamento de emissão incorporado | Mantém os modelos existentes e permite reconhecer nomes equivalentes definidos no contexto |
| Ocorrências das fichas | Precisão nova da especificação particular | Resolve lacunas para geração; não impõe novos títulos retroativamente a textos válidos |
| Informação essencial e corpo | Preservação do princípio da seção 2.3 | Evita seções vazias e mantém mínimos semanticamente suficientes |
| Catálogo vazio de Skills | Forma de emissão desta edição | Frase explícita em AGE-08; zero AGE-09, distinguindo vazio de desconhecido |
| Qualificadores de Memory | Condicionamento incorporado preservando a base | Permanecem opcionais; informação indispensável pode estar no corpo simples |
| Grupo de referências e ancestrais | Precisão estrutural incorporada | Se há filho, mantém-se ancestral; não desloca conteúdo ao irmão anterior |
| Procedimento sequencial preferido | Forma dos modelos mantida | Métodos explicitamente combináveis continuam admissíveis, sem impor sequência nova |
| Data de entrada/destino | Condicionamento particular incorporado | Exige localização/destino quando necessário; não inventa arquivos para Fluxo |
| Sem argumentos/sem gravação em Tool | Representação suficiente explicitada | Estados conhecidos substituem campos vazios, sem presumir ausência de efeitos desconhecidos |

### 16.4. Estratégia de migração não destrutiva

1. Identificar o documento e a especificação/perfil que efetivamente o governam.
2. Mapear informações existentes aos IDs documentais por significado, natureza e escopo, não apenas pelo texto do título.
3. Preservar documentos semanticamente suficientes, inclusive finalidade/abrangência no corpo e títulos equivalentes contextualizados.
4. Na importação futura para o editor, preencher campos ou associações a partir desse mapeamento. Se informação necessária não existir, solicitar somente o dado faltante ou manter a decisão pendente com impacto explícito.
5. Reemitir a forma preferida apenas quando autorizado ou necessário à edição. Não criar seções vazias, duplicar métodos, compartilhar Memory ou executar todas as Skills para satisfazer a aparência do modelo.
6. Registrar diferenças de representação e qualquer alteração semântica real. A migração não reescreve o Prompt Text original sem decisão específica.

| Documento/situação existente | Tratamento nesta edição | Custo ou pendência |
|---|---|---|
| Projeto mínimo válido com informação no corpo | Continua válido; mapear PRJ-01/PRJ-03 sem obrigar títulos | Reconhecimento semântico do trecho pelo autor/importação futura |
| Referência de Memory intitulada Conhecimento persistente ou rótulo equivalente definido | Mapear AGE-07 pela função e pelo vínculo ao Agente | Sem alias reservado global no Parser |
| Célula sem assunto e sem qualificadores | Preservar MEM-01/MEM-02 e append | Nenhuma reorganização obrigatória |
| Skill sem Tool ou com procedimento combinável explícito | Preservar método e dependências | Não normalizar para sequência se isso mudar a semântica |
| Contrato de Tool tipado nativo | Mapear as informações do contrato | Sem duplicação Markdown obrigatória |
| Dados nativos sem ficha auxiliar | Preservar payload/referências suficientes | Produzir descrição apenas quando útil ou necessária ao papel |
| Campo condicional desconhecido | Solicitar informação que decide a presença ou manter pendência | Não emitir como instância concluída se faltar requisito necessário |
| Documento válido com Parser 0.2.0 | Sem migração sintática obrigatória para 0.2.1 | 0.2.1 já incorporado; nenhuma reemissão obrigatória por esse fato |
