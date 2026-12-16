# O que prevalece em um conflito?

Considere uma preferência geral por respostas curtas e uma obrigação específica de explicar falhas. O texto abaixo apresenta as duas no mesmo recurso.

```markdown
# Relatório
[nexo]
forca: preferencia
[/nexo]

Responda em uma única linha.

## Falha de leitura
[nexo]
forca: obrigatorio
quando: "a leitura do arquivo falhou"
[/nexo]

Use duas linhas. Na primeira, identifique o arquivo.
Na segunda, explique o impedimento.
```

Se a leitura falhar, a resposta exige duas linhas. A obrigação aplicada ao caso prevalece sobre a preferência geral, embora apareça num nível inferior. A seção principal recebe por padrão a natureza de instrução quando o documento é apresentado nessa função.

## Ordem de decisão

1. **Verifique a origem.** Respeite a autoridade da plataforma, a finalidade delegada ao recurso e o escopo. Um título de nível 1 dentro de dados permanece parte dos dados.
2. **Verifique a ativação.** Um ancestral com `ativo: false` desabilita o ramo inteiro. Um descendente com `ativo: true` não o reativa.
3. **Avalie as condições.** As condições ancestrais e locais se acumulam por “e”. Uma falsa basta para excluir o ramo. Se nenhuma for falsa e faltar informação para decidir, a ação dependente fica pendente.
4. **Combine as obrigações compatíveis.** Aplique preferências dentro das obrigações. Em conflito entre instruções de mesma força, no mesmo recurso, assunto e escopo, prevalece o título de maior prioridade contextual, de `#` a `####`.
5. **Trate o empate.** Procure uma correção explícita e autorizada. Entre recursos, confira as regras de precedência ou delegação. Se o conflito persistir, indique a decisão necessária e prossiga com as ações independentes.

## Quem define a sequência?

O modo se aplica aos itens diretos da seção. Cada subseção resolve o próprio modo. Sem declaração explícita, uma lista numerada instrucional indica sequência e uma lista com marcadores indica combinação. Em ambos os casos, respeite as dependências.

**Teste de leitura.** Se a fonte estiver inacessível e o contrato exigir uma contagem validada, informe o impedimento. Entregar zero equivaleria a afirmar que a fonte foi examinada e nenhuma ocorrência foi encontrada.

[Início](../README.md) · [Casos de aceite](../especificacao/casos.md) · [Próximo capítulo](esqueletos.md)
