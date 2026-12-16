# Como preencher os esqueletos

Escolha o elemento pela responsabilidade do texto. A coluna **Modelo** abre o arquivo para copiar. A coluna **Fichas** abre os critérios de preenchimento de cada componente. A Memory tem duas formas de registrar uma mesma unidade de conhecimento.

| Elemento | O que cabe aqui | Modelo | Fichas |
| --- | --- | --- | --- |
| Projeto | Finalidade, alcance e diretrizes compartilhadas. | [Projeto](../esqueletos/projeto.md) | [6 · PRJ](../especificacao/projeto.md) |
| Local | Contexto efetivo de trabalho e suas particularidades. | [Local](../esqueletos/local.md) | [5 · LOC](../especificacao/local.md) |
| Agente | Identidade, missão, limites, Memory individual e Skills disponíveis. | [Agente](../esqueletos/agente.md) | [10 · AGE](../especificacao/agente.md) |
| Memory | Conhecimento persistente do Agente, organizado em células. | [Mínima](../esqueletos/memory-minima.md) e [expandida](../esqueletos/memory-expandida.md) | [6 · MEM](../especificacao/memory.md) |
| Skill | Quando aplicar um método, como proceder e como verificar a conclusão. | [Skill](../esqueletos/skill.md) | [9 · SKL](../especificacao/skill.md) |
| Tool | Operação da Skill, parâmetros, retorno, efeitos, falhas e implementação. | [Tool](../esqueletos/tool.md) | [9 · TOL](../especificacao/tool.md) |
| Prompt | Solicitação original, Agente, preparação e referências. | [Prompt](../esqueletos/prompt.md) | [7 · PRM](../especificacao/prompt.md) |
| Data | Informação de entrada ou saída, origem, formato e disponibilidade. | [Data](../esqueletos/data.md) | [7 · DAT](../especificacao/data.md) |

## Do modelo à instância

No modelo mínimo de Memory, substitua `{{assunto}}` e `{{conhecimento_autossuficiente}}` por informações concretas. Uma célula preenchida poderia ser assim.

```markdown
## Célula — Estados dos chamados
[nexo]
natureza: conhecimento
[/nexo]

No arquivo pendencias.csv, aberto identifica uma pendência
ainda não concluída. Fechado identifica um chamado concluído.
```

A célula registra o significado dos estados. O procedimento de contagem cabe à Skill. Se for preciso corrigir o significado, acrescente uma célula com o alvo e o alcance da correção. Uma consulta à Memory, por si só, não autoriza gravar nela.

## Como ler uma ficha

Separe a informação necessária, o campo de preenchimento e o texto a emitir. Uma informação pode ser obrigatória e já estar expressa no corpo, se a ficha permitir. As ocorrências `0..1`, `1`, `0..n` e `1..n` significam, respectivamente, opcional, única obrigatória, zero ou mais e uma ou mais. Confira se a ficha conta grupos, entradas ou informações.

Um Agente sem Skills declara o conjunto vazio em AGE-08 e gera zero entradas AGE-09. Se o autor ainda desconhece as Skills, a decisão está pendente. Os códigos identificam as fichas na documentação e ficam fora do bloco de controle.

[Início](../README.md) · [Contrato de autoria](../especificacao/contrato.md) · [Próximo capítulo](prompt.md)
