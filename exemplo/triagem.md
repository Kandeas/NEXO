# 6. Triagem de chamados — Exemplo integrado

[Início](../README.md) · [Leitura comentada](../docs/triagem.md) · [CSV](pendencias.csv) · [Tool em Python](contar.py)

## 6.1. Situação didática e premissas

Uma pessoa deseja saber quantas pendências abertas existem em um CSV e receber a resposta em uma linha. O Agente Triagem dispõe de duas Skills: contar-pendencias e formatar-resumo. A primeira utiliza uma Tool de contagem; a segunda é inteiramente instrucional. A Memory contém conhecimento sobre o significado dos estados.

Este exemplo é original e didático. Os caminhos abaixo são ilustrativos, absolutos e resolvidos a partir da raiz fictícia `/projetos/chamados`. Este capítulo descreve um ambiente fictício. As duas cópias para teste local são o CSV e o script indicados acima. Os demais recursos são instâncias documentadas nos blocos a seguir. A saída esperada será derivada da amostra, não apresentada como observação de runtime.

## 6.2. Correspondência entre elementos e recursos

| Elemento | Instância | Localização ilustrativa |
|---|---|---|
| Projeto | Acompanhamento de chamados | `/projetos/chamados/AGENTS.md` |
| Local | Análise operacional | `/projetos/chamados/analise/AGENTS.md` |
| Agente | Triagem | `/projetos/chamados/.nexo/agents/triagem/AGENT.md` |
| Memory | Conhecimento de Triagem | `/projetos/chamados/.nexo/agents/triagem/MEMORY.md` |
| Skill | contar-pendencias | `/projetos/chamados/.agents/skills/contar-pendencias/SKILL.md` |
| Skill | formatar-resumo | `/projetos/chamados/.agents/skills/formatar-resumo/SKILL.md` |
| Tool | contar.py | `/projetos/chamados/.agents/skills/contar-pendencias/scripts/contar.py` |
| Prompt | Resumo de pendências | `/projetos/chamados/.nexo/prompts/execucao/resumo.md` |
| Data | pendencias.csv | `/projetos/chamados/data/pendencias.csv` |

Os dois SKILL.md pertencem à infraestrutura de habilidades e são declarados como disponíveis pelo Agente. A Memory permanece junto à definição de seu proprietário. O Prompt aponta para o Agente e para o Data necessário. A Tool pertence à Skill contar-pendencias.

## 6.3. Projeto preenchido

```markdown
# Projeto — Acompanhamento de chamados
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Apure e comunique o estado dos chamados com base nos dados fornecidos.
Informe impedimentos que afetem a confiabilidade do resultado.

## Contexto geral
[nexo]
natureza: conhecimento
[/nexo]

O projeto acompanha pendências operacionais registradas em arquivos CSV.

## Abrangência
Aplique estas diretrizes às atividades de acompanhamento de chamados
realizadas neste projeto.

## Diretrizes compartilhadas
- Preserve a integridade dos dados de entrada.
- Sustente contagens nos registros efetivamente consultados.

## Convenções
- Utilize os nomes de estados definidos no recurso de entrada.
```

O núcleo estabelece finalidade e determinação fundamental. Contexto geral informa o domínio. As seções seguintes desenvolvem a aplicação. Não há procedimento de contagem embutido no Projeto: esse método está na Skill.

## 6.4. Local preenchido

```markdown
# Local — Análise operacional
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Realize as análises operacionais no contexto deste diretório.

## Ambiente de trabalho
[nexo]
natureza: conhecimento
[/nexo]

Diretório — /projetos/chamados/analise
Contexto — preparação e interpretação das análises de chamados.

## Abrangência
Aplique estas orientações às execuções cujo Local efetivo seja este diretório.

## Instruções locais
- Utilize os caminhos absolutos declarados nos recursos deste exemplo.
- Informe a indisponibilidade de uma fonte necessária antes de depender dela.
```

O diretório do Local é diferente da localização física do CSV e das Skills. Por isso, as referências são resolvidas explicitamente. A definição do Local não troca a identidade de Triagem.

## 6.5. Agente preenchido e seu cinto de utilidades

