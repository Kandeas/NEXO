# 5.5. Skill

[Índice](../README.md) · [Regras de autoria](contrato.md) · [Exemplo preenchido](../exemplo/triagem.md)

**Fichas**  [SKL-01](#skl-01) · [SKL-02](#skl-02) · [SKL-03](#skl-03) · [SKL-04](#skl-04) · [SKL-05](#skl-05) · [SKL-06](#skl-06) · [SKL-07](#skl-07) · [SKL-08](#skl-08) · [SKL-09](#skl-09)

## 5.5.1. Função e componentes

Skill contém um método reutilizável. Sua descrição ajuda o Agente a selecionar a habilidade. O corpo define aplicação, requisitos, procedimento e conclusão. O perfil Codex usa SKILL.md com frontmatter YAML de identificação e descrição.

| Componente | Função | Formação no esqueleto |
|---|---|---|
| Identificação e descrição | Nomear a habilidade e indicar sua capacidade e pertinência | Frontmatter YAML do perfil Codex |
| Finalidade e determinações | Explicitar o objetivo do método | Núcleo `#`, instrucao obrigatória |
| Condições de aplicação | Estabelecer gatilhos, âmbito e critério de seleção | `##`, instrucao |
| Entradas e pré-requisitos | Declarar informações, recursos e tratamento de ausências | `##`, instrucao |
| Procedimento | Ordenar a realização do método | `##`, modo sequencia |
| Recursos e Tools | Apontar capacidades e apoio utilizados pelos passos | `###`, referencia |
| Variações e falhas | Definir condições de escolha e tratamentos | `##`, instrucao, quando pertinentes |
| Critérios de conclusão | Permitir reconhecer cumprimento do método | `##`, modo combinar |
| Exemplo | Ilustrar entrada, percurso ou resultado | `###`, exemplo, quando útil |

## 5.5.2. Esqueleto completo

````markdown
---
name: "{{identificador-da-skill}}"
description: "{{capacidade_oferecida_e_circunstância_de_utilização}}"
---

# Skill — {{nome}}
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

{{finalidade_e_determinações_fundamentais_do_método}}

## Condições de aplicação
{{gatilhos_escopo_e_critério_para_selecionar_a_habilidade}}

## Entradas e pré-requisitos
{{informações_recursos_e_dependências_necessários}}

{{tratamento_previsto_para_ausências_ou_incompatibilidades}}

## Procedimento
[nexo]
modo: sequencia
[/nexo]

1. {{ação_de_preparação}}
2. {{ação_de_realização}}
3. {{ação_de_verificação}}

### Recursos e Tools
[nexo]
natureza: referencia
[/nexo]

Recurso — {{nome_do_recurso_ou_Tool}}
Localização — {{localização}}
Finalidade — {{uso_do_recurso_na_tarefa}}
Função — {{função_controlada}}
Leitura — {{extensão_e_momento_da_consulta}}

## Variações e falhas previstas
{{condição_critério_de_escolha_e_tratamento_correspondente}}

## Critérios de conclusão
[nexo]
modo: combinar
[/nexo]

- {{condição_verificável_de_conclusão}}
- {{condição_verificável_de_conclusão}}

### Exemplo de aplicação
[nexo]
natureza: exemplo
[/nexo]

{{entrada_percurso_ou_resultado_ilustrativo}}
````

## 5.5.3. Critérios de preenchimento e aplicação

O frontmatter é consumido pelo perfil da plataforma, e o bloco NEXO organiza a interpretação do corpo. Valores preenchidos devem ser YAML válido. Chaves observadas em outras plataformas não são importadas automaticamente para esse perfil.

A seção Condições de aplicação descreve pertinência; sua posição não condiciona automaticamente seções pares. Um controle quando governa o ramo em que aparece. Pré-requisitos ausentes precisam ter tratamento compreensível; condicionar um procedimento não deve ocultar um impedimento que o método exige informar.

Uma Skill pode ser apenas instrucional. Quando possui Tool, seu procedimento explica o uso da operação. Critérios de conclusão correspondem ao método e às exigências aplicáveis; não criam revisão, persistência ou entrega universal para toda Station.

## 13. Fichas de Skill

<a id="skl-01"></a>

### SKL-01 — Identificação e descrição

| Campo | Especificação |
|---|---|
| Identificador do componente | SKL-01 |
| Elemento proprietário | Skill |
| Nome do componente | Identificação e descrição |
| Título ou representação emitida | frontmatter name e description; sem título Markdown |
| Responsabilidade | Nomear a habilidade e indicar sua capacidade e pertinência. |
| Nível e ancestral | metadado de perfil; ancestral: recurso Skill, antes de SKL-02. |
| Natureza efetiva | metadado do perfil, fora dos controles. |
| Força e modo | Não aplicáveis ao metadado YAML; o corpo resolve seus próprios controles. |
| Controles previstos/admitidos | Nenhum bloco [nexo] dentro do frontmatter; name e description pertencem ao perfil. |
| Informação necessária | Identificador e descrição da capacidade e pertinência no perfil Codex. |
| Ocorrência e condição | 1 bloco no perfil Codex, com 1 name e 1 description; outros perfis seguem representação correspondente. |
| Dependências | Perfil escolhido; serve à descoberta/seleção, não amplia autoridade por si só. |
| Campo do editor e forma de emissão | Editor captura os dois valores e emite YAML válido antes do corpo, com escapes adequados. |
| Variações admitidas | Formato nativo de outro perfil pode representar a mesma informação; não importar chaves de outra plataforma por analogia. |
| Exemplo de aceite e limite | Aceite: name contar-pendencias e descrição de seu uso. Limite: frontmatter não é bloco [nexo]. |

<a id="skl-02"></a>

### SKL-02 — Finalidade e determinações

| Campo | Especificação |
|---|---|
| Identificador do componente | SKL-02 |
| Elemento proprietário | Skill |
| Nome do componente | Finalidade e determinações |
| Título ou representação emitida | Skill — {{nome}} |
| Responsabilidade | Explicitar o objetivo do método. |
| Nível e ancestral | 1; ancestral: raiz do corpo Skill. |
| Natureza efetiva | instrucao local. |
| Força e modo | obrigatorio local no núcleo; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Finalidade do método e determinações fundamentais. |
| Ocorrência e condição | Informação 1; núcleo emitido 1 por Skill. |
| Dependências | Identidade da habilidade e método a realizar. |
| Campo do editor e forma de emissão | Editor captura finalidade; emite # e controle instrucional após metadados. |
| Variações admitidas | O nome de apresentação pode diferir do identificador do perfil, com correspondência explícita. |
| Exemplo de aceite e limite | Aceite: contar pendências abertas com retorno verificável. Limite: o nome sozinho não define o método. |

<a id="skl-03"></a>

### SKL-03 — Condições de aplicação

| Campo | Especificação |
|---|---|
| Identificador do componente | SKL-03 |
| Elemento proprietário | Skill |
| Nome do componente | Condições de aplicação |
| Título ou representação emitida | Condições de aplicação |
| Responsabilidade | Estabelecer gatilhos, âmbito e critério de seleção. |
| Nível e ancestral | 2; ancestral: SKL-02. |
| Natureza efetiva | instrucao herdada de SKL-02. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Gatilhos, âmbito e critério de pertinência do método; aplicabilidade geral no escopo pode ser explicitada. |
| Ocorrência e condição | Informação 1; seção 0..1 se a condição já estiver clara no núcleo. |
| Dependências | Solicitação e informações relevantes à escolha; inspeção pode preceder a seleção definitiva. |
| Campo do editor e forma de emissão | Editor solicita critério ou sua expressão no núcleo; emite seção quando separada. |
| Variações admitidas | Condição textual não precisa virar quando; quando local em outro ramo não passa a controlar seções pares. |
| Exemplo de aceite e limite | Aceite: para CSV de chamados. Limite: critério desconhecido que afeta a escolha mantém seleção pendente. |

<a id="skl-04"></a>

### SKL-04 — Entradas e pré-requisitos

| Campo | Especificação |
|---|---|
| Identificador do componente | SKL-04 |
| Elemento proprietário | Skill |
| Nome do componente | Entradas e pré-requisitos |
| Título ou representação emitida | Entradas e pré-requisitos |
| Responsabilidade | Declarar informações, recursos e tratamento de ausências. |
| Nível e ancestral | 2; ancestral: SKL-02. |
| Natureza efetiva | instrucao herdada de SKL-02. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Entradas ou dependências que o método realmente exige e tratamento de sua ausência. |
| Ocorrência e condição | Grupo 0..1; quando o método exige entradas/precondições, informação 1..n aqui ou no procedimento; método sem requisito adicional pode omitir ou declarar isso. |
| Dependências | SKL-03/SKL-05; recursos disponíveis antes de seu consumo, não antes de todo pipeline. |
| Campo do editor e forma de emissão | Editor condiciona lista de entradas e precondições ao método; não cria campo vazio para método simples. |
| Variações admitidas | Nenhuma entrada externa é estado conhecido distinto de informação necessária desconhecida. |
| Exemplo de aceite e limite | Aceite: texto já fornecido pela tarefa; nenhuma Tool. Limite: método que depende de CSV não pode esconder sua ausência omitindo o grupo. |

<a id="skl-05"></a>

### SKL-05 — Procedimento

| Campo | Especificação |
|---|---|
| Identificador do componente | SKL-05 |
| Elemento proprietário | Skill |
| Nome do componente | Procedimento |
| Título ou representação emitida | Procedimento |
| Responsabilidade | Ordenar a realização do método. |
| Nível e ancestral | 2; ancestral: SKL-02. |
| Natureza efetiva | instrucao herdada de SKL-02. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo sequencia local no modelo preferido. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Ações e decisões suficientes para realizar o método. |
| Ocorrência e condição | 1 procedimento com 1..n ações; forma e sequência seguem o método declarado. |
| Dependências | Pré-requisitos de cada ação, consultas e condições; preservar seleção progressiva. |
| Campo do editor e forma de emissão | Editor captura passos; modelo preferido emite modo sequencia e lista ordenada. |
| Variações admitidas | Método sem ordem pode usar combinar por decisão explícita de autoria; não impor sequência a documentos válidos que definem combinação. |
| Exemplo de aceite e limite | Aceite: consultar entrada, apurar, conferir. Limite: não executar ação dependente antes de obter sua entrada. |

<a id="skl-06"></a>

### SKL-06 — Recursos e Tools

| Campo | Especificação |
|---|---|
| Identificador do componente | SKL-06 |
| Elemento proprietário | Skill |
| Nome do componente | Recursos e Tools |
| Título ou representação emitida | Recursos e Tools |
| Responsabilidade | Apontar capacidades e apoio utilizados pelos passos. |
| Nível e ancestral | 3; ancestral: SKL-05. |
| Natureza efetiva | referencia local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Recurso, Localização, Finalidade, Função e Leitura para cada recurso utilizado, inclusive Tools. |
| Ocorrência e condição | Entradas 0..n; grupo 0..1 com 1..n entradas quando método tem recursos associados. |
| Dependências | SKL-05; Tool usada pela Skill responsável e recurso consultado antes da ação dependente. |
| Campo do editor e forma de emissão | Editor oferece recursos repetíveis com tipo documental de função; emite referência, não novas chaves. REF-01–REF-13: Para capacidade executável, implementação. Após Leitura, Contrato e Execução, nessa ordem, se declarados. |
| Variações admitidas | Habilidade inteiramente instrucional pode ter zero Tools e zero referências adicionais. |
| Exemplo de aceite e limite | Aceite: Skill formatar sem Tool e Skill contar com script. Limite: presença no catálogo não comprova instalação da operação. |

<a id="skl-07"></a>

### SKL-07 — Variações e falhas

| Campo | Especificação |
|---|---|
| Identificador do componente | SKL-07 |
| Elemento proprietário | Skill |
| Nome do componente | Variações e falhas |
| Título ou representação emitida | Variações e falhas previstas |
| Responsabilidade | Definir condições de escolha e tratamentos. |
| Nível e ancestral | 2; ancestral: SKL-02. |
| Natureza efetiva | instrucao herdada de SKL-02. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Condição, critério de escolha e tratamento de variações/falhas pertinentes conhecidas. |
| Ocorrência e condição | Grupo 0..1; informações necessárias ao método aparecem aqui ou nos passos; sem variações adicionais, omitir. |
| Dependências | SKL-05 e contrato dos recursos; não inventar tratamentos de efeitos desconhecidos. |
| Campo do editor e forma de emissão | Editor oferece pares condição/tratamento; exige esclarecimento de caso conhecido que bloqueia o método. |
| Variações admitidas | Tratamento no próprio procedimento é suficiente; não exigir catálogo exaustivo de toda falha hipotética. |
| Exemplo de aceite e limite | Aceite: arquivo ausente informa impedimento. Limite: lista de alternativas incompatíveis sem critério não permite escolha definida. |

<a id="skl-08"></a>

### SKL-08 — Critérios de conclusão

| Campo | Especificação |
|---|---|
| Identificador do componente | SKL-08 |
| Elemento proprietário | Skill |
| Nome do componente | Critérios de conclusão |
| Título ou representação emitida | Critérios de conclusão |
| Responsabilidade | Permitir reconhecer cumprimento do método. |
| Nível e ancestral | 2; ancestral: SKL-02. |
| Natureza efetiva | instrucao herdada de SKL-02. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo combinar local no modelo preferido. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Resultado reconhecível e condições verificáveis necessárias ao método. |
| Ocorrência e condição | Informação 1..n; grupo 0..1 se critérios já forem inequívocos no corpo/procedimento; manter grupo se SKL-09 for emitido sob ele. |
| Dependências | SKL-05; observar resultados antes de afirmar conclusão. |
| Campo do editor e forma de emissão | Editor captura critérios ou os identifica no método; seção separada emite modo combinar. |
| Variações admitidas | Método simples pode ter um único critério; não exigir teste de software, revisão ou persistência em toda Skill. |
| Exemplo de aceite e limite | Aceite: linha de resumo corresponde à contagem validada. Limite: emitir chamada não equivale a observar sucesso. |

<a id="skl-09"></a>

### SKL-09 — Exemplo

| Campo | Especificação |
|---|---|
| Identificador do componente | SKL-09 |
| Elemento proprietário | Skill |
| Nome do componente | Exemplo |
| Título ou representação emitida | Exemplo de aplicação |
| Responsabilidade | Ilustrar entrada, percurso ou resultado. |
| Nível e ancestral | 3; ancestral: SKL-08. |
| Natureza efetiva | exemplo local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Entrada, percurso ou resultado que ilustre o método. |
| Ocorrência e condição | Entradas 0..n; grupo 0..1 com 1..n exemplos quando úteis. |
| Dependências | SKL-08 na árvore preferida; cercas preservam conteúdo externo. |
| Campo do editor e forma de emissão | Editor oferece ilustrações repetíveis e emite natureza exemplo. |
| Variações admitidas | Amostra pode ser referência ou literal; outro ancestral de apoio exige composição explicitamente mapeada. |
| Exemplo de aceite e limite | Aceite: resultado ilustrativo de resumo. Limite: não reanexar o exemplo à seção Falhas após omitir Critérios. |
