# Como contribuir com o NEXO

Uma contribuição útil começa por um caso que outra pessoa consiga conferir. Para comunicar uma ambiguidade de interpretação, inclua o menor texto que a reproduza e aponte a regra que sustenta a leitura esperada.

## Onde propor a mudança

| Se o assunto é… | Comece por aqui |
| --- | --- |
| Escopo, interpretação de uma referência ou precedência | [Parser](NEXO_PARSER.md) e [casos de aceite](especificacao/casos.md) |
| Campo necessário, opcional ou repetível | [Ficha do elemento](docs/esqueletos.md) e [contrato de autoria](especificacao/contrato.md) |
| Redação ou exemplo | [Guia](docs/parser.md) e [Triagem](exemplo/triagem.md) |
| Resultado de um modelo | [Experimento mínimo](exemplo/leitura.md) |

Use somente dados fictícios ou anonimizados. Remova nomes de clientes, chaves, caminhos privados e identificadores de conversas. Mantenha as discussões respeitosas e concentre as críticas no comportamento reproduzível.

## Antes de enviar um pull request

1. Crie uma branch a partir de `main`. Descreva o problema e mostre o comportamento antes e depois da mudança.
2. Distinga correções editoriais de mudanças na interpretação. Ao mudar uma regra, inclua um caso de aceite e explique o efeito em documentos já existentes.
3. Mantenha os modelos de `esqueletos/` iguais aos blocos correspondentes de `especificacao/`. No GitHub, use a opção **Raw** para copiar o Markdown com os delimitadores intactos.
4. Execute os testes a partir da raiz usando Python 3.10 ou superior.

```bash
python3 -m unittest discover -s tests -v
```

No Windows, também é possível usar `py -3 -m unittest discover -s tests -v`. Os testes usam a biblioteca padrão, sem chamadas a modelos.

## Como relatar uma experiência com IA

Informe o modelo e a configuração utilizados, a versão do Parser, o conteúdo que o sistema recebeu e as saídas esperadas e observadas. Quando houver várias execuções, inclua também os resultados divergentes. Indique se foi possível confirmar a leitura das referências. Uma observação isolada vale como relato daquele caso.

[Voltar ao projeto](README.md)
