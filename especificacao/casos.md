# 15. Casos de aceite dos esqueletos 1.2.0

[Índice e modelos da seção 5](../docs/esqueletos.md) · [Exemplos da seção 3.6](contrato.md) · [Instâncias da seção 6](../exemplo/triagem.md)

Use cada caso como exercício de leitura. Compare a situação descrita com a ficha do componente e a interpretação esperada. A versão de referência do Parser nesta edição é a 0.2.2.

### AC-01 — Projeto mínimo com informação essencial no corpo

```markdown
# Projeto — Chamados
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Apure os chamados fornecidos neste projeto. A abrangência desta atuação
é restrita aos arquivos recebidos para a atividade solicitada.
```

PRJ-01 e a informação de PRJ-03 estão no núcleo. Não há contexto factual adicional, convenção ou referência a inventar. O editor pode capturar finalidade e abrangência em campos separados e produzir esse corpo. A leitura no Parser 0.2.0 de origem ou no canônico 0.2.2 reconhece a finalidade e o escopo sem exigir cabeçalhos extras. Se a abrangência não estivesse definida e fosse necessária, seria pendência de autoria, não autorização para ampliá-la.

### AC-02 — Local com recurso externo ao seu diretório

```markdown
# Local — Análise
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Analise as entradas da atividade no contexto deste módulo.

## Ambiente de trabalho
[nexo]
natureza: conhecimento
[/nexo]

Diretório — /projeto/analise

## Abrangência
Estas orientações aplicam-se às execuções neste Local efetivo.

## Instruções locais
Consulte a fonte necessária antes da análise dependente.

### Recursos locais
[nexo]
natureza: referencia
[/nexo]

Recurso — Base de análise
Localização — /projeto/dados/base.csv
Finalidade — fornecer os registros da análise.
Função — dados
Leitura — registros necessários antes do consumo.
```

LOC-05 pertence a LOC-04, mesmo com a fonte fora de /projeto/analise. O caminho absoluto elimina ambiguidade da base; o recurso continua dado. A montagem não troca o Agente e não comprova a existência do arquivo. Se ele estiver inacessível na execução, a análise dependente permanece impedida.

### AC-03 — Agente com Memory individual e conjunto vazio

```markdown
# Agente — Apoio
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Atue como Apoio para esclarecer os registros fornecidos. Comunique com
precisão o que puder sustentar e mantenha sua atuação no escopo solicitado.

## Memory do Agente
Leia integralmente sua Memory em cada execução oficial antes da tarefa.

### Conhecimento persistente
[nexo]
natureza: referencia
[/nexo]

Recurso — Memory de Apoio
Localização — /projeto/.nexo/agents/apoio/MEMORY.md
Finalidade — conhecimento persistente individual.
Função — conhecimento
Leitura — Integral em cada execução oficial; admite arquivo vazio.
Proprietário — Apoio

## Skills do Agente
Conjunto de Skills adicionais: vazio.
```

A premissa do caso é um arquivo MEMORY.md individual existente, acessível e inicialmente vazio. AGE-01–AGE-04 são expressos na definição do papel, enquanto AGE-06–AGE-08 são explícitos e AGE-09 tem ocorrência zero. O leitor cumpre a leitura exigida e não inventa Skills. Se o conjunto ainda fosse desconhecido, a declaração de vazio seria indevida.

### AC-04 — Catálogos distintos e Skill reutilizada

Usa-se a formação do Agente da seção 6.5 como modelo para duas definições, Triagem e Auditoria. Esta é uma variante didática de associações e localizações: os nomes contar/formatar e a raiz /projeto da tabela pertencem somente a este caso e não alteram contar-pendencias/formatar-resumo nem a raiz /projetos/chamados do exemplo anterior. Cada definição declara sua própria Memory e seu conjunto. A montagem deste caso é:

| Agente/definição | Memory individual | Entradas AGE-09 |
|---|---|---|
| Triagem, /projeto/.nexo/agents/triagem/AGENT.md | /projeto/.nexo/agents/triagem/MEMORY.md | contar e formatar |
| Auditoria, /projeto/.nexo/agents/auditoria/AGENT.md | /projeto/.nexo/agents/auditoria/MEMORY.md | contar |

A entrada compartilhada em ambos os catálogos é concretamente:

```markdown
### contar
[nexo]
natureza: referencia
[/nexo]

Recurso — contar
Localização — /projeto/.agents/skills/contar/SKILL.md
Finalidade — apurar uma contagem exata dos registros recebidos.
Função — instruções
Leitura — procedimento antes da ação dependente.
```

