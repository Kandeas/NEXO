# 5.2. Local

[Índice](../README.md) · [Regras de autoria](contrato.md) · [Exemplo preenchido](../exemplo/triagem.md)

**Fichas**  [LOC-01](#loc-01) · [LOC-02](#loc-02) · [LOC-03](#loc-03) · [LOC-04](#loc-04) · [LOC-05](#loc-05)

## 5.2.1. Função e componentes

O conteúdo de Local particulariza o ambiente de trabalho dentro do Projeto. No perfil Codex, usa AGENTS.md no diretório correspondente. A raia expressa pertencimento contextual; o diretório efetivo e os recursos fornecidos ao Operador condicionam a aplicação das orientações.

| Componente | Função | Formação no esqueleto |
|---|---|---|
| Finalidade contextual | Estabelecer o papel do ambiente na atividade | Núcleo `#`, instrucao obrigatória |
| Ambiente de trabalho | Identificar diretório e características do módulo | `##`, conhecimento |
| Abrangência | Delimitar circunstâncias de aplicação | `##`, instrucao |
| Instruções locais | Particularizar a conduta no contexto efetivo | `##`, instrucao |
| Recursos locais | Apontar apoio necessário às orientações | `###`, referencia |

## 5.2.2. Esqueleto completo

````markdown
# Local — {{nome}}
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

{{finalidade_e_determinações_fundamentais_do_contexto_local}}

## Ambiente de trabalho
[nexo]
natureza: conhecimento
[/nexo]

Diretório — {{diretório_correspondente}}
Contexto — {{características_do_ambiente_ou_módulo}}

## Abrangência
{{atividades_recursos_e_circunstâncias_sujeitos_às_instruções_locais}}

## Instruções locais
- {{orientação_específica}}
- {{orientação_específica}}

### Recursos locais
[nexo]
natureza: referencia
[/nexo]

Recurso — {{nome_do_recurso}}
Localização — {{localização}}
Finalidade — {{uso_do_recurso_na_tarefa}}
Função — {{função_controlada}}
Leitura — {{extensão_e_momento_da_consulta}}
````

## 5.2.3. Critérios de preenchimento e aplicação

O ambiente precisa ser identificável e seus caminhos devem ser resolvíveis. Um recurso pode estar fora do diretório do Local; a referência deve continuar inequívoca. A presença de vários Locais no desenho não significa aplicação simultânea de todos os AGENTS.md.

Local não troca a identidade fixa do Agente. Orientações específicas compatíveis desenvolvem o contexto geral. Contradições reais exigem o tratamento de autoridade, escopo e combinação definido pelo Parser.

## 13. Fichas de Local

<a id="loc-01"></a>

### LOC-01 — Finalidade contextual

| Campo | Especificação |
|---|---|
| Identificador do componente | LOC-01 |
| Elemento proprietário | Local |
| Nome do componente | Finalidade contextual |
| Título ou representação emitida | Local — {{nome}} |
| Responsabilidade | Estabelecer o papel do ambiente na atividade. |
| Nível e ancestral | 1; ancestral: raiz do recurso Local. |
| Natureza efetiva | instrucao local. |
| Força e modo | obrigatorio local no núcleo; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Nome e finalidade do contexto de trabalho. |
| Ocorrência e condição | Informação 1; núcleo emitido 1 por Local declarado. |
| Dependências | Contexto/raia associado e identificação do Local efetivo. |
| Campo do editor e forma de emissão | Editor captura nome/finalidade; emite núcleo e controle instrucional. |
| Variações admitidas | Nome da instância é variável; caminho pertence ao perfil e ao componente LOC-02. |
| Exemplo de aceite e limite | Aceite: Local Análise operacional. Limite: vários Locais desenhados não tornam todos efetivos simultaneamente. |

<a id="loc-02"></a>

### LOC-02 — Ambiente de trabalho

| Campo | Especificação |
|---|---|
| Identificador do componente | LOC-02 |
| Elemento proprietário | Local |
| Nome do componente | Ambiente de trabalho |
| Título ou representação emitida | Ambiente de trabalho |
| Responsabilidade | Identificar diretório e características do módulo. |
| Nível e ancestral | 2; ancestral: LOC-01. |
| Natureza efetiva | conhecimento local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Identificador do ambiente; no perfil Codex, diretório efetivo resolvido e características necessárias. |
| Ocorrência e condição | Informação de identificação 1; seção 0..1 se essa informação já está clara no corpo; características adicionais 0..n. |
| Dependências | LOC-01 e perfil selecionado; resolução antes de depender de recursos relativos. |
| Campo do editor e forma de emissão | Editor solicita ambiente e, no Codex, diretório; emite campos factuais ou os reúne no contexto do núcleo. |
| Variações admitidas | Outro perfil usa identificação equivalente de contexto sem impor caminho de sistema de arquivos universal. |
| Exemplo de aceite e limite | Aceite: /projeto/analise com dado em /projeto/dados/base.csv. Limite: base ambígua de caminho relativo permanece pendente. |

<a id="loc-03"></a>

### LOC-03 — Abrangência

| Campo | Especificação |
|---|---|
| Identificador do componente | LOC-03 |
| Elemento proprietário | Local |
| Nome do componente | Abrangência |
| Título ou representação emitida | Abrangência |
| Responsabilidade | Delimitar circunstâncias de aplicação. |
| Nível e ancestral | 2; ancestral: LOC-01. |
| Natureza efetiva | instrucao herdada de LOC-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Circunstâncias e atividades sujeitas às instruções locais. |
| Ocorrência e condição | Informação 1; seção 0..1 quando já expressa no corpo. |
| Dependências | LOC-01/LOC-02; aplicação apenas ao contexto efetivo correspondente. |
| Campo do editor e forma de emissão | Editor captura escopo ou sua localização no núcleo; emite a seção se separada. |
| Variações admitidas | O diretório identificado pode ajudar a definir o escopo, sem substituir uma delimitação material ainda necessária. |
| Exemplo de aceite e limite | Aceite: execuções realizadas no módulo análise. Limite: um caminho conhecido não prova que todas as atividades estejam em seu escopo. |

<a id="loc-04"></a>

### LOC-04 — Instruções locais

| Campo | Especificação |
|---|---|
| Identificador do componente | LOC-04 |
| Elemento proprietário | Local |
| Nome do componente | Instruções locais |
| Título ou representação emitida | Instruções locais |
| Responsabilidade | Particularizar a conduta no contexto efetivo. |
| Nível e ancestral | 2; ancestral: LOC-01. |
| Natureza efetiva | instrucao herdada de LOC-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Orientações específicas do ambiente, quando necessárias além do núcleo. |
| Ocorrência e condição | Grupo 0..1 com 1..n orientações ou descendentes relevantes. |
| Dependências | LOC-01; se LOC-05 for emitido, manter seu ancestral estrutural. |
| Campo do editor e forma de emissão | Editor oferece instruções repetíveis; gera somente grupo com conteúdo ou filhos. |
| Variações admitidas | Informação pertinente pode estar no corpo; a omissão não troca a identidade do Agente. |
| Exemplo de aceite e limite | Aceite: usar caminhos absolutos do exemplo. Limite: grupo sem orientações nem recursos é omitido. |

<a id="loc-05"></a>

### LOC-05 — Recursos locais

| Campo | Especificação |
|---|---|
| Identificador do componente | LOC-05 |
| Elemento proprietário | Local |
| Nome do componente | Recursos locais |
| Título ou representação emitida | Recursos locais |
| Responsabilidade | Apontar apoio necessário às orientações. |
| Nível e ancestral | 3; ancestral: LOC-04. |
| Natureza efetiva | referencia local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Recurso, Localização, Finalidade, Função e Leitura para cada recurso das instruções locais. |
| Ocorrência e condição | Entradas 0..n; grupo 0..1 com 1..n entradas quando houver recurso pertinente. |
| Dependências | LOC-04; recurso pode estar fora do diretório, desde que resolvível. |
| Campo do editor e forma de emissão | Editor admite endereços externos ao Local e repete entradas com natureza referencia. REF-01–REF-13: Separar nome e localização, inclusive para diretórios. |
| Variações admitidas | Caminho absoluto ou base relativa declarada; localização não muda pertencimento por si só. |
| Exemplo de aceite e limite | Aceite: /projeto/dados/base.csv como dados. Limite: omitir LOC-04 não autoriza anexar a referência ao ramo anterior. |
