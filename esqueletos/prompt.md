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

Projeto — {{identificação_e_referência_do_contexto_geral}}
Local — {{identificação_e_referência_do_contexto_efetivo}}
Finalidade — instruções ambientais aplicáveis à execução.
Leitura — conteúdo necessário antes das ações dependentes.

### Agente
[nexo]
natureza: referencia
[/nexo]

Identidade — {{nome_do_agente}}
Arquivo — {{caminho_resolvido_do_AGENT.md}}
Finalidade — identidade, responsabilidades, comportamento, limites,
            declaração da Memory e conjunto de Skills desse Agente.
Leitura — integral em cada execução oficial.

### Dados de entrada
[nexo]
natureza: referencia
[/nexo]

{{identificação_finalidade_e_caminho_de_cada_Data_Arquivo}}

Função — dados de entrada.
Leitura — conteúdo necessário à atividade, após sua disponibilização.

## Comando executivo
Após concluir a preparação, realize a solicitação abaixo.

~~~nexo-solicitacao
{{conteúdo_original_do_Prompt_Text}}
~~~
