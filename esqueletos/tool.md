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
