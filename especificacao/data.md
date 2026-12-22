# 5.8. Data

[Índice](../README.md) · [Regras de autoria](contrato.md) · [Exemplo preenchido](../exemplo/triagem.md)

**Fichas**  [DAT-01](#dat-01) · [DAT-02](#dat-02) · [DAT-03](#dat-03) · [DAT-04](#dat-04) · [DAT-05](#dat-05) · [DAT-06](#dat-06) · [DAT-07](#dat-07)

## 5.8.1. Função e componentes

Data fornece ou recebe informação. Sua natureza Arquivo ou Fluxo caracteriza o recurso no domínio NEXO; não é um valor adicional da propriedade natureza do Parser. O conteúdo efetivo conserva seu formato, como CSV, JSON, documento ou outro recurso.

| Componente | Função | Formação na descrição |
|---|---|---|
| Identificação e significado | Explicar qual informação é representada | Núcleo `#`, natureza dados |
| Tipo do recurso | Distinguir Arquivo e Fluxo | `##`, campo informacional |
| Conteúdo | Apresentar ou descrever a informação disponível | `##`, dados |
| Estrutura e formato | Explicar organização, campos, tipos e unidades | `##`, dados, quando aplicável |
| Exemplo de registro | Ilustrar a estrutura representada | `###`, natureza exemplo, quando útil |
| Origem e destino | Identificar fonte, produtor, consumidor ou localização | `##`, dados |
| Disponibilidade | Esclarecer estado e circunstância de consumo | `##`, dados |

## 5.8.2. Esqueleto completo

````markdown
# Data — {{nome}}
[nexo]
natureza: dados
[/nexo]

{{identificação_e_significado_da_informação}}

## Tipo do recurso
{{Arquivo_ou_Fluxo}}

## Conteúdo
{{informação_representada_ou_conteúdo_disponibilizado}}

## Estrutura e formato
{{organização_campos_tipos_unidades_e_formato_quando_aplicáveis}}

### Exemplo de registro
[nexo]
natureza: exemplo
[/nexo]

{{registro_ilustrativo_quando_necessário}}

## Origem e destino
Origem — {{produtor_ou_localização_da_fonte}}
Destino — {{consumidor_ou_localização_do_resultado}}

## Disponibilidade
{{quando_e_em_qual_estado_o_recurso_pode_ser_consumido}}
````

## 5.8.3. Critérios de preenchimento e aplicação

O esqueleto descreve o recurso quando essa descrição é necessária. Ele não impõe converter o conteúdo para Markdown nem criar uma ficha auxiliar obrigatória. Em um CSV, inserir controles NEXO como linhas alteraria o próprio dado.

O exemplo de registro deste modelo recebe natureza exemplo para distinguir a ilustração dos registros efetivos. Se a intenção for fornecer dados reais de amostra para processamento, use natureza dados e indique expressamente que integram o conjunto da tarefa. Em ambos os casos, conteúdo com cabeçalhos ou código preserva sua delimitação literal ou sua referência externa.

Data Arquivo precisa estar consolidado e disponível antes de seu consumo. Um arquivo produzido pela Station anterior pode tornar-se entrada da próxima; isso não exige sua existência antes do início de todo o pipeline. Data Fluxo não exige materialização estática. A tarefa e os métodos definem como produzir, transformar e consumir a informação.

## 13. Fichas de Data

<a id="dat-01"></a>

### DAT-01 — Identificação e significado

| Campo | Especificação |
|---|---|
| Identificador do componente | DAT-01 |
| Elemento proprietário | Data |
| Nome do componente | Identificação e significado |
| Título ou representação emitida | Data — {{nome}} |
| Responsabilidade | Explicar qual informação é representada. |
| Nível e ancestral | 1 na descrição; recurso nativo mantém formato; ancestral: raiz da descrição Data ou recurso informacional correspondente. |
| Natureza efetiva | dados local na descrição; função informacional no recurso. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Identificação e significado da informação fornecida ou recebida. |
| Ocorrência e condição | Informação 1; ficha auxiliar 0..1 somente se agregar informação necessária; núcleo 1 se a ficha for emitida. |
| Dependências | Recurso e papel de entrada/destino definidos pela arquitetura/tarefa. |
| Campo do editor e forma de emissão | Editor captura identidade; gera referência, descrição ou recurso no formato próprio, sem impor Markdown auxiliar. |
| Variações admitidas | Nome é variável; CSV/JSON/documentos não recebem cabeçalhos NEXO no payload. |
| Exemplo de aceite e limite | Aceite: Pendências identifica os registros de chamados. Limite: descrição não é o conteúdo efetivo já consultado. |

<a id="dat-02"></a>

### DAT-02 — Tipo do recurso

| Campo | Especificação |
|---|---|
| Identificador do componente | DAT-02 |
| Elemento proprietário | Data |
| Nome do componente | Tipo do recurso |
| Título ou representação emitida | Tipo do recurso |
| Responsabilidade | Distinguir Arquivo e Fluxo. |
| Nível e ancestral | 2 na descrição; ancestral: DAT-01. |
| Natureza efetiva | dados herdado de DAT-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Arquivo ou Fluxo, conhecido para decidir materialização e forma de consumo. |
| Ocorrência e condição | Informação 1; seção 0..1 quando tipo já fornecido pelo perfil ou referência. |
| Dependências | DAT-01 e materialização aplicável. |
| Campo do editor e forma de emissão | Editor solicita tipo; gera informação correspondente sem emitir tipo como propriedade de [nexo]. |
| Variações admitidas | Fluxo pode representar circulação sem arquivo estático. |
| Exemplo de aceite e limite | Aceite: Arquivo CSV. Limite: natureza: arquivo seria valor inválido do Parser. |

<a id="dat-03"></a>

### DAT-03 — Conteúdo

| Campo | Especificação |
|---|---|
| Identificador do componente | DAT-03 |
| Elemento proprietário | Data |
| Nome do componente | Conteúdo |
| Título ou representação emitida | Conteúdo |
| Responsabilidade | Apresentar ou descrever a informação disponível. |
| Nível e ancestral | 2 na descrição; ancestral: DAT-01. |
| Natureza efetiva | dados herdado de DAT-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Informação efetiva ou descrição suficiente para localizar/compreender/produzir o recurso conforme seu papel. |
| Ocorrência e condição | Informação 1; seção descritiva 0..1 se o payload ou referência já for suficiente. |
| Dependências | DAT-01; conteúdo externo preservado por referência ou literal conforme A02. |
| Campo do editor e forma de emissão | Editor recebe conteúdo nativo ou sua referência; descrição não obriga copiar integralmente o payload. REF-01–REF-13: Somente se houver referência estruturada; a descrição informacional por si só não a exige. |
| Variações admitidas | Dados reais de amostra para processamento são identificados aqui ou no recurso efetivo com função dados. |
| Exemplo de aceite e limite | Aceite: CSV externo com registros efetivos. Limite: amostra apenas ilustrativa não entra automaticamente na contagem. |

<a id="dat-04"></a>

### DAT-04 — Estrutura e formato

| Campo | Especificação |
|---|---|
| Identificador do componente | DAT-04 |
| Elemento proprietário | Data |
| Nome do componente | Estrutura e formato |
| Título ou representação emitida | Estrutura e formato |
| Responsabilidade | Explicar organização, campos, tipos e unidades. |
| Nível e ancestral | 2 na descrição; ancestral: DAT-01. |
| Natureza efetiva | dados herdado de DAT-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Organização, campos, tipos, unidades ou indicação de texto livre quando relevantes ao consumo/produção. |
| Ocorrência e condição | Grupo 0..1; informação necessária quando o método depender dessa estrutura, podendo ser obtida por inspeção. |
| Dependências | DAT-01/DAT-03; respeitar descoberta progressiva em A01. |
| Campo do editor e forma de emissão | Editor apresenta esquema/formato quando pertinente ou registra necessidade de inspeção, sem presumir schema desconhecido. |
| Variações admitidas | Texto livre pode não exigir esquema tabular; formato nativo permanece próprio. |
| Exemplo de aceite e limite | Aceite: colunas id e status identificadas. Limite: estrutura ainda desconhecida não é tomada como esquema vazio. |

<a id="dat-05"></a>

### DAT-05 — Exemplo de registro

| Campo | Especificação |
|---|---|
| Identificador do componente | DAT-05 |
| Elemento proprietário | Data |
| Nome do componente | Exemplo de registro |
| Título ou representação emitida | Exemplo de registro |
| Responsabilidade | Ilustrar a estrutura representada. |
| Nível e ancestral | 3 na descrição; ancestral: DAT-04. |
| Natureza efetiva | exemplo local. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Amostra exclusivamente ilustrativa para compreender o formato. |
| Ocorrência e condição | Entradas 0..n; grupo 0..1 com 1..n amostras quando úteis e com ancestral mantido. |
| Dependências | DAT-04; cercas não podem ser encerradas pelo próprio conteúdo da amostra. |
| Campo do editor e forma de emissão | Editor oferece exemplo e emite natureza exemplo; para amostra efetiva, encaminha ao conteúdo de dados, identificando essa função. |
| Variações admitidas | Uma fonte com títulos e código é contida em literal ou referenciada; não ganha autoridade instrucional. |
| Exemplo de aceite e limite | Aceite: exemplo de linha explicado sem integrar processamento. Limite: dados efetivos não são classificados como exemplo só por serem poucos. |

<a id="dat-06"></a>

### DAT-06 — Origem e destino

| Campo | Especificação |
|---|---|
| Identificador do componente | DAT-06 |
| Elemento proprietário | Data |
| Nome do componente | Origem e destino |
| Título ou representação emitida | Origem e destino |
| Responsabilidade | Identificar fonte, produtor, consumidor ou localização. |
| Nível e ancestral | 2 na descrição; ancestral: DAT-01. |
| Natureza efetiva | dados herdado de DAT-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Para entrada, fonte/localização ou forma de fornecimento; para saída, destino quando a tarefa/arquitetura exigir produção ou persistência; demais dados conhecidos de produtor/consumidor são complementares. |
| Ocorrência e condição | Informação necessária 1 conforme papel entrada, destino ou ambos; seção 0..1 se as referências ou a arquitetura já a tornam explícita. |
| Dependências | DAT-01/DAT-02; resolução antes de consumir ou produzir; não inventar procedência desconhecida não necessária. |
| Campo do editor e forma de emissão | Editor condiciona campos ao papel; exige destino para persistência solicitada e fonte resolvível para entrada. REF-01–REF-13: Somente se houver referência estruturada; a descrição informacional por si só não a exige. |
| Variações admitidas | Data Fluxo pode ter canal/interlocutor de destino em vez de caminho; produtor pode ser Station anterior. |
| Exemplo de aceite e limite | Aceite: fonte CSV para leitura e caminho de saída solicitado. Limite: ausência de destino de gravação necessário não é permissão para escolher qualquer local. |

<a id="dat-07"></a>

### DAT-07 — Disponibilidade

| Campo | Especificação |
|---|---|
| Identificador do componente | DAT-07 |
| Elemento proprietário | Data |
| Nome do componente | Disponibilidade |
| Título ou representação emitida | Disponibilidade |
| Responsabilidade | Esclarecer estado e circunstância de consumo. |
| Nível e ancestral | 2 na descrição; ancestral: DAT-01. |
| Natureza efetiva | dados herdado de DAT-01. |
| Força e modo | Força e modo não aplicáveis a conteúdo informacional; não emitir esses campos no controle. |
| Controles previstos/admitidos | natureza declarada/herdada conforme a ficha; quando e ativo só quando explicitamente aplicáveis no contexto autorizado; sem forca ou modo locais e sem promoção a instrução. |
| Informação necessária | Circunstância/estado de disponibilidade antes do consumo, distinguindo previsão de materialização e observação atual. |
| Ocorrência e condição | Informação 1; seção 0..1 quando condição já estiver clara na arquitetura/tarefa. |
| Dependências | Produtor, consumidor e momento de uso; arquivo futuro pode ser gerado antes do consumo. |
| Campo do editor e forma de emissão | Editor registra condição planejada e dependência, não inventa evidência de existência; execução confirma estado quando necessário. |
| Variações admitidas | Estado conhecido pronto, futuro planejado e desconhecido são distintos. |
| Exemplo de aceite e limite | Aceite: Station 1 produzirá o arquivo antes de Station 2. Limite: não exigir o resultado futuro antes do início do pipeline nem declarar pronta uma fonte não observada. |
