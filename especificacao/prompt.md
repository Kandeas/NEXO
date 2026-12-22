# 5.7. Prompt

[Índice](../README.md) · [Regras de autoria](contrato.md) · [Exemplo preenchido](../exemplo/triagem.md)

**Fichas**  [PRM-01](#prm-01) · [PRM-02](#prm-02) · [PRM-03](#prm-03) · [PRM-04](#prm-04) · [PRM-05](#prm-05) · [PRM-06](#prm-06) · [PRM-07](#prm-07)

## 5.7.1. Função e componentes

Prompt preserva o trabalho solicitado e evoca o Agente responsável. O conteúdo autoral do Prompt Text é combinado com referências e orientações derivadas da arquitetura. Memory e Skills são declaradas pelo Agente; o Prompt mobiliza essa definição sem assumir seu pertencimento.

| Componente | Função | Formação no esqueleto |
|---|---|---|
| Determinação de execução | Solicitar a realização como o Agente indicado | Núcleo `#`, instrucao obrigatória |
| Preparação contextual | Ordenar contexto, identidade, recursos do Agente e dados necessários | `##`, modo sequencia |
| Recursos associados | Agrupar apoio à preparação | `##`, componente de aplicação |
| Projeto e Local | Referenciar instruções ambientais aplicáveis | `###`, referencia |
| Agente | Referenciar definição, Memory e conjunto de Skills declarados por ele | `###`, referencia com leitura integral |
| Dados | Localizar Data Arquivo necessário e sua finalidade | `###`, referencia informacional |
| Comando executivo | Preservar a solicitação original após a preparação | `##`, campo nexo-solicitacao |

## 5.7.2. Esqueleto completo

````markdown
# Execução — {{nome}}
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Realize a solicitação original como o Agente indicado,
após a preparação contextual prevista em sua definição.

## Preparação contextual
[nexo]
modo: sequencia
[/nexo]

1. Compreenda a solicitação integral e considere o contexto efetivo
   de Projeto e Local.
2. Leia integralmente a definição do Agente, aplique sua identidade
   e cumpra a leitura da Memory prevista nessa definição.
3. Identifique as entradas e dependências necessárias para selecionar
   os métodos. Quando a seleção depender dos dados, realize primeiro
   a inspeção necessária por um meio disponível e autorizado. Se a inspeção
   exigir uma Skill, selecione e consulte essa habilidade antes de inspecionar.
4. Selecione as Skills pertinentes e leia os procedimentos e recursos
   necessários antes das ações dependentes. Reavalie a seleção quando
   a inspeção revelar informação relevante.
5. Confirme os pré-requisitos das ações que serão realizadas. Se uma
   dependência não puder ser satisfeita, informe o impedimento afetado.

## Recursos associados

### Projeto e Local
[nexo]
natureza: referencia
[/nexo]

Recurso — Projeto: {{nome_do_projeto}}
Localização — {{localização_do_Projeto}}
Finalidade — Aplicar as instruções gerais do Projeto.
Função — instruções
Leitura — Conteúdo aplicável antes das ações dependentes.

Recurso — Local: {{nome_do_local}}
Localização — {{localização_do_Local}}
Finalidade — Aplicar as instruções do Local efetivo.
Função — instruções
Leitura — Conteúdo aplicável antes das ações dependentes.

### Agente
[nexo]
natureza: referencia
[/nexo]

Recurso — {{nome_do_agente}}
Localização — {{caminho_resolvido_do_AGENT.md}}
Finalidade — Aplicar identidade, responsabilidades, comportamento, limites, Memory e Skills do Agente.
Função — instruções
Leitura — Integral em cada execução oficial.

### Dados de entrada
[nexo]
natureza: referencia
[/nexo]

Recurso — {{nome_da_entrada}}
Localização — {{localização_da_entrada}}
Finalidade — {{uso_dos_dados}}
Função — dados
Leitura — Conteúdo necessário à atividade, após sua disponibilização.

## Comando executivo
Após concluir a preparação, realize a solicitação abaixo.

~~~nexo-solicitacao
{{conteúdo_original_do_Prompt_Text}}
~~~
````

## 5.7.3. Critérios de preenchimento e aplicação

O texto original é preservado com seus requisitos e sua sequência efetivamente solicitada. As referências ambientais e de Data aparecem quando pertinentes. O inventário completo de Memory e Skills não precisa ser repetido: o AGENT.md fornece essa declaração.

Referências adicionais no Prompt são possíveis e conservam o pertencimento dos recursos ao Agente. O comando pode exigir uma Skill específica, um resultado, formato, destino ou revisão. Essas exigências orientam a mobilização dos métodos disponíveis; não tornam o Prompt proprietário das habilidades.

A preparação termina antes da realização do comando. Os procedimentos selecionados são lidos antes das ações dependentes. A cerca do campo original deve ser compatível com seu conteúdo para preservar a fronteira literal. Caminhos precisam ser resolvíveis a partir do contexto efetivo.

## 13. Fichas de Prompt

<a id="prm-01"></a>

### PRM-01 — Determinação de execução

| Campo | Especificação |
|---|---|
| Identificador do componente | PRM-01 |
| Elemento proprietário | Prompt |
| Nome do componente | Determinação de execução |
| Título ou representação emitida | Execução — {{nome}} |
| Responsabilidade | Solicitar a realização como o Agente indicado. |
| Nível e ancestral | 1; ancestral: raiz do Prompt operacional. |
| Natureza efetiva | instrucao local. |
| Força e modo | obrigatorio local no núcleo; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Determinação de realizar a solicitação como Agente indicado após preparação aplicável. |
| Ocorrência e condição | Informação 1; núcleo emitido 1 por Prompt. |
| Dependências | Agente associado e solicitação original disponíveis para compor. |
| Campo do editor e forma de emissão | Editor/gerador recebe associações e texto original; emite núcleo e orientação de mobilização. |
| Variações admitidas | Nome de execução é variável; Prompt Text continua campo, não elemento adicional. |
| Exemplo de aceite e limite | Aceite: executar análise como Triagem. Limite: gerador não cria objetivo adicional ao texto fornecido. |

<a id="prm-02"></a>

### PRM-02 — Preparação contextual

| Campo | Especificação |
|---|---|
| Identificador do componente | PRM-02 |
| Elemento proprietário | Prompt |
| Nome do componente | Preparação contextual |
| Título ou representação emitida | Preparação contextual |
| Responsabilidade | Ordenar contexto, identidade, recursos do Agente e dados necessários. |
| Nível e ancestral | 2; ancestral: PRM-01. |
| Natureza efetiva | instrucao herdada de PRM-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo sequencia local no modelo preferido. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Preparação com leitura de identidade/Memory, descoberta de dependências, inspeção quando necessária e seleção progressiva. |
| Ocorrência e condição | 1 preparação no Prompt preferido; passos conforme A01, sem executar a tarefa durante a preparação. |
| Dependências | PRM-05 e recursos pertinentes; inspeção pode exigir seleção prévia de Skill de inspeção. |
| Campo do editor e forma de emissão | Gerador emite sequência do modelo de Prompt a partir das associações; campos ambientais e Data opcionais não viram referências inexistentes. |
| Variações admitidas | Documentos equivalentes com dependências explícitas são mapeados na migração; a tarefa mantém seu próprio percurso. |
| Exemplo de aceite e limite | Aceite: inspecionar formato antes de escolher método de análise. Limite: escolher definitivamente o método antes de uma informação indispensável recria A01. |

<a id="prm-03"></a>

### PRM-03 — Recursos associados

| Campo | Especificação |
|---|---|
| Identificador do componente | PRM-03 |
| Elemento proprietário | Prompt |
| Nome do componente | Recursos associados |
| Título ou representação emitida | Recursos associados |
| Responsabilidade | Agrupar apoio à preparação. |
| Nível e ancestral | 2; ancestral: PRM-01. |
| Natureza efetiva | instrucao herdada de PRM-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Agrupamento de referências que apoiam a preparação. |
| Ocorrência e condição | Grupo 1 na emissão preferida, pois PRM-05 existe; não exige prosa de preenchimento se tiver referências filhas. |
| Dependências | PRM-01; ancestrais de PRM-04/05/06 preservados. |
| Campo do editor e forma de emissão | Gerador emite contêiner com os filhos pertinentes, sem introduzir controle novo ou ordem de execução por posição. |
| Variações admitidas | Outras composições já válidas podem distribuir referências em grupos explicitamente definidos. |
| Exemplo de aceite e limite | Aceite: contêiner com apenas Agente. Limite: omitir grupo e manter filhos no ramo anterior altera ancestralidade. |

<a id="prm-04"></a>

### PRM-04 — Projeto e Local

| Campo | Especificação |
|---|---|
| Identificador do componente | PRM-04 |
| Elemento proprietário | Prompt |
| Nome do componente | Projeto e Local |
| Título ou representação emitida | Projeto e Local |
| Responsabilidade | Referenciar instruções ambientais aplicáveis. |
| Nível e ancestral | 3; ancestral: PRM-03. |
| Natureza efetiva | referencia local; destino instruções ambientais. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Recurso, Localização, Finalidade, Função e Leitura para cada contexto ambiental pertinente, com caminho resolvível. |
| Ocorrência e condição | Grupo 0..1; referências a Projeto 0..1 e Local 0..1 conforme arquitetura, perfil e necessidade de consulta. |
| Dependências | Contexto efetivo conhecido; se a necessidade existir e o caminho for desconhecido, registrar pendência. |
| Campo do editor e forma de emissão | Gerador inclui somente referências ambientais pertinentes, podendo reutilizar conteúdo já válido conforme Parser. REF-01–REF-13: Uma entrada por contexto aplicável, função instruções. |
| Variações admitidas | Ausência de um Local específico ou de consulta adicional não cria caminho fictício; informação ambiental pode vir do ambiente autorizado. |
| Exemplo de aceite e limite | Aceite: Projeto conhecido sem Local adicional. Limite: condição de presença desconhecida não autoriza omissão silenciosa. |

<a id="prm-05"></a>

### PRM-05 — Agente

| Campo | Especificação |
|---|---|
| Identificador do componente | PRM-05 |
| Elemento proprietário | Prompt |
| Nome do componente | Agente |
| Título ou representação emitida | Agente |
| Responsabilidade | Referenciar definição, Memory e conjunto de Skills declarados por ele. |
| Nível e ancestral | 3; ancestral: PRM-03. |
| Natureza efetiva | referencia local; destino instrucao. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Recurso, Localização, Finalidade, Função e Leitura; identificar o Agente que declara Memory e Skills e exigir leitura integral recorrente. |
| Ocorrência e condição | Referência 1 por Prompt oficial deste perfil. |
| Dependências | Agente associado; leitura integral e instruções da Memory antes da tarefa. |
| Campo do editor e forma de emissão | Gerador deriva associação e emite os cinco campos comuns; não copia inventário completo sem necessidade. REF-01–REF-13: Função instruções; nome do Agente em Recurso. |
| Variações admitidas | Referências adicionais a Skills no comando mantêm pertencimento ao Agente. |
| Exemplo de aceite e limite | Aceite: AGENT.md de Triagem com sua Memory e Skills. Limite: referências apenas no Prompt não substituem declaração dos recursos no Agente. |

<a id="prm-06"></a>

### PRM-06 — Dados

| Campo | Especificação |
|---|---|
| Identificador do componente | PRM-06 |
| Elemento proprietário | Prompt |
| Nome do componente | Dados |
| Título ou representação emitida | Dados de entrada |
| Responsabilidade | Localizar Data Arquivo necessário e sua finalidade. |
| Nível e ancestral | 3; ancestral: PRM-03. |
| Natureza efetiva | referencia local; destino dados. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Recurso, Localização, Finalidade, Função e Leitura por Data Arquivo de entrada necessário ao Prompt. |
| Ocorrência e condição | Entradas 0..n; grupo preferido 0..1 com 1..n entradas quando existirem conexões de entrada pertinentes. |
| Dependências | Arquivo consolidado antes do consumo; seleção pode depender de inspeção; futuros resultados não precisam existir antes do pipeline inteiro. |
| Campo do editor e forma de emissão | Gerador agrupa referências de entrada e preserva função informacional; não inclui Data destino como entrada por suposição. REF-01–REF-13: Função dados; respeitar disponibilidade. |
| Variações admitidas | A entrada do componente é repetida no corpo; nome do arquivo é instância, não novo tipo. |
| Exemplo de aceite e limite | Aceite: CSV produzido por Station anterior antes do consumo. Limite: Data Fluxo não recebe caminho de arquivo estático inventado. |

<a id="prm-07"></a>

### PRM-07 — Comando executivo

| Campo | Especificação |
|---|---|
| Identificador do componente | PRM-07 |
| Elemento proprietário | Prompt |
| Nome do componente | Comando executivo |
| Título ou representação emitida | Comando executivo |
| Responsabilidade | Preservar a solicitação original após a preparação. |
| Nível e ancestral | 2; ancestral: PRM-01. |
| Natureza efetiva | instrucao herdada de PRM-01; campo nexo-solicitacao. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Solicitação original integral, com requisitos e sequência fornecidos. |
| Ocorrência e condição | 1 campo original; seção emitida 1 no Prompt preferido. |
| Dependências | Preparação concluída antes da realização; leitura da solicitação integral orienta a própria preparação. |
| Campo do editor e forma de emissão | Gerador preserva conteúdo e usa cerca nexo-solicitacao de tamanho suficiente, sem reescrever a intenção. |
| Variações admitidas | Texto com títulos próprios permanece no campo; formato/destino expressamente pedidos continuam aplicáveis, métodos ficam nas Skills. |
| Exemplo de aceite e limite | Aceite: # Atividade e # Requisitos contidos no campo. Limite: não elevar títulos internos à árvore do chamador. |