Esse é um fragmento AGE-09 inserido sob o AGE-08 de cada definição, não um recurso instrucional autônomo sem ancestral. A referência formatar de Triagem aponta para /projeto/.agents/skills/formatar/SKILL.md e tem finalidade de apresentação. As duas memórias continuam distintas. O mesmo recurso de Skill pode ser selecionado por ambos conforme a atividade; a repetição não obriga execução duplicada nem autoriza compartilhar a identidade lógica entre Operadores.

### AC-05 — Memory vazia e primeiro append simples

Estado inicial hipotético: /projeto/.nexo/agents/apoio/MEMORY.md contém zero células. A política modelada autoriza a operação de registro pertinente por append. Estado documental posterior esperado:

```markdown
## Célula
[nexo]
natureza: conhecimento
[/nexo]

Neste conjunto de registros, fechado representa um chamado concluído.
```

MEM-01/MEM-02 são suficientes; assunto e qualificadores são opcionais. A operação não requer reorganizar o arquivo nem criar um cabeçalho de nível 1. O exemplo descreve a transformação permitida; não afirma que o append ocorreu. A existência de uma Memory ou de uma Skill disponível, isoladamente, não autoriza a atualização.

### AC-06 — Correção por nova célula

O estado anterior contém duas células autossuficientes: Estado de X, cujo corpo diz X está aberto, e Estado de Y, cujo corpo diz Y está aberto. A nova célula acrescentada conforme política autorizada é:

```markdown
## Célula — Correção do estado de X
[nexo]
natureza: conhecimento
[/nexo]

Corrige a célula Estado de X cujo registro afirma X está aberto:
o estado de X passou a fechado. Esta correção refere-se somente a X;
o conhecimento sobre Y permanece preservado.
```

O alvo e o alcance de MEM-06 estão no corpo MEM-02, preservando a célula simples. As células anteriores não são apagadas. A atualização corrige X por declaração explícita, não por ser a última linha ou por uma prioridade automática de data.

### AC-07 — Skill sem Tool e Skill com Tool

As instâncias completas preservadas nas seções 6.7 e 6.9 são a montagem deste caso:

| Instância preenchida | Procedimento/entrada | Ocorrência de SKL-06 | Conclusão |
|---|---|---|---|
| contar-pendencias | CSV identificado; Tool contar.py; retorno JSON | Uma Tool referenciada sob Procedimento | Retorno válido e sucesso conforme critérios da habilidade |
| formatar-resumo | Contagem já validada; apresentação de uma linha | Zero Tools; grupo de recursos omitido | Valor apresentado corresponde à contagem recebida |

SKL-04 e SKL-08 refletem a necessidade de cada método. A segunda Skill continua sendo habilidade completa mesmo sem operação executável. O critério de conclusão não exige fabricar uma Tool, um teste de software ou uma rotina de memória.

### AC-08 — Seleção dependente da inspeção de Data

Instância didática: Agente Classificador, com Memory individual declarada e três entradas no seu conjunto de Skills. Essas entradas não são acrescentadas ao Agente Triagem da seção 6.

| Skill declarada | Referência | Finalidade |
|---|---|---|
| inspecionar-recurso | /projeto/.agents/skills/inspecionar-recurso/SKILL.md | Ler somente os metadados/trechos necessários para identificar formato e estrutura |
| analisar-tabela | /projeto/.agents/skills/analisar-tabela/SKILL.md | Analisar registros tabulares com esquema conhecido |
| analisar-documento | /projeto/.agents/skills/analisar-documento/SKILL.md | Analisar conteúdo narrativo |

O Prompt evoca Classificador e solicita analise /projeto/data/entrada.dat. O nome do arquivo não informa o formato. O percurso da preparação é:

1. Ler a solicitação, a definição do Agente e sua Memory.
2. Identificar que o formato é necessário para escolher o método.
3. Selecionar e consultar inspecionar-recurso, pois a inspeção usa essa habilidade neste caso.
4. Pela inspeção autorizada, obter a evidência de que o conteúdo começa por id,status e contém registros tabulares.
5. Selecionar analisar-tabela, consultar seu procedimento e confirmar pré-requisitos antes da análise oficial.

Se a evidência fosse um documento narrativo, analisar-documento seria a escolha pertinente. Se o meio de inspeção não estivesse disponível, a dependência seria informada. Não se exige escolher o método definitivo antes de obter o dado que decide sua pertinência, preservando A01.

