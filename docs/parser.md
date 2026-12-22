# Como o Parser lê uma seção

**Antes da tarefa, carregue o [Parser integral](../NEXO_PARSER.md) na configuração de instruções do agente, em System instructions ou no canal equivalente da plataforma.** Em seguida, envie o Prompt operacional como solicitação do usuário. O [guia de configuração](configuracao.md) explica a escolha do canal.

O título abre um escopo. O bloco de controle, quando presente, define a leitura desse escopo. O corpo traz o conteúdo. O próximo título de nível igual ou superior encerra a seção.

```markdown
# Apuração
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

## Conferência
[nexo]
modo: sequencia
quando: "o arquivo estiver disponível"
ativo: true
[/nexo]

1. Confira as colunas.
2. Conte os registros válidos.
```

“Conferência” herda a natureza instrucional e a força obrigatória de “Apuração”. A seção está habilitada. A disponibilidade do arquivo ainda precisa ser confirmada. Satisfeita a condição, a conferência das colunas vem antes da contagem.

## Quatro níveis de contexto

O nível `#` apresenta o núcleo. O `##` desenvolve sua aplicação. O `###` acrescenta apoio ou referências. O `####` detalha o componente imediatamente superior. Mantenha níveis consecutivos. Uma coleção declarada de registros pares, como as células de Memory, pode começar em `##` porque o próprio recurso fornece o ancestral comum.

## Cinco controles opcionais

| Chave | Valores aceitos | Para que serve |
| --- | --- | --- |
| `natureza` | `instrucao`, `conhecimento`, `dados`, `referencia`, `exemplo` | Define o papel do conteúdo. |
| `forca` | `obrigatorio`, `preferencia` | Diferencia exigência e preferência em instruções. |
| `modo` | `sequencia`, `combinar` | Ordena ou combina os itens instrucionais diretos. |
| `quando` | String JSON em uma linha | Declara a condição de aplicação. |
| `ativo` | `true`, `false` | Habilita ou desabilita o ramo. |

Use no máximo um bloco por seção, depois do título e antes do corpo. Escreva cada chave uma única vez, em minúsculas e sem acentos. Reserve `forca` e `modo` para instruções. Se o bloco contiver uma chave desconhecida ou repetida, identifique a declaração afetada e esclareça-a antes de executar a ação que depende dela.

**Erro comum.** Escrever `arquivo: chamados.csv` dentro de `[nexo]` criaria uma sexta chave inválida. A localização é informação do corpo de uma referência.

O campo **Função** também fica no corpo. Um script recebido para análise pode ter função `dados`. Quando uma Skill aponta para uma operação executável, a função é `implementação`. Esse valor não é uma natureza do Parser e a referência por si só não autoriza a execução. Consulte o contrato da operação e confira as permissões antes do uso.

[Início](../README.md) · [Contrato integral](../NEXO_PARSER.md) · [Próximo capítulo](decisoes.md)
