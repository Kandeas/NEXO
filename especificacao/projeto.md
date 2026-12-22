# 5.1. Projeto

[Índice](../README.md) · [Regras de autoria](contrato.md) · [Exemplo preenchido](../exemplo/triagem.md)

**Fichas**  [PRJ-01](#prj-01) · [PRJ-02](#prj-02) · [PRJ-03](#prj-03) · [PRJ-04](#prj-04) · [PRJ-05](#prj-05) · [PRJ-06](#prj-06)

## 5.1.1. Função e componentes

O conteúdo de Projeto estabelece finalidade e diretrizes compartilhadas no escopo geral. No perfil Codex, sua materialização é o AGENTS.md da raiz. O núcleo expressa o objetivo e as determinações fundamentais; a informação factual do domínio é separada para conservar sua função de conhecimento.

| Componente | Função | Formação no esqueleto |
|---|---|---|
| Finalidade e determinações | Explicar o sistema e orientar fundamentalmente o trabalho | Núcleo `#`, instrucao obrigatória |
| Contexto geral | Apresentar domínio, cenário e fatos pertinentes | `##`, conhecimento |
| Abrangência | Delimitar os trabalhos e recursos alcançados | `##`, instrucao herdada do núcleo |
| Diretrizes compartilhadas | Estabelecer condutas e decisões gerais | `##`, itens instrucionais combináveis |
| Referências das diretrizes | Sustentar a aplicação com recursos externos | `###`, referencia |
| Convenções | Definir vocabulário, nomenclatura e organização | `##`, instrucao, quando pertinente |

## 5.1.2. Esqueleto completo

````markdown
# Projeto — {{nome}}
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

{{finalidade_e_determinações_fundamentais_do_projeto}}

## Contexto geral
[nexo]
natureza: conhecimento
[/nexo]

{{domínio_cenário_e_informações_gerais_do_projeto}}

## Abrangência
{{trabalhos_recursos_e_situações_aos_quais_as_diretrizes_se_aplicam}}

## Diretrizes compartilhadas
- {{diretriz_geral}}
- {{diretriz_geral}}

### Referências das diretrizes
[nexo]
natureza: referencia
[/nexo]

Recurso — {{nome_do_recurso}}
Localização — {{localização}}
Finalidade — {{uso_do_recurso_na_tarefa}}
Função — {{função_controlada}}
Leitura — {{extensão_e_momento_da_consulta}}

## Convenções
- {{convenção_de_vocabulário_nomenclatura_ou_organização}}
````

## 5.1.3. Critérios de preenchimento e aplicação

O preenchimento precisa distinguir fatos de determinações. Uma afirmação de domínio pode contextualizar, enquanto uma diretriz exige ou restringe comportamento. O componente Abrangência deve permitir reconhecer onde as orientações valem. Referências específicas de Convenções devem ficar subordinadas a esse componente.

Procedimentos especializados reutilizáveis são mantidos nas Skills pertinentes. A existência do AGENTS.md e sua posição no projeto descrevem a intenção de materialização; o contexto efetivamente fornecido pela integração determina sua aplicação concreta.

## 13. Fichas de Projeto

<a id="prj-01"></a>

### PRJ-01 — Finalidade e determinações

| Campo | Especificação |
|---|---|
| Identificador do componente | PRJ-01 |
| Elemento proprietário | Projeto |
| Nome do componente | Finalidade e determinações |
| Título ou representação emitida | Projeto — {{nome}} |
| Responsabilidade | Explicar o sistema e orientar fundamentalmente o trabalho. |
| Nível e ancestral | 1; ancestral: raiz do recurso Projeto. |
| Natureza efetiva | instrucao local. |
| Força e modo | obrigatorio local no núcleo; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Nome da instância, finalidade e determinações fundamentais fornecidas pelo autor. |
| Ocorrência e condição | Informação 1; núcleo emitido 1 por Projeto. |
| Dependências | Nome e propósito antes da composição; aplicação no escopo autorizado. |
| Campo do editor e forma de emissão | Editor captura nome/finalidade; emite #, controle e corpo. |
| Variações admitidas | Nome é variável; conteúdo essencial pode reunir abrangência e diretrizes no corpo. |
| Exemplo de aceite e limite | Aceite: Projeto Chamados com finalidade e escopo no corpo. Limite: nome preenchido e finalidade desconhecida mantém autoria pendente. |

<a id="prj-02"></a>

### PRJ-02 — Contexto geral

| Campo | Especificação |
|---|---|
| Identificador do componente | PRJ-02 |
| Elemento proprietário | Projeto |
| Nome do componente | Contexto geral |
| Título ou representação emitida | Contexto geral |
| Responsabilidade | Apresentar domínio, cenário e fatos pertinentes. |
| Nível e ancestral | 2; ancestral: PRJ-01. |
| Natureza efetiva | conhecimento local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Fatos de domínio pertinentes; nenhum fato é inventado para completar a ficha. |
| Ocorrência e condição | Seção 0..1; presente quando há contexto factual separado necessário ou útil; fatos 1..n quando emitida. |
| Dependências | PRJ-01; fonte e pertinência antes de utilizar o conhecimento. |
| Campo do editor e forma de emissão | Editor oferece contexto factual; emite seção/controla natureza só se preenchido. |
| Variações admitidas | Descrição breve no corpo do núcleo é admitida se a função factual permanecer clara; fonte integral usa literal ou referência. |
| Exemplo de aceite e limite | Aceite: setor de atendimento descrito como conhecimento. Limite: colar título # externo sem contenção viola A02. |

<a id="prj-03"></a>

### PRJ-03 — Abrangência

| Campo | Especificação |
|---|---|
| Identificador do componente | PRJ-03 |
| Elemento proprietário | Projeto |
| Nome do componente | Abrangência |
| Título ou representação emitida | Abrangência |
| Responsabilidade | Delimitar os trabalhos e recursos alcançados. |
| Nível e ancestral | 2; ancestral: PRJ-01. |
| Natureza efetiva | instrucao herdada de PRJ-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Recursos, atividades ou circunstâncias alcançados pelas orientações do Projeto. |
| Ocorrência e condição | Informação 1; seção própria 0..1 quando a abrangência já está inequívoca no núcleo. |
| Dependências | PRJ-01; identificação do escopo antes da aplicação dependente. |
| Campo do editor e forma de emissão | Editor solicita abrangência ou aponta onde está no núcleo; emite ## apenas quando separada. |
| Variações admitidas | Abrangência no corpo preserva AC-01; um rótulo equivalente definido no contexto é admitido. |
| Exemplo de aceite e limite | Aceite: apenas os arquivos fornecidos neste projeto. Limite: escopo necessário indefinido deve ser solicitado, não inferido do título. |

<a id="prj-04"></a>

### PRJ-04 — Diretrizes compartilhadas

| Campo | Especificação |
|---|---|
| Identificador do componente | PRJ-04 |
| Elemento proprietário | Projeto |
| Nome do componente | Diretrizes compartilhadas |
| Título ou representação emitida | Diretrizes compartilhadas |
| Responsabilidade | Estabelecer condutas e decisões gerais. |
| Nível e ancestral | 2; ancestral: PRJ-01. |
| Natureza efetiva | instrucao herdada de PRJ-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Orientações gerais adicionais pertinentes, quando houver. |
| Ocorrência e condição | Grupo 0..1 com 1..n diretrizes ou descendentes relevantes; orientações essenciais podem estar no núcleo. |
| Dependências | PRJ-01; se PRJ-05 for emitido, manter este ancestral estrutural. |
| Campo do editor e forma de emissão | Editor oferece lista repetível de diretrizes e suas referências; omite grupo sem conteúdo nem descendentes. |
| Variações admitidas | Diretrizes podem ser expressas no corpo; referências não são deslocadas ao ramo Convenções se este grupo for omitido. |
| Exemplo de aceite e limite | Aceite: preservar dados de entrada. Limite: grupo sem conteúdo e sem filhos é omitido, preservando os demais ramos. |

<a id="prj-05"></a>

### PRJ-05 — Referências das diretrizes

| Campo | Especificação |
|---|---|
| Identificador do componente | PRJ-05 |
| Elemento proprietário | Projeto |
| Nome do componente | Referências das diretrizes |
| Título ou representação emitida | Referências das diretrizes |
| Responsabilidade | Sustentar a aplicação com recursos externos. |
| Nível e ancestral | 3; ancestral: PRJ-04. |
| Natureza efetiva | referencia local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Recurso, Localização, Finalidade, Função e Leitura para cada apoio às diretrizes. |
| Ocorrência e condição | Entradas 0..n; grupo preferido 0..1 com 1..n entradas se houver recursos pertinentes. |
| Dependências | PRJ-04 existente; consulta antes da ação dependente e por meio autorizado. |
| Campo do editor e forma de emissão | Editor repete entradas; emite título, natureza referencia e campos no corpo. REF-01–REF-13: Função conforme o uso de cada apoio. |
| Variações admitidas | Recurso é obrigatório no corpo; referência de Convenções tem ancestral PRJ-06 em composição explicitamente definida. |
| Exemplo de aceite e limite | Aceite: manual como instruções e base como dados, com leitura delimitada. Limite: caminho sem função suficiente precisa esclarecimento. |

<a id="prj-06"></a>

### PRJ-06 — Convenções

| Campo | Especificação |
|---|---|
| Identificador do componente | PRJ-06 |
| Elemento proprietário | Projeto |
| Nome do componente | Convenções |
| Título ou representação emitida | Convenções |
| Responsabilidade | Definir vocabulário, nomenclatura e organização. |
| Nível e ancestral | 2; ancestral: PRJ-01. |
| Natureza efetiva | instrucao herdada de PRJ-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Convenções de vocabulário, nomenclatura ou organização efetivamente definidas. |
| Ocorrência e condição | Grupo 0..1; 1..n convenções quando pertinente e preenchido. |
| Dependências | PRJ-01; compatibilidade com as determinações aplicáveis. |
| Campo do editor e forma de emissão | Editor oferece lista complementar; emite seção e itens preenchidos. |
| Variações admitidas | Convenções breves podem estar no corpo; equivalência de título conserva função instrucional. |
| Exemplo de aceite e limite | Aceite: nomes de estados preservados na saída. Limite: sem convenções particulares, não criar regras para preencher o grupo. |