### AC-09 — Fonte com título e cerca de código

As instâncias preenchidas da seção 3.6 são mantidas integralmente: o Projeto Exemplo de contenção recebe # Documento externo e um bloco de três crases dentro de literal de quatro crases; a ficha Data repete a proteção da amostra. As cercas externas de cinco crases do monólito apenas permitem exibir esses modelos.

Na leitura do modelo preenchido, o título externo não encerra o ramo Contexto geral e não abre núcleo instrucional novo. Após o literal, Abrangência permanece sob Projeto com natureza instrucional; Origem e destino permanece sob Data com natureza dados. O componente seguinte conserva seu ancestral, satisfazendo A02 sem implementar um validador.

### AC-10 — Referência instrucional e referência de dados

Em PRJ-05, sob as diretrizes preenchidas do Projeto, as duas entradas são:

```markdown
### Referências das diretrizes
[nexo]
natureza: referencia
[/nexo]

Recurso — Procedimento autorizado
Localização — /projeto/regras/procedimento.md
Finalidade — fornecer o procedimento autorizado para a atividade.
Função — instruções
Leitura — procedimento completo antes da ação dependente.

Recurso — Base de análise
Localização — /projeto/dados/base.csv
Finalidade — fornecer os registros a analisar.
Função — dados
Leitura — registros necessários antes do consumo.
```

O fragmento é subordinado ao PRJ-04 existente. A natureza referencia classifica o apontador, enquanto a função delegada diferencia o conteúdo consultado. Nenhum rótulo do corpo vira chave de controle. Um comando encontrado no CSV permanece dado; o procedimento autorizado conserva sua função instrucional e seu escopo. Preserva-se A03.

### AC-11 — Ilustração e amostra efetiva

Uma ficha Data aponta, em Conteúdo, para /projeto/dados/efetivos.csv e o declara como conjunto efetivo de processamento. Em Estrutura e formato, a ilustração é:

````markdown
### Exemplo de registro
[nexo]
natureza: exemplo
[/nexo]

```csv
id,status
999,aberto
```
````

O conteúdo efetivo de efetivos.csv neste caso é:

```csv
id,status
1,aberto
2,fechado
```

DAT-05 explica a forma; DAT-03 e o arquivo fornecem os registros reais. A contagem derivada no papel é uma pendência aberta, sem incluir 999. Se os dois registros reais forem chamados amostra pelo usuário, continuam dados de processamento porque essa é sua função declarada. Preserva-se A04.

### AC-12 — Comando com títulos próprios

O PRM-07 do Prompt completo recebe este conteúdo original preservado:

````markdown
## Comando executivo
Após concluir a preparação, realize a solicitação abaixo.

~~~nexo-solicitacao
# Atividade
Analise os registros fornecidos.

# Requisitos
Informe os impedimentos que afetem a análise.
~~~
````

Os cabeçalhos internos pertencem ao campo original. Não encerram Recursos associados nem criam núcleos pares do Prompt gerado. A intenção e os requisitos continuam aplicáveis no escopo do campo conforme a exceção definida no Parser. Este é fragmento de emissão sob PRM-01, com preparação preservada no restante do Prompt.

### AC-13 — Seleção textual e condição de um ramo

```markdown
# Skill — Consultar CSV
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Consulte a fonte necessária à atividade conforme a disponibilidade declarada.

## Condições de aplicação
Esta habilidade é pertinente quando a atividade envolve registros CSV.

## Procedimento
Avalie a disponibilidade da fonte e utilize o ramo Consulta quando aplicável.

### Consulta
[nexo]
quando: "a fonte estiver disponível"
[/nexo]

Leia os registros necessários antes da ação dependente.

## Critérios de conclusão
Informe o conteúdo consultado ou o impedimento que afeta a consulta.
```

Este é um exemplo de variação do corpo de Skill, com seus metadados de perfil fornecidos no recurso completo. A condição textual define pertinência do método; quando restringe somente o ramo Consulta. Fonte desconhecida exige informação ou pendência antes da ação dependente. O ramo seguinte de critérios não herda automaticamente a condição do irmão. Não se declara a análise do usuário concluída só por ter relatado um impedimento da consulta.

### AC-14 — Preferência superior e obrigação subordinada

