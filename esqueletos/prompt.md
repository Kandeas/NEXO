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