```markdown
# Agente — Triagem
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Atue como Triagem, especializado em apurar e comunicar o estado das pendências.
Sua missão é produzir resultados compreensíveis e sustentados pelos registros.

## Responsabilidades
[nexo]
modo: combinar
[/nexo]

- Interprete a atividade solicitada no domínio dos chamados.
- Selecione os métodos pertinentes entre suas Skills disponíveis.
- Comunique os resultados e os impedimentos efetivamente observados.

## Comportamento
- Relacione sua resposta aos dados e aos requisitos da atividade.
- Preserve clareza e precisão na comunicação.

## Limites de atuação
- Preserve o escopo solicitado para a análise.
- Declare impedimentos quando não puder cumprir um requisito necessário.

## Memory do Agente
Leia integralmente sua Memory em cada execução oficial antes da tarefa.
Considere o conhecimento pertinente e seus limites de validade.

### Conhecimento persistente
[nexo]
natureza: referencia
[/nexo]

Recurso — Memory de Triagem
Localização — /projetos/chamados/.nexo/agents/triagem/MEMORY.md
Finalidade — conhecimento persistente sobre o domínio de pendências.
Função — conhecimento
Leitura — Integral em cada execução oficial; admite arquivo vazio.
Proprietário — Triagem

## Skills do Agente
As habilidades abaixo compõem seu cinto de utilidades. Selecione as
pertinentes conforme a atividade e as condições dos métodos. Leia os
procedimentos selecionados antes das ações dependentes. Considere as
Skills explicitamente solicitadas e utilize as Tools por seus métodos.

### contar-pendencias
[nexo]
natureza: referencia
[/nexo]

Recurso — contar-pendencias
Localização — /projetos/chamados/.agents/skills/contar-pendencias/SKILL.md
Finalidade — apurar a contagem exata de pendências abertas em um CSV.
Função — instruções
Leitura — procedimento completo antes da apuração por esse método.

### formatar-resumo
[nexo]
natureza: referencia
[/nexo]

Recurso — formatar-resumo
Localização — /projetos/chamados/.agents/skills/formatar-resumo/SKILL.md
Finalidade — apresentar uma contagem validada em uma linha de resumo.
Função — instruções
Leitura — procedimento completo antes da apresentação por esse método.
```

Esse AGENT.md declara conhecimento e capacidades sem incorporar suas implementações ou executar indiscriminadamente os métodos. A escolha utiliza as finalidades declaradas e a tarefa efetivamente recebida.

## 6.6. Memory preenchida

```markdown
## Célula — Significado dos estados
[nexo]
natureza: conhecimento
[/nexo]

Neste conjunto de chamados, aberto representa uma pendência ainda não
concluída. Fechado representa um chamado concluído.

### Contexto e alcance
Conhecimento aplicável ao CSV didático pendencias.csv deste exemplo.
```

A célula explica o domínio e delimita seu alcance. Não contém o procedimento de contagem nem uma rotina de atualização de memória. A análise do CSV não implica acrescentar uma célula automaticamente.

## 6.7. Skill de contagem preenchida

````markdown
---
name: "contar-pendencias"
description: "Apura a contagem exata de pendências abertas no CSV deste projeto."
---

# Skill — Contar pendências
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Apure a quantidade de pendências abertas com a Tool de contagem prevista.
Considere a apuração concluída somente após retorno bem-sucedido e válido.

## Condições de aplicação
Utilize esta habilidade quando a atividade exigir contagem de pendências
abertas a partir de um CSV no formato do projeto.

## Entradas e pré-requisitos
Receba o caminho do CSV com as colunas id e status. A Tool contar.py deve
estar disponível por um mecanismo de execução autorizado. Se a fonte ou a
Tool necessária estiver indisponível, informe o impedimento da apuração.

## Procedimento
[nexo]
modo: sequencia
[/nexo]

1. Identifique o CSV solicitado e confirme sua disponibilidade.
2. Execute a Tool abaixo, usando o caminho do CSV como argumento.
3. Confira o código de saída e interprete o JSON retornado quando houver sucesso.
4. Utilize o campo abertas como contagem e preserve o total como informação auxiliar.

### Tool de contagem
[nexo]
natureza: referencia
[/nexo]