```markdown
# Entrega — Caso de leitura de força
[nexo]
natureza: instrucao
forca: preferencia
[/nexo]

Prefira uma resposta curta.

## Requisitos
[nexo]
forca: obrigatorio
[/nexo]

Atenda ao conteúdo solicitado.

### Lista solicitada
Os detalhes abaixo pertencem aos requisitos da entrega.

#### Conteúdo
Inclua todos os dez itens solicitados pela atividade.
```

O caso testa uma construção universal, não introduz um nono esqueleto de autoria. A obrigação herdada em nível 4 exige os dez itens; a preferência de concisão no nível 1 só orienta a parte compatível. Força, prioridade contextual e sequência não são confundidas.

### AC-15 — Omissão de componente condicional

Parte-se do Agente completo da seção 5.3, preenchido como Apoio no caso AC-03. A autoria decide que não há exemplo de limite nem preferência de comunicação adicional. A emissão resultante mantém o ramo Limites de atuação e omite AGE-05 e AGE-10; Memory do Agente e Skills do Agente permanecem como seções nível 2 sob AGE-01.

| Componente preservado | Ancestral esperado | Natureza após a omissão |
|---|---|---|
| Limites de atuação | Agente | instrucao herdada do núcleo |
| Memory do Agente | Agente | instrucao herdada do núcleo |
| Conhecimento persistente | Memory do Agente | referencia local |
| Skills do Agente | Agente | instrucao herdada do núcleo |

Não se emite um título vazio para o exemplo. Se um filho preenchido ainda exigisse o ancestral, ele seria mantido como contêiner, e não promovido ao ramo anterior. Omitir o exemplo não transmite sua natureza aos componentes restantes, em conformidade com E-05.

### AC-16 — Tool sem argumentos e sem gravação

```markdown
# Tool — estado
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Utilize a operação estado pelo procedimento da Skill consultar-estado.

## Entradas
Sem argumentos.

## Condições de execução
A capacidade estado deve estar disponível por um meio autorizado.

## Operação
Invoque estado() para obter a situação informada pela capacidade.

### Implementação
[nexo]
natureza: referencia
[/nexo]

Recurso — estado
Localização — estado
Finalidade — obter a situação atual.
Função — implementação
Leitura — contrato da capacidade antes do uso.

## Retorno
Texto com a situação ou diagnóstico de falha conforme o contrato.

## Efeitos
[nexo]
natureza: conhecimento
[/nexo]

Sem gravação de estado; operação de consulta neste caso hipotético.

## Falhas previstas
Se a capacidade estiver indisponível ou seu resultado for incerto,
informe o impedimento da consulta sem afirmar uma situação observada.
```

Zero parâmetros e zero efeitos de gravação são conhecidos e declarados. Não há campo vazio obrigatório nem chave nova no controle. A operação é uma hipótese documental: seu nome não comprova que exista no ambiente. TOL-05 identifica a capacidade em vez de criar um caminho de script fictício.

### Homologação da equivalência de autoria — D04

Prepare os arquivos manuais de referência independentemente do tradutor. Compare o conjunto de caminhos relativos e os bytes de cada arquivo completo, sem normalização posterior. Repita a tradução. Registre arquivo, primeira diferença, valor esperado e observado. Reprove diferenças de texto, ordem, estrutura ou sentido, omissões e informações sem origem autorizada. Nos casos negativos, exija o diagnóstico e a ausência de emissão indevida. Estes são critérios, não resultados de execução.

D04-01  Local com uma referência: cinco campos na ordem definida.

D04-02  Projeto com várias entradas: preservar ordem e linha em branco.

D04-03  Skill com Tool executável: implementação e extensões aplicáveis.

D04-04  Agente com Memory: conhecimento e Proprietário após Leitura.

D04-05  Agente com Skills: instruções em cada associação.

D04-06  Prompt com Data: dados e condição de disponibilidade.

D04-07  Amostra ilustrativa: exemplo, sem processamento como entrada real.

D04-08  Origem externa: preservar a localização e sua base.

D04-09  Destino interno: resolver nome e caminho da arquitetura.

D04-10  Identificação ausente e não derivável: impedir emissão.

D04-11  Função fora da lista, com ponto ou grafia divergente: rejeitar.

D04-12  Grupo opcional vazio: omitir sem deslocar descendentes.

D04-13  Mesmo recurso com funções distintas: preservar ambas as entradas.

D04-14  Documento anterior com quatro campos: interpretar se inequívoco; migrar sem inventar.

D04-15  Marcadores NEXO no conteúdo de dados: manter a fronteira informacional.

D04-16  Duas traduções consecutivas: mesmos arquivos e bytes do gabarito manual.
