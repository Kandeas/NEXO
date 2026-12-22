# 5.4. Memory

[Índice](../README.md) · [Regras de autoria](contrato.md) · [Exemplo preenchido](../exemplo/triagem.md)

**Fichas**  [MEM-01](#mem-01) · [MEM-02](#mem-02) · [MEM-03](#mem-03) · [MEM-04](#mem-04) · [MEM-05](#mem-05) · [MEM-06](#mem-06)

## 5.4.1. Função e componentes

Memory contém conhecimento persistente do Agente. Sua unidade é a célula autossuficiente. O arquivo MEMORY.md fica junto à definição do Agente e é declarado por ele para leitura integral em cada execução oficial. Uma Memory inicial pode estar vazia.

| Componente | Função | Formação no esqueleto |
|---|---|---|
| Célula e assunto | Delimitar um registro par da coleção | `## Célula`, com assunto opcional |
| Conhecimento | Registrar fato, preferência, decisão ou aprendizado | Corpo de natureza conhecimento |
| Contexto e alcance | Delimitar pertinência e circunstâncias | `###`, conhecimento herdado, quando necessário |
| Validade | Registrar condições ou limites do conhecimento | `###`, conhecimento, quando necessário |
| Procedência | Identificar a origem do registro | `###`, conhecimento, quando necessário |
| Correção | Explicitar conteúdo referido e alcance de uma atualização | `###`, conhecimento, quando aplicável |

O primeiro modelo é mínimo. O segundo mostra a mesma unidade com informações complementares. Não são duas células obrigatórias nem um esquema que exija categorias fixas.

## 5.4.2. Esqueleto completo

Modelo mínimo:

````markdown
## Célula — {{assunto}}
[nexo]
natureza: conhecimento
[/nexo]

{{conhecimento_autossuficiente}}
````

Modelo expandido:

````markdown
## Célula — {{assunto}}
[nexo]
natureza: conhecimento
[/nexo]

{{fato_preferência_decisão_ou_aprendizado}}

### Contexto e alcance
{{circunstâncias_em_que_o_conhecimento_é_pertinente}}

### Validade
{{condições_ou_limites_de_validade_quando_existirem}}

### Procedência
{{origem_do_conhecimento}}

### Correção de conhecimento anterior
{{registro_corrigido_e_alcance_da_correção_quando_aplicável}}
````

## 5.4.3. Critérios de preenchimento e aplicação

A coleção fornece o ancestral comum dos registros que começam em nível 2. Cada célula termina na próxima célula ou no fim do arquivo. As subdivisões organizam o registro e podem ser omitidas. O título pode ser apenas `## Célula` quando não houver assunto declarado.

Preferência registrada é conhecimento contextual; não recebe força instrucional local. Uma instrução reproduzida dentro da célula preserva a natureza informacional do registro. As condições e o procedimento de atualização pertencem à Skill responsável quando mobilizada conforme a arquitetura.

Na atualização por append, acrescenta-se uma célula completa e preservam-se os registros existentes. Reorganização global exige tarefa própria. Uma correção identifica o conteúdo anterior e seu alcance; a posição mais recente, isoladamente, representa ordem de registro. Divergências sem correção suficiente permanecem relevantes para a decisão afetada. Persistência incerta exige conferir o destino antes de repetir a operação.

## 13. Fichas de Memory

<a id="mem-01"></a>

### MEM-01 — Célula e assunto

| Campo | Especificação |
|---|---|
| Identificador do componente | MEM-01 |
| Elemento proprietário | Memory |
| Nome do componente | Célula e assunto |
| Título ou representação emitida | Célula ou Célula — {{assunto}} |
| Responsabilidade | Delimitar um registro par da coleção. |
| Nível e ancestral | 2; ancestral: coleção Memory declarada pelo Agente. |
| Natureza efetiva | conhecimento local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Fronteira de célula e título; assunto é opcional. |
| Ocorrência e condição | 0..n células no arquivo; 1 cabeçalho por célula existente. |
| Dependências | Memory pertence ao Agente; atualização segue política e Skill quando mobilizada. |
| Campo do editor e forma de emissão | Editor acrescenta uma célula por registro; emite ## Célula, com sufixo completo somente se houver assunto. |
| Variações admitidas | Arquivo vazio é válido; modelo mínimo e expandido são alternativas da mesma unidade; não exigir # adicional. |
| Exemplo de aceite e limite | Aceite: arquivo vazio recebe ## Célula e conhecimento por append. Limite: assunto vazio não gera Célula — com preenchimento pendente. |

<a id="mem-02"></a>

### MEM-02 — Conhecimento

| Campo | Especificação |
|---|---|
| Identificador do componente | MEM-02 |
| Elemento proprietário | Memory |
| Nome do componente | Conhecimento |
| Título ou representação emitida | corpo da Célula; sem cabeçalho próprio |
| Responsabilidade | Registrar fato, preferência, decisão ou aprendizado. |
| Nível e ancestral | corpo de nível 2; ancestral: MEM-01. |
| Natureza efetiva | conhecimento herdado de MEM-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | Compartilha a natureza da célula; não recebe bloco próprio porque é corpo, sem novo cabeçalho. |
| Informação necessária | Conhecimento autossuficiente: fato, preferência, decisão ou aprendizado com significado compreensível. |
| Ocorrência e condição | 1 conteúdo não vazio por célula; não há conteúdo se a coleção tiver zero células. |
| Dependências | MEM-01; interpretar pertinência e alcance antes de aplicar como contexto. |
| Campo do editor e forma de emissão | Editor captura texto; emite corpo sob a célula, sem criar título Conhecimento obrigatório. |
| Variações admitidas | Uma correção simples pode estar integralmente nesse corpo, sem subdivisões adicionais. |
| Exemplo de aceite e limite | Aceite: X passou a fechado, corrigindo registro identificado. Limite: título sem conteúdo não é célula concluída. |

<a id="mem-03"></a>

### MEM-03 — Contexto e alcance

| Campo | Especificação |
|---|---|
| Identificador do componente | MEM-03 |
| Elemento proprietário | Memory |
| Nome do componente | Contexto e alcance |
| Título ou representação emitida | Contexto e alcance |
| Responsabilidade | Delimitar pertinência e circunstâncias. |
| Nível e ancestral | 3; ancestral: MEM-01. |
| Natureza efetiva | conhecimento herdado de MEM-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Circunstâncias de pertinência quando forem necessárias para compreender o conhecimento ou úteis ao registro. |
| Ocorrência e condição | Seção 0..1 por célula; qualificação necessária pode estar no corpo; sem pertinência, omitir. |
| Dependências | MEM-01/MEM-02; desconhecimento de contexto indispensável exige informação, não generalização. |
| Campo do editor e forma de emissão | Editor oferece qualificador opcional e pede esclarecimento se o conteúdo seria ambíguo sem ele. |
| Variações admitidas | Registro simples não exige reorganização em categorias. |
| Exemplo de aceite e limite | Aceite: válido somente no CSV didático. Limite: omissão não autoriza aplicar um fato particular universalmente. |

<a id="mem-04"></a>

### MEM-04 — Validade

| Campo | Especificação |
|---|---|
| Identificador do componente | MEM-04 |
| Elemento proprietário | Memory |
| Nome do componente | Validade |
| Título ou representação emitida | Validade |
| Responsabilidade | Registrar condições ou limites do conhecimento. |
| Nível e ancestral | 3; ancestral: MEM-01. |
| Natureza efetiva | conhecimento herdado de MEM-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Limites temporais ou condicionais conhecidos quando pertinentes ao conhecimento. |
| Ocorrência e condição | Seção 0..1 por célula; condição necessária pode estar no corpo; não exigir data para todo aprendizado. |
| Dependências | MEM-01/MEM-02; condição factual é avaliada como conhecimento, não controle operacional implícito. |
| Campo do editor e forma de emissão | Editor oferece qualificador opcional; emite só conteúdo real, sem validade inventada. |
| Variações admitidas | Validade textual no corpo é aceita; ausência pode significar limite não registrado, não validade eterna garantida. |
| Exemplo de aceite e limite | Aceite: convenção válida para a versão X. Limite: condição de validade do fato não é quando que desativa a árvore do chamador. |

<a id="mem-05"></a>

### MEM-05 — Procedência

| Campo | Especificação |
|---|---|
| Identificador do componente | MEM-05 |
| Elemento proprietário | Memory |
| Nome do componente | Procedência |
| Título ou representação emitida | Procedência |
| Responsabilidade | Identificar a origem do registro. |
| Nível e ancestral | 3; ancestral: MEM-01. |
| Natureza efetiva | conhecimento herdado de MEM-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Origem do registro quando conhecida e relevante para sua interpretação. |
| Ocorrência e condição | Seção 0..1 por célula; procedência pode estar no corpo; consulta externa é declarada como referência se necessária. |
| Dependências | MEM-01/MEM-02; preservar a função informacional da fonte. |
| Campo do editor e forma de emissão | Editor oferece origem; não exige fonte inexistente para preencher todas as células. REF-01–REF-13: Somente se houver referência estruturada; a descrição informacional por si só não a exige. |
| Variações admitidas | Citação, identificação de conversa ou referência documental contextual são admitidas sem nova propriedade NEXO. |
| Exemplo de aceite e limite | Aceite: decisão do responsável em 30/11. Limite: atribuição desconhecida não deve ser inventada. |

<a id="mem-06"></a>

### MEM-06 — Correção

| Campo | Especificação |
|---|---|
| Identificador do componente | MEM-06 |
| Elemento proprietário | Memory |
| Nome do componente | Correção |
| Título ou representação emitida | Correção de conhecimento anterior |
| Responsabilidade | Explicitar conteúdo referido e alcance de uma atualização. |
| Nível e ancestral | 3; ancestral: MEM-01. |
| Natureza efetiva | conhecimento herdado de MEM-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Alvo inequívoco e alcance quando o registro pretende corrigir conhecimento anterior. |
| Ocorrência e condição | Seção 0..1 por célula; informação de alvo/alcance é necessária se for correção, podendo estar em MEM-02. |
| Dependências | Registro corrigido identificável; append preserva os demais conhecimentos. |
| Campo do editor e forma de emissão | Editor permite marcar correção e capturar alvo/alcance; pode emitir no corpo simples ou na subdivisão. |
| Variações admitidas | Identificação por assunto e trecho distintivo evita exigir ID novo em todas as células anteriores. |
| Exemplo de aceite e limite | Aceite: corrige a célula Estado de X de aberto para fechado, mantendo Y. Limite: ser o último registro não revoga sozinho conhecimentos anteriores. |