Recurso — contar.py
Localização — /projetos/chamados/.agents/skills/contar-pendencias/scripts/contar.py
Finalidade — contar registros abertos e devolver o resultado em JSON.
Função — implementação
Leitura — Consultar o contrato antes da operação.
Contrato — recebe um caminho de CSV; sucesso em stdout e erros em stderr.
Execução — Python disponível e autorizado no ambiente.

## Variações e falhas previstas
Se houver falha de leitura, formato ou execução, relate o impedimento.
Se o retorno não corresponder ao contrato, mantenha a apuração pendente.

## Critérios de conclusão
[nexo]
modo: combinar
[/nexo]

- A Tool terminou com código de sucesso.
- O retorno contém abertas e total como inteiros não negativos.
- A contagem abertas é menor ou igual ao total.
````

Os critérios pertencem ao método. A emissão de uma chamada à Tool, isoladamente, não os satisfaz. A existência da referência no AGENT.md disponibiliza a Skill para seleção, enquanto o procedimento define sua aplicação.

## 6.8. Tool: contrato e implementação ilustrativa

O contrato a seguir documenta a operação utilizada pela Skill contar-pendencias. Ele não exige um segundo arquivo instrucional de Tool no projeto.

```markdown
# Tool — contar.py
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Utilize a operação de contagem pelo procedimento da Skill contar-pendencias.

## Entradas
Receba exatamente um argumento: o caminho do CSV com as colunas id e status.

## Condições de execução
Python e acesso de leitura à fonte devem estar disponíveis no ambiente autorizado.

## Operação
Leia o CSV, valide seus registros e conte os estados aberto e fechado.

### Implementação
[nexo]
natureza: referencia
[/nexo]

Recurso — contar.py
Localização — /projetos/chamados/.agents/skills/contar-pendencias/scripts/contar.py
Finalidade — operação executável de leitura, validação e contagem.
Função — implementação
Leitura — Consultar o contrato antes da operação.

## Retorno
Em sucesso, emita JSON em stdout com abertas e total e termine com código 0.
Em falha, emita diagnóstico em stderr e termine com código 1.

## Efeitos
[nexo]
natureza: conhecimento
[/nexo]

A operação lê o arquivo de entrada e emite saída textual; não grava arquivos.

## Falhas previstas
Argumento ausente ou excedente, arquivo inacessível, erro de codificação,
CSV inválido, coluna necessária ausente ou registro incompatível impedem sucesso.
```

Implementação ilustrativa do contrato, mantida em formato Python:

```python
import csv
import json
import sys


def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("Informe exatamente um caminho de CSV.")

        abertas = 0
        total = 0
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source, strict=True)
            fields = reader.fieldnames or []
            if len(fields) != len(set(fields)):
                raise ValueError("Há colunas duplicadas.")
            if not {"id", "status"}.issubset(fields):
                raise ValueError("As colunas id e status são necessárias.")

            for row in reader:
                if None in row or any(value is None for value in row.values()):
                    raise ValueError("Há um registro com quantidade inválida de campos.")
                identifier = row["id"].strip()
                status = row["status"].strip().lower()
                if not identifier or status not in {"aberto", "fechado"}:
                    raise ValueError("Há um registro com id ou status inválido.")
                total += 1
                abertas += int(status == "aberto")

        print(json.dumps({"abertas": abertas, "total": total}, ensure_ascii=False))
        return 0
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

Invocação ilustrativa prevista pelo procedimento, quando Python e os arquivos estiverem disponíveis no ambiente autorizado:

```bash
python3 /projetos/chamados/.agents/skills/contar-pendencias/scripts/contar.py /projetos/chamados/data/pendencias.csv
```

A implementação usa Python como exemplo. O resultado da seção 6.12 pode ser derivado diretamente das três linhas do CSV. Para testar a operação isolada, siga a [leitura comentada](../docs/triagem.md).

## 6.9. Skill de apresentação preenchida

```markdown
---
name: "formatar-resumo"
description: "Apresenta uma contagem validada de pendências abertas em uma linha."
---

# Skill — Formatar resumo
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Apresente a contagem validada em uma linha compreensível para o solicitante.

