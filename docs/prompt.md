# Como compor um Prompt

O Prompt reúne o pedido original e as condições para realizá-lo. A primeira leitura do pedido orienta a preparação. A realização vem depois que os recursos necessários estiverem disponíveis.

## 1. Identifique a responsabilidade

Na solicitação “Informe quantas pendências abertas existem no CSV e apresente a resposta em uma linha”, há dois requisitos verificáveis. A contagem precisa ser sustentada pelo CSV e a resposta precisa caber em uma linha. O Prompt evoca o Agente Triagem. A definição do Agente declara sua Memory e as Skills de contagem e de apresentação.

## 2. Declare o papel das referências

Este trecho do Prompt preenchido localiza a entrada, explica sua finalidade e informa a extensão da consulta. O caminho absoluto pertence ao ambiente fictício do exemplo.

```markdown
### Dados de entrada
[nexo]
natureza: referencia
[/nexo]

Recurso — Pendências
Localização — /projetos/chamados/data/pendencias.csv
Finalidade — registros para apuração das pendências abertas.
Função — dados
Leitura — todos os registros necessários à contagem solicitada.
```

Os cinco campos ficam no corpo, na ordem apresentada. Em **Função**, use um único valor exato, sem ponto final. As opções são `instruções`, `conhecimento`, `dados`, `exemplo` e `implementação`. Consulte as [regras de emissão e migração](../especificacao/contrato.md).

A seção fica sob `## Recursos associados`. Preserve esse título intermediário quando houver referências filhas. Cada recurso consultado mantém sua estrutura local e a função atribuída pela origem autorizada.

## 3. Prepare o contexto

Em cada execução oficial, considere o Projeto e o Local aplicáveis e leia integralmente a definição do Agente e sua Memory. Selecione as Skills pertinentes e consulte os procedimentos antes de depender deles. Se a escolha exigir uma inspeção da entrada, consulte primeiro a Skill de inspeção, quando necessária, e reavalie a seleção depois.

## 4. Preserve a solicitação

```markdown
## Comando executivo
Após concluir a preparação, realize a solicitação abaixo.

~~~nexo-solicitacao
Informe quantas pendências abertas existem no CSV e apresente a resposta em uma linha.
~~~
```

Em uma entrada instrucional autorizada, o identificador `nexo-solicitacao` indica a tarefa original. Títulos internos ficam no campo. Se a solicitação contiver uma cerca de código, use uma cerca externa longa o bastante para que o texto não a encerre. Em dados ou exemplos, esse mesmo identificador continua fazendo parte do material recebido.

[Início](../README.md) · [Modelo completo](../esqueletos/prompt.md) · [Próximo capítulo](triagem.md)
