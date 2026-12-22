# 5.6. Tool

[Índice](../README.md) · [Regras de autoria](contrato.md) · [Exemplo preenchido](../exemplo/triagem.md)

**Fichas**  [TOL-01](#tol-01) · [TOL-02](#tol-02) · [TOL-03](#tol-03) · [TOL-04](#tol-04) · [TOL-05](#tol-05) · [TOL-06](#tol-06) · [TOL-07](#tol-07) · [TOL-08](#tol-08) · [TOL-09](#tol-09)

## 5.6.1. Função e componentes

Tool oferece uma operação executável vinculada à Skill responsável. Seu conteúdo de implementação conserva linguagem, assinatura e formato próprios. O esqueleto NEXO abaixo documenta o contrato de utilização e não impõe criar um arquivo Markdown adicional.

| Componente | Função | Formação no contrato |
|---|---|---|
| Operação e Skill responsável | Identificar a capacidade e o método que a utiliza | Núcleo `#`, instrucao |
| Entradas | Declarar parâmetros, tipos, obrigatoriedade e restrições | `##`, contrato instrucional |
| Condições | Definir dependências, pré-condições e tratamento de ausência | `##`, instrucao |
| Operação | Explicar como invocar e o que a implementação realiza | `##`, instrucao |
| Implementação | Localizar a capacidade executável | `###`, referencia |
| Retorno | Especificar estrutura e interpretação do resultado | `##`, contrato instrucional |
| Efeitos | Descrever alterações produzidas ou possíveis | `##`, conhecimento |
| Falhas | Explicar diagnóstico, significado e tratamento | `##`, instrucao |
| Exemplo | Ilustrar chamada e retorno | `###`, exemplo, quando pertinente |

## 5.6.2. Esqueleto completo

````markdown
# Tool — {{nome}}
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Utilize a operação {{operação}} conforme o procedimento da
Skill {{skill_responsável}} e o contrato abaixo.

## Entradas
{{parâmetros_tipos_obrigatoriedade_e_restrições}}

## Condições de execução
{{dependências_e_pré_condições}}

{{tratamento_quando_as_condições_não_estiverem_atendidas}}

## Operação
{{como_invocar_e_qual_ação_a_implementação_realiza}}

### Implementação
[nexo]
natureza: referencia
[/nexo]

Recurso — {{nome_da_implementação}}
Localização — {{caminho_ou_identificador_da_implementação}}
Finalidade — {{capacidade_executável}}
Função — implementação
Leitura — {{contrato_necessário_antes_do_uso}}

## Retorno
{{estrutura_tipos_e_significado_do_resultado}}

## Efeitos
[nexo]
natureza: conhecimento
[/nexo]

{{alterações_que_a_operação_pode_produzir}}

## Falhas previstas
{{erro_significado_e_tratamento_correspondente}}

### Exemplo de chamada e retorno
[nexo]
natureza: exemplo
[/nexo]

{{chamada_e_resultado_ilustrativos}}
````

## 5.6.3. Critérios de preenchimento e aplicação

O contrato precisa permitir ao método decidir se a operação pode ser usada e interpretar seu retorno. Uma assinatura tipada pode expressar parte desse contrato quando o mecanismo de execução a oferecer. A presença da descrição não comprova instalação, disponibilidade ou autorização.

O código é uma implementação distinta do texto instrucional. Blocos de código permanecem literais até que uma ação autorizada e uma capacidade disponível permitam executá-los. A Tool não assume a identidade do Agente. O pertencimento às Skills e os efeitos da operação devem permanecer claros, inclusive em operações que alteram Memory.

## 13. Fichas de Tool

<a id="tol-01"></a>

### TOL-01 — Operação e Skill responsável

| Campo | Especificação |
|---|---|
| Identificador do componente | TOL-01 |
| Elemento proprietário | Tool |
| Nome do componente | Operação e Skill responsável |
| Título ou representação emitida | Tool — {{nome}} |
| Responsabilidade | Identificar a capacidade e o método que a utiliza. |
| Nível e ancestral | 1; ancestral: raiz do contrato Tool ou representação nativa correspondente. |
| Natureza efetiva | instrucao local no contrato documental. |
| Força e modo | obrigatorio local no núcleo; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Operação identificada e Skill responsável por seu uso. |
| Ocorrência e condição | Informação 1; núcleo 1 quando contrato documental emitido; arquivo Markdown auxiliar 0..1, nunca obrigatório por si só. |
| Dependências | Skill responsável e capacidade declarada no ambiente/perfil. |
| Campo do editor e forma de emissão | Editor captura associação e operação; emite contrato no suporte apropriado, sem duplicar implementação por obrigação. |
| Variações admitidas | Assinatura/esquema nativo pode representar o contrato; o nome de operação não vira identidade de Agente. |
| Exemplo de aceite e limite | Aceite: contar.py utilizado por contar-pendencias. Limite: Tool não é habilidade direta que dispense a Skill responsável. |

<a id="tol-02"></a>

### TOL-02 — Entradas

| Campo | Especificação |
|---|---|
| Identificador do componente | TOL-02 |
| Elemento proprietário | Tool |
| Nome do componente | Entradas |
| Título ou representação emitida | Entradas |
| Responsabilidade | Declarar parâmetros, tipos, obrigatoriedade e restrições. |
| Nível e ancestral | 2; ancestral: TOL-01. |
| Natureza efetiva | instrucao herdada de TOL-01 no contrato documental. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Assinatura de entradas com tipos/restrições, inclusive o estado conhecido sem argumentos. |
| Ocorrência e condição | Informação 1; parâmetros 0..n; seção textual 0..1 se assinatura nativa já suficiente. |
| Dependências | TOL-01/TOL-04; argumentos atendem o contrato antes da chamada. |
| Campo do editor e forma de emissão | Editor oferece zero argumentos ou lista tipada; emite declaração suficiente em vez de campo vazio. |
| Variações admitidas | Operação sem argumentos recebe assinatura vazia explícita ou frase correspondente. |
| Exemplo de aceite e limite | Aceite: Entradas: sem argumentos. Limite: campo vazio não define se a operação exige parâmetros. |

<a id="tol-03"></a>

### TOL-03 — Condições

| Campo | Especificação |
|---|---|
| Identificador do componente | TOL-03 |
| Elemento proprietário | Tool |
| Nome do componente | Condições |
| Título ou representação emitida | Condições de execução |
| Responsabilidade | Definir dependências, pré-condições e tratamento de ausência. |
| Nível e ancestral | 2; ancestral: TOL-01. |
| Natureza efetiva | instrucao herdada de TOL-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Dependências e pré-condições relevantes, incluindo ausência declarada de condições adicionais quando conhecida. |
| Ocorrência e condição | Informação 1; seção 0..1 se coberta pelo contrato nativo ou instrução de uso. |
| Dependências | Disponibilidade, autorização e recursos necessários antes da operação. |
| Campo do editor e forma de emissão | Editor captura condições adicionais ou estado nenhuma adicional; desconhecimento permanece pendente quando necessário ao uso. |
| Variações admitidas | Condições do mecanismo autorizado não exigem repetir todo o ambiente em cada Tool. |
| Exemplo de aceite e limite | Aceite: leitura da fonte requer arquivo acessível. Limite: descrição de capacidade não comprova disponibilidade. |

<a id="tol-04"></a>

### TOL-04 — Operação

| Campo | Especificação |
|---|---|
| Identificador do componente | TOL-04 |
| Elemento proprietário | Tool |
| Nome do componente | Operação |
| Título ou representação emitida | Operação |
| Responsabilidade | Explicar como invocar e o que a implementação realiza. |
| Nível e ancestral | 2; ancestral: TOL-01. |
| Natureza efetiva | instrucao herdada de TOL-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Forma de invocação e significado da ação. |
| Ocorrência e condição | Informação 1; seção 0..1 quando declaração nativa ou corpo já a fornece. |
| Dependências | TOL-02/TOL-03/TOL-05; uso conforme procedimento da Skill responsável. |
| Campo do editor e forma de emissão | Editor captura chamada ou identificador da interface e ação; emite texto ou formato do contrato. |
| Variações admitidas | Operação por script, API ou capacidade nativa mantém o mesmo papel sem restringir linguagem. |
| Exemplo de aceite e limite | Aceite: chamar estado() para obter situação. Limite: não inventar interface a partir do nome da Tool. |

<a id="tol-05"></a>

### TOL-05 — Implementação

| Campo | Especificação |
|---|---|
| Identificador do componente | TOL-05 |
| Elemento proprietário | Tool |
| Nome do componente | Implementação |
| Título ou representação emitida | Implementação |
| Responsabilidade | Localizar a capacidade executável. |
| Nível e ancestral | 3; ancestral: TOL-04. |
| Natureza efetiva | referencia local; destino implementação executável. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Recurso, Localização, Finalidade, Função e Leitura; localizar a capacidade por caminho ou identificador resolvível. |
| Ocorrência e condição | Informação de implementação 1; referência 1 na emissão documental quando a capacidade é externa ao contrato. |
| Dependências | TOL-04; capacidade disponível e autorizada antes do uso. |
| Campo do editor e forma de emissão | Editor aceita caminho, operação nativa ou identificador de capacidade; emite referência ao suporte real. REF-01–REF-13: Função implementação; identificador resolvível em Localização. |
| Variações admitidas | Código incorporado ou assinatura nativa pode localizar a capacidade sem criar arquivo fictício; formato próprio preservado. |
| Exemplo de aceite e limite | Aceite: script da Skill ou operação nativa identificada. Limite: implementação é rótulo de função, não sexto valor de natureza. |

<a id="tol-06"></a>

### TOL-06 — Retorno

| Campo | Especificação |
|---|---|
| Identificador do componente | TOL-06 |
| Elemento proprietário | Tool |
| Nome do componente | Retorno |
| Título ou representação emitida | Retorno |
| Responsabilidade | Especificar estrutura e interpretação do resultado. |
| Nível e ancestral | 2; ancestral: TOL-01. |
| Natureza efetiva | instrucao herdada de TOL-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Estrutura e significado da saída/status, inclusive sem retorno útil quando esse for o contrato real. |
| Ocorrência e condição | Informação 1; seção 0..1 se contrato nativo já a expressa. |
| Dependências | Resultado observado após TOL-04; interpretação antes de decisão dependente. |
| Campo do editor e forma de emissão | Editor captura saída tipada, status ou ausência conhecida de valor; emite contrato suficiente. |
| Variações admitidas | Término/status pode ser informação de retorno sem payload adicional. |
| Exemplo de aceite e limite | Aceite: JSON com abertas e total. Limite: retorno desconhecido não pode ser tratado como sucesso. |

<a id="tol-07"></a>

### TOL-07 — Efeitos

| Campo | Especificação |
|---|---|
| Identificador do componente | TOL-07 |
| Elemento proprietário | Tool |
| Nome do componente | Efeitos |
| Título ou representação emitida | Efeitos |
| Responsabilidade | Descrever alterações produzidas ou possíveis. |
| Nível e ancestral | 2; ancestral: TOL-01. |
| Natureza efetiva | conhecimento local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Efeitos conhecidos sobre dados/estado ou declaração de leitura apenas/sem gravação. |
| Ocorrência e condição | Informação 1; seção 0..1 se já definida no contrato; efeitos de escrita podem ser zero. |
| Dependências | TOL-01/TOL-04; efeitos considerados antes de decidir uso ou repetição. |
| Campo do editor e forma de emissão | Editor distingue nenhuma gravação de efeito não informado; emite descrição factual. |
| Variações admitidas | Operação somente leitura não precisa inventar alteração de estado. |
| Exemplo de aceite e limite | Aceite: lê a fonte e emite texto, sem gravar arquivos. Limite: ausência de descrição não comprova ausência de efeito. |

<a id="tol-08"></a>

### TOL-08 — Falhas

| Campo | Especificação |
|---|---|
| Identificador do componente | TOL-08 |
| Elemento proprietário | Tool |
| Nome do componente | Falhas |
| Título ou representação emitida | Falhas previstas |
| Responsabilidade | Explicar diagnóstico, significado e tratamento. |
| Nível e ancestral | 2; ancestral: TOL-01. |
| Natureza efetiva | instrucao herdada de TOL-01. |
| Força e modo | obrigatorio herdado do núcleo instrucional ou padrão do Parser; modo ausente: padrão dos itens/listas, com dependências. |
| Controles previstos/admitidos | natureza conforme a ficha; forca/modo conforme a resolução acima; quando e ativo somente por decisão explícita de autoria, no ramo correto e com as regras vigentes. Sem controle duplicado. |
| Informação necessária | Diagnósticos e tratamento pertinente, ou declaração suficiente de erros propagados pelo mecanismo quando esse for o contrato conhecido. |
| Ocorrência e condição | Informação contratual 1; seção 0..1 se representada na assinatura, nos retornos ou na operação. |
| Dependências | TOL-04/TOL-06; resultado incerto é conferido antes de repetir ação com efeitos. |
| Campo do editor e forma de emissão | Editor captura mapa de falhas ou referência ao mecanismo definido; desconhecimento material mantém o contrato pendente. |
| Variações admitidas | Sem falha adicional especificada não significa impossibilidade garantida de falha. |
| Exemplo de aceite e limite | Aceite: código não zero e diagnóstico em stderr. Limite: repetir gravação incerta sem observar estado pode duplicar efeitos. |

<a id="tol-09"></a>

### TOL-09 — Exemplo

| Campo | Especificação |
|---|---|
| Identificador do componente | TOL-09 |
| Elemento proprietário | Tool |
| Nome do componente | Exemplo |
| Título ou representação emitida | Exemplo de chamada e retorno |
| Responsabilidade | Ilustrar chamada e retorno. |
| Nível e ancestral | 3; ancestral: TOL-08. |
| Natureza efetiva | exemplo local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Chamada e retorno ilustrativos que esclareçam o contrato. |
| Ocorrência e condição | Entradas 0..n; grupo 0..1 quando pertinente; manter ancestral preferido se emitido. |
| Dependências | TOL-08 e contrato suficiente; execução não é implicada pela ilustração. |
| Campo do editor e forma de emissão | Editor oferece pares de amostra e os delimita como exemplo. |
| Variações admitidas | Exemplo pode usar operação sem argumentos; não substitui assinatura ou implementação. |
| Exemplo de aceite e limite | Aceite: estado() retorna pronto como ilustração. Limite: exemplo não é resultado observado. |