## Condições de aplicação
Utilize esta habilidade quando for solicitada uma linha de resumo de pendências.

## Entradas e pré-requisitos
Receba uma contagem validada, inteira e não negativa. Se a apuração necessária
estiver pendente, comunique o impedimento conforme a tarefa, sem afirmar contagem.

## Procedimento
[nexo]
modo: sequencia
[/nexo]

1. Confira a disponibilidade da contagem validada.
2. Apresente Pendências abertas: N. substituindo N pelo valor recebido.
3. Confira a correspondência entre o valor recebido e o valor apresentado.

## Critérios de conclusão
[nexo]
modo: combinar
[/nexo]

- O valor corresponde à contagem validada.
- A resposta ocupa uma linha no formato solicitado.
```

Essa Skill é apenas instrucional. Sua existência demonstra que uma habilidade não exige uma Tool para cumprir seu método.

## 6.10. Data: descrição e conteúdo efetivo

Descrição do recurso:

```markdown
# Data — Pendências
[nexo]
natureza: dados
[/nexo]

Registros de chamados utilizados na contagem didática.

## Tipo do recurso
Arquivo.

## Conteúdo
Três registros, cada um identificando um chamado e seu estado.

## Estrutura e formato
CSV UTF-8 com cabeçalho id,status. Os estados admitidos na amostra são
aberto e fechado. Cada linha de dados representa um registro para contagem.

## Origem e destino
Origem — amostra didática fornecida para análise.
Localização — /projetos/chamados/data/pendencias.csv
Consumidor — atividade do Agente Triagem pelo método selecionado.

