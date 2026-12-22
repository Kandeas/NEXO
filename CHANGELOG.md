# Histórico do NEXO

O Parser e os esqueletos têm versões independentes. A data abaixo identifica a edição desta documentação.

## 2026-12-22 · Referências estruturadas e equivalência de autoria

- O [Parser 0.2.2](NEXO_PARSER.md) esclarece como interpretar a função de cada recurso e os limites de uso de implementações.
- Os [Esqueletos 1.2.0](especificacao/contrato.md) definem os cinco campos das referências estruturadas e as regras REF-01 a REF-13. A [Triagem](exemplo/triagem.md) mostra a aplicação. Documentos anteriores continuam interpretáveis quando o sentido é inequívoco.
- Os [16 cenários D04](especificacao/casos.md) complementam os 16 casos de autoria. Eles descrevem como comparar a tradução visual com arquivos manuais de referência. A homologação do tradutor segue pendente.

## 2026-12-16 · Configuração do Parser

- O [modo recomendado de uso](docs/configuracao.md) passa a apresentar explicitamente o carregamento integral do Parser em System instructions ou no canal de configuração da aplicação documentado pelo ambiente.
- A apresentação, o experimento e o guia para agentes explicam a relação entre essa configuração e o Prompt operacional. Os bons resultados com configuração de sistema são registrados como relato do autor.

## 2026-12-16 · Guia para agentes de IA

- [Isso não é para humanos](isso-nao-e-para-humanos/README.md) reúne o roteiro de estudo, exercícios de interpretação e exemplos de como ensinar o NEXO.
- O [README](README.md) e o [AGENTS.md](AGENTS.md) da raiz apontam para o mesmo guia. As versões do Parser e dos esqueletos permanecem inalteradas.

## 2026-12-16 · Edição inicial para o GitHub

- **[Parser 0.2.1](NEXO_PARSER.md)**. Contrato de interpretação, incluindo escopo, condições, ativação, referências e resolução de conflitos.
- **[Esqueletos 1.1.0](docs/esqueletos.md)**. Nove modelos para oito elementos, com 59 fichas de autoria e [16 casos de aceite](especificacao/casos.md).
- **[Exemplos](exemplo/leitura.md)**. Experimento de interpretação e [caso de Triagem](exemplo/triagem.md) com dados fictícios e contagem reproduzível em Python.
- **[Guia em PDF](NEXO_Parser_e_Esqueletos.pdf)**. Introdução em seis páginas e orientação de leitura.
- **[Testes](tests/)**. Conferência dos documentos e do exemplo de contagem. A avaliação da interpretação por modelos é independente desses testes.
