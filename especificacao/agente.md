# 5.3. Agente

[Índice](../README.md) · [Regras de autoria](contrato.md) · [Exemplo preenchido](../exemplo/triagem.md)

**Fichas**  [AGE-01](#age-01) · [AGE-02](#age-02) · [AGE-03](#age-03) · [AGE-04](#age-04) · [AGE-05](#age-05) · [AGE-06](#age-06) · [AGE-07](#age-07) · [AGE-08](#age-08) · [AGE-09](#age-09) · [AGE-10](#age-10)

## 5.3.1. Função e componentes

O conteúdo de Agente define a identidade assumida pelo Operador, suas responsabilidades, conduta, limites e os recursos que lhe pertencem logicamente. A identidade permanece fixa e exclusiva por Operador no perfil vigente. O arquivo AGENT.md também declara a Memory individual e o conjunto de Skills disponíveis.

| Componente | Função | Formação no esqueleto |
|---|---|---|
| Identidade, especialização e missão | Definir quem atua e qual responsabilidade fundamental possui | Núcleo `#`, instrucao obrigatória |
| Responsabilidades | Declarar resultados e obrigações do papel | `##`, instrucao, modo combinar |
| Comportamento | Orientar conduta e interação | `##`, instrucao |
| Limites | Delimitar responsabilidade e restrições do papel | `##`, instrucao |
| Exemplos dos limites | Ilustrar a aplicação sem criar tarefa concreta | `###`, exemplo |
| Memory do Agente | Exigir consulta ao conhecimento individual antes da tarefa | `##`, instrucao |
| Referência de Memory | Declarar os cinco campos comuns e o proprietário | `###`, referencia com função de conhecimento |
| Skills do Agente | Definir o conjunto disponível e orientar sua seleção | `##`, instrucao |
| Referência de cada Skill | Declarar capacidade, pertinência e localização do método | `###`, referencia com função instrucional |
| Preferências de comunicação | Orientar escolhas compatíveis com as obrigações | `##`, instrucao com força preferencia, quando existente |

## 5.3.2. Esqueleto completo

````markdown
# Agente — {{nome}}
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Atue como {{identidade_e_especialização}}.

Sua missão é {{missão_do_papel}}.

## Responsabilidades
[nexo]
modo: combinar
[/nexo]

- {{responsabilidade}}
- {{responsabilidade}}

## Comportamento
- {{orientação_de_conduta}}
- {{orientação_de_interação_e_comunicação}}

## Limites de atuação
- {{delimitação_de_responsabilidade}}
- {{restrição_do_papel}}

### Exemplos de aplicação dos limites
[nexo]
natureza: exemplo
[/nexo]

{{situação_e_comportamento_ilustrativos}}

## Memory do Agente
Em cada execução oficial, leia integralmente a Memory declarada abaixo
antes de realizar a tarefa. Considere os conhecimentos pertinentes às
circunstâncias atuais e aos seus limites de validade.

### Conhecimento persistente
[nexo]
natureza: referencia
[/nexo]

Recurso — Memory de {{nome_do_agente}}
Localização — {{caminho_resolvido_do_MEMORY.md}}
Finalidade — Conhecimento persistente deste Agente.
Função — conhecimento
Leitura — Integral em cada execução oficial; admite arquivo vazio.
Proprietário — {{nome_do_agente}}

## Skills do Agente
As habilidades declaradas abaixo compõem seu cinto de utilidades.
Selecione as pertinentes conforme seu entendimento da atividade,
as responsabilidades do papel e as condições de aplicação dos métodos.
Considere as habilidades explicitamente solicitadas pela tarefa.
Leia o procedimento de cada Skill selecionada antes da ação dependente.
Utilize as Tools conforme as instruções das Skills responsáveis.

### {{nome_da_skill}}
[nexo]
natureza: referencia
[/nexo]

Recurso — {{nome_da_skill}}
Localização — {{caminho_resolvido_do_SKILL.md}}
Finalidade — {{capacidade_e_critério_de_pertinência}}
Função — instruções
Leitura — Método e recursos necessários antes de sua aplicação.

## Preferências de comunicação
[nexo]
forca: preferencia
[/nexo]

- {{preferência_de_estilo_ou_apresentação}}
````

## 5.3.3. Critérios de preenchimento e aplicação

As entradas de Skills são repetidas para as habilidades efetivamente associadas. A descrição precisa distinguir suas finalidades para permitir seleção pertinente. Nome ou caminho isolados podem localizar o recurso, mas uma finalidade clara oferece informação para decidir quando consultá-lo.

O Agente declara recursos próprios por referência. Isso mantém o corpo da Memory e os procedimentos das Skills em seus arquivos. O conhecimento continua individual; as Skills continuam reutilizáveis entre Agentes. A seleção considera a solicitação inteira, incluindo habilidades explicitamente requeridas, e as condições dos métodos.

Um conjunto vazio pode ser declarado sem inventar habilidades. A indisponibilidade de uma Skill exigida precisa ser informada. A existência de uma Skill de atualização de memória não produz atualização automática; a atividade e a política modelada continuam delimitando sua mobilização.

## 13. Fichas de Agente

<a id="age-01"></a>

### AGE-01 — Identidade, especialização e missão

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-01 |
| Elemento proprietário | Agente |
| Nome do componente | Identidade, especialização e missão |
| Título ou representação emitida | Agente — {{nome}} |
| Responsabilidade | Definir quem atua e qual responsabilidade fundamental possui. |
| Nível e ancestral | 1; ancestral: raiz do recurso Agente. |
| Natureza efetiva | instrucao local. |
| Força e modo | obrigatorio local no núcleo; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Nome, identidade, especialização e missão do papel fixo do Operador. |
| Ocorrência e condição | Informação 1; núcleo emitido 1 por definição de Agente. |
| Dependências | Associação do Agente ao Operador e evocação pelo Prompt; leitura integral em cada execução oficial. |
| Campo do editor e forma de emissão | Editor captura papel e missão; emite núcleo, controle e corpo. |
| Variações admitidas | Nome é instância, não palavra reservada; AGENT.md permanece distinto de AGENTS.md. |
| Exemplo de aceite e limite | Aceite: Triagem com missão de apurar pendências. Limite: o mesmo papel lógico não é trocado durante a execução por conveniência de um Local. |

<a id="age-02"></a>

### AGE-02 — Responsabilidades

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-02 |
| Elemento proprietário | Agente |
| Nome do componente | Responsabilidades |
| Título ou representação emitida | Responsabilidades |
| Responsabilidade | Declarar resultados e obrigações do papel. |
| Nível e ancestral | 2; ancestral: AGE-01. |
| Natureza efetiva | instrucao herdada de AGE-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo combinar local no modelo preferido. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Uma ou mais responsabilidades identificáveis do papel, no corpo ou em lista própria. |
| Ocorrência e condição | Informação 1..n; grupo textual 0..1 se já suficiente no núcleo; quando emitido contém 1..n itens. |
| Dependências | AGE-01; combinar com requisitos compatíveis da tarefa. |
| Campo do editor e forma de emissão | Editor solicita responsabilidades ou identifica as expressas na missão; seção separada emite modo combinar. |
| Variações admitidas | Responsabilidade no corpo é admitida quando inequívoca; lista não exige executar todas as Skills. |
| Exemplo de aceite e limite | Aceite: comunicar resultados observados. Limite: responsabilidade declarada sem método disponível não comprova capacidade executável. |

<a id="age-03"></a>

### AGE-03 — Comportamento

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-03 |
| Elemento proprietário | Agente |
| Nome do componente | Comportamento |
| Título ou representação emitida | Comportamento |
| Responsabilidade | Orientar conduta e interação. |
| Nível e ancestral | 2; ancestral: AGE-01. |
| Natureza efetiva | instrucao herdada de AGE-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Orientações de conduta e interação pertinentes à identidade. |
| Ocorrência e condição | Informação 1..n; seção 0..1 quando já expressa suficientemente no corpo do papel. |
| Dependências | AGE-01; preservar limites e obrigações compatíveis. |
| Campo do editor e forma de emissão | Editor captura orientações; emite seção e itens ou registra a expressão no corpo. |
| Variações admitidas | Orientações sucintas são aceitas; não se desloca um método especializado integral para este componente. |
| Exemplo de aceite e limite | Aceite: comunicar com precisão e declarar impedimentos. Limite: orientação factual de usuário registrada na Memory não vira automaticamente este componente. |

<a id="age-04"></a>

### AGE-04 — Limites

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-04 |
| Elemento proprietário | Agente |
| Nome do componente | Limites |
| Título ou representação emitida | Limites de atuação |
| Responsabilidade | Delimitar responsabilidade e restrições do papel. |
| Nível e ancestral | 2; ancestral: AGE-01. |
| Natureza efetiva | instrucao herdada de AGE-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Delimitação do papel e restrições aplicáveis; declarar ausência de limite adicional se isso for uma decisão real do autor. |
| Ocorrência e condição | Informação 1; seção 0..1 se limites já estiverem explícitos no corpo; exemplos opcionais exigem ancestral preservado. |
| Dependências | AGE-01; antecede escolhas e ações afetadas. |
| Campo do editor e forma de emissão | Editor solicita delimitação ou indica sua expressão no núcleo; emite a seção quando separada ou necessária a AGE-05. |
| Variações admitidas | Limites gerais já expressos podem satisfazer o campo; não inventar proibição adicional. |
| Exemplo de aceite e limite | Aceite: atuar somente no escopo dos chamados fornecidos. Limite: limites desconhecidos não são iguais a ausência deliberada de limites adicionais. |

<a id="age-05"></a>

### AGE-05 — Exemplos dos limites

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-05 |
| Elemento proprietário | Agente |
| Nome do componente | Exemplos dos limites |
| Título ou representação emitida | Exemplos de aplicação dos limites |
| Responsabilidade | Ilustrar a aplicação sem criar tarefa concreta. |
| Nível e ancestral | 3; ancestral: AGE-04. |
| Natureza efetiva | exemplo local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Situação ilustrativa que esclarece um limite. |
| Ocorrência e condição | Entradas 0..n; grupo 0..1 com 1..n exemplos quando úteis. |
| Dependências | AGE-04 na árvore; literal ou referência preserva a amostra. |
| Campo do editor e forma de emissão | Editor oferece exemplos repetíveis e emite natureza exemplo. |
| Variações admitidas | Amostra única pode ser parágrafo; títulos próprios ficam em literal. |
| Exemplo de aceite e limite | Aceite: situação ilustrando escopo vedado. Limite: omitir o exemplo não altera o controle ou ancestral do componente seguinte. |

<a id="age-06"></a>

### AGE-06 — Memory do Agente

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-06 |
| Elemento proprietário | Agente |
| Nome do componente | Memory do Agente |
| Título ou representação emitida | Memory do Agente |
| Responsabilidade | Exigir consulta ao conhecimento individual antes da tarefa. |
| Nível e ancestral | 2; ancestral: AGE-01. |
| Natureza efetiva | instrucao herdada de AGE-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Declaração de propriedade individual e exigência de leitura integral recorrente antes da tarefa. |
| Ocorrência e condição | Informação 1; grupo emitido 1 no modelo preferido, pois possui AGE-07. |
| Dependências | AGE-01; leitura da Memory antes da tarefa oficial. |
| Campo do editor e forma de emissão | Editor liga uma Memory ao Agente e emite orientação de leitura mais referência filha. |
| Variações admitidas | O rótulo Memória do Agente é equivalência documental contextual; o conteúdo do arquivo não é copiado obrigatoriamente. |
| Exemplo de aceite e limite | Aceite: ler MEMORY.md individual a cada execução. Limite: arquivo ausente não satisfaz a leitura; arquivo existente vazio pode satisfazê-la. |

<a id="age-07"></a>

### AGE-07 — Referência de Memory

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-07 |
| Elemento proprietário | Agente |
| Nome do componente | Referência de Memory |
| Título ou representação emitida | Conhecimento persistente |
| Responsabilidade | Declarar os cinco campos comuns e o proprietário. |
| Nível e ancestral | 3; ancestral: AGE-06. |
| Natureza efetiva | referencia local; destino conhecimento. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Recurso, Localização, Finalidade, Função e Leitura; acrescentar Proprietário e indicar leitura integral da Memory. |
| Ocorrência e condição | Referência individual 1 por Agente; não é coleção de memórias compartilhadas neste perfil. |
| Dependências | AGE-06; recurso existente e acessível na execução, podendo estar vazio. |
| Campo do editor e forma de emissão | Editor captura associação individual; emite título preferido, natureza referencia e campos do corpo. REF-01–REF-13: Função conhecimento; acrescentar Proprietário após Leitura. |
| Variações admitidas | Nome de definição Referência de Memory e título Conhecimento persistente são mapeados, não componentes distintos. |
| Exemplo de aceite e limite | Aceite: /projeto/.nexo/agents/triagem/MEMORY.md pertencente a Triagem. Limite: sem localização necessária, manter composição dependente pendente. |

<a id="age-08"></a>

### AGE-08 — Skills do Agente

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-08 |
| Elemento proprietário | Agente |
| Nome do componente | Skills do Agente |
| Título ou representação emitida | Skills do Agente |
| Responsabilidade | Definir o conjunto disponível e orientar sua seleção. |
| Nível e ancestral | 2; ancestral: AGE-01. |
| Natureza efetiva | instrucao herdada de AGE-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Declaração do conjunto disponível e orientação de seleção por pertinência; estado vazio deve ser explícito. |
| Ocorrência e condição | Declaração 1; conjunto com 0..n Skills; grupo emitido 1 no modelo preferido. |
| Dependências | AGE-01; seleção considera tarefa, condições e dependências, preservando A01. |
| Campo do editor e forma de emissão | Editor oferece lista ou opção conjunto vazio; emite instrução de seleção e entradas, ou a frase Conjunto de Skills adicionais: vazio. |
| Variações admitidas | Habilidade explicitamente solicitada é cumprida se aplicável ou seu impedimento é informado; catálogo não é sequência de execução. |
| Exemplo de aceite e limite | Aceite: duas Skills disponíveis ou vazio declarado. Limite: conjunto desconhecido não é convertido silenciosamente em vazio. |

<a id="age-09"></a>

### AGE-09 — Referência de cada Skill

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-09 |
| Elemento proprietário | Agente |
| Nome do componente | Referência de cada Skill |
| Título ou representação emitida | {{nome_da_skill}} |
| Responsabilidade | Declarar capacidade, pertinência e localização do método. |
| Nível e ancestral | 3; ancestral: AGE-08. |
| Natureza efetiva | referencia local; destino instrucao. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Recurso, Localização, Finalidade, Função e Leitura; explicitar capacidade, pertinência e extensão da consulta ao método. |
| Ocorrência e condição | 0..n entradas por conjunto; 1 por associação declarada; cada uma é instância deste componente. |
| Dependências | AGE-08; consultar a Skill selecionada antes da ação dependente; Skill de inspeção antes de inspecionar quando necessária. |
| Campo do editor e forma de emissão | Editor repete associação e usa nome variável da Skill no título; corpo declara função instrucional. REF-01–REF-13: Função instruções; repetir o nome em Recurso. |
| Variações admitidas | A mesma Skill pode ser reutilizada em outro Agente; referências repetidas semanticamente idênticas podem ser reconhecidas sem exigir ações duplicadas. |
| Exemplo de aceite e limite | Aceite: Triagem e Revisão referenciam a mesma Skill contar. Limite: reutilização não transfere a Memory entre Agentes. |

<a id="age-10"></a>

### AGE-10 — Preferências de comunicação

| Campo | Especificação |
|---|---|
| Identificador do componente | AGE-10 |
| Elemento proprietário | Agente |
| Nome do componente | Preferências de comunicação |
| Título ou representação emitida | Preferências de comunicação |
| Responsabilidade | Orientar escolhas compatíveis com as obrigações. |
| Nível e ancestral | 2; ancestral: AGE-01. |
| Natureza efetiva | instrucao herdada de AGE-01. |
| Força e modo | preferencia local, preservando obrigações compatíveis; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Preferências de estilo ou apresentação efetivamente escolhidas pelo autor. |
| Ocorrência e condição | Grupo 0..1 com 1..n preferências quando existentes. |
| Dependências | AGE-01; aplicar dentro das obrigações compatíveis. |
| Campo do editor e forma de emissão | Editor emite seção própria com forca preferencia; não aplica essa força às seções pares. |
| Variações admitidas | Título equivalente é admitido pelo contexto; preferências podem ser omitidas sem afetar limites. |
| Exemplo de aceite e limite | Aceite: preferir concisão. Limite: obrigação subordinada de entrega completa prevalece sobre a preferência incompatível. |