## Disponibilidade
Arquivo previamente consolidado e disponível antes de seu consumo.
```

Conteúdo do CSV, sem cabeçalhos ou controles NEXO adicionados ao arquivo:

```csv
id,status
1,aberto
2,fechado
3,aberto
```

A descrição explica o recurso e sua disponibilidade. O CSV contém os dados efetivos. Não se acrescenta `[nexo]` ao CSV, pois isso alteraria seu formato e a interpretação pelo leitor de dados.

## 6.11. Prompt preenchido

O Prompt apresenta a tarefa sem enumerar novamente o inventário de Memory e Skills. O Agente referenciado fornece essa declaração.

````markdown
# Execução — Resumo de pendências
[nexo]
natureza: instrucao
forca: obrigatorio
[/nexo]

Realize a solicitação original como o Agente Triagem após a preparação contextual.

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

Recurso — Projeto: Acompanhamento de chamados
Localização — /projetos/chamados/AGENTS.md
Finalidade — Aplicar as instruções gerais do Projeto.
Função — instruções
Leitura — Conteúdo aplicável antes das ações dependentes.

Recurso — Local: Análise operacional
Localização — /projetos/chamados/analise/AGENTS.md
Finalidade — Aplicar as instruções do Local efetivo.
Função — instruções
Leitura — Conteúdo aplicável antes das ações dependentes.

### Agente
[nexo]
natureza: referencia
[/nexo]

Recurso — Triagem
Localização — /projetos/chamados/.nexo/agents/triagem/AGENT.md
Finalidade — Aplicar identidade, responsabilidades, comportamento, limites, Memory e Skills do Agente.
Função — instruções
Leitura — Integral em cada execução oficial.

### Dados de entrada
[nexo]
natureza: referencia
[/nexo]

Recurso — Pendências
Localização — /projetos/chamados/data/pendencias.csv
Finalidade — registros para apuração das pendências abertas.
Função — dados
Leitura — todos os registros necessários à contagem solicitada.

## Comando executivo
Após concluir a preparação, realize a solicitação abaixo.

~~~nexo-solicitacao
Informe quantas pendências abertas existem no CSV e apresente a resposta em uma linha.
~~~
````

O comando não nomeia as Skills. Sua atividade permite selecionar contar-pendencias para apurar e formatar-resumo para apresentar. Essa seleção decorre do entendimento da tarefa e das capacidades declaradas pelo Agente.

## 6.12. Percurso interpretativo e resultado esperado

| Momento | Recurso responsável | Interpretação ou evidência necessária |
|---|---|---|
| Compreensão da solicitação | Prompt | A atividade exige contagem de abertas e apresentação em uma linha |
| Contextualização ambiental | Projeto e Local | As orientações aplicáveis contextualizam a atividade |
| Identidade | Agente | Triagem é lido integralmente e fornece a definição de atuação |
| Conhecimento | Memory declarada pelo Agente | A leitura integral fornece o significado de aberto e fechado |
| Seleção | Skills declaradas pelo Agente | As finalidades identificam os métodos de contagem e apresentação |
| Apuração | Skill contar-pendencias e Tool | A operação precisa terminar com sucesso e retornar contagem válida |
| Apresentação | Skill formatar-resumo | A contagem validada é apresentada no formato solicitado |
| Conclusão | Requisitos da tarefa e dos métodos | Contagem sustentada, resposta correta e ausência de impedimento necessário |

Na amostra, os registros 1 e 3 têm status aberto. Logo, a derivação manual prevê duas pendências abertas entre três registros. O retorno esperado da Tool, se o exemplo fosse provisionado e executado com sucesso, seria:

```json
{"abertas": 2, "total": 3}
```

A resposta esperada seria:

```text
Pendências abertas: 2.
```

Essa saída ilustra Output. O atendimento da tarefa e dos critérios aplicáveis ilustra Fim. Nenhum desses resultados é apresentado como saída observada de uma execução realizada neste trabalho.

## 6.13. Seleção conforme a atividade

| Solicitação hipotética | Seleção pertinente no exemplo | Fundamentação |
|---|---|---|
| Contar o CSV e responder em uma linha | contar-pendencias e formatar-resumo | Há apuração e apresentação no formato da habilidade |
| Contar o CSV e devolver somente o JSON da apuração | contar-pendencias | O formato pedido é o resultado estruturado da apuração |
| Formatar uma contagem já validada em uma linha | formatar-resumo | A entrada da habilidade de apresentação já está disponível |

A seleção depende das circunstâncias reais e das condições dos métodos. O fato de as duas Skills estarem no conjunto do Agente não torna obrigatória sua aplicação conjunta em toda solicitação.

## 6.14. Seleção progressiva quando a pertinência depende de Data

O exemplo Triagem acima permite selecionar diretamente os métodos pela solicitação e pelas finalidades já declaradas. A nova preparação também cobre uma solicitação como analise o arquivo recebido, quando o Agente dispõe de métodos diferentes para tabelas de chamados e documentos narrativos e o tipo ou conteúdo do arquivo ainda não é conhecido.

| Momento de preparação | Ação possível sem circularidade | Informação ou condição obtida |
|---|---|---|
| Compreensão e identidade | Ler a solicitação, a definição do Agente e sua Memory | Papel, contexto e catálogo de capacidades conhecidos |
| Descoberta de dependências | Identificar o arquivo e o que precisa ser conhecido para escolher o método | Necessidade de inspecionar formato, esquema ou conteúdo |
| Inspeção autorizada | Ler os metadados ou trechos necessários por um meio disponível; se essa inspeção exigir uma Skill, selecioná-la e consultá-la antes | Evidências suficientes para avaliar a pertinência dos métodos de análise |
| Seleção ou reavaliação | Selecionar a Skill adequada às evidências obtidas e consultar seu procedimento | Método preparado antes da ação de análise dependente |
| Confirmação e realização | Conferir pré-requisitos e só então realizar o comando | Preparação concluída ou impedimento informado |

Se a inspeção revelar uma tabela de chamados com id e status, o método tabular poderá tornar-se pertinente. Se revelar texto narrativo, o método documental poderá ser selecionado, desde que esteja declarado e disponível. Esses métodos são possibilidades didáticas, não novas Skills acrescentadas ao Agente Triagem do exemplo anterior.

O ponto de decisão é a evidência necessária, não a execução antecipada da análise. A seleção inicial de uma habilidade de inspeção não exige conhecer previamente o método definitivo. Se o meio de inspeção ou um pré-requisito estiver indisponível, informa-se a dependência afetada em vez de presumir o conteúdo. Isso satisfaz tanto a seleção direta quanto a seleção dependente de Data descritas em A01.
