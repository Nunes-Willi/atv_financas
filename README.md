# 💰 Sistema Financeiro em Python

<sub>Projeto acadêmico da disciplina POO-II.</sub>

Projeto acadêmico desenvolvido em **Python**, utilizando **Programação Orientada a Objetos (POO)** e **Pytest**. O sistema permite registrar receitas e despesas, calcular saldos, realizar fechamentos financeiros, conciliar lançamentos e gerar extratos mensais.

O projeto também utiliza o padrão **Strategy** para permitir diferentes regras de cálculo de rendimento, juros e correção monetária, facilitando a extensão do sistema sem precisar modificar as classes existentes.

## Funcionalidades

- Criar e validar contas.
- Registrar receitas e despesas.
- Categorizar lançamentos.
- Calcular saldo automaticamente.
- Aplicar estratégias de rendimento ao saldo.
- Calcular juros simples e compostos.
- Aplicar correção monetária por taxa.
- Realizar fechamento financeiro.
- Conciliar lançamentos do sistema e do banco.
- Gerar extrato por mês/ano.
- Importar lançamentos de diferentes formatos.
- Exportar relatórios em diferentes formatos.
- Persistir lançamentos em memória ou SQLite.
- Organizar o sistema em camadas de domínio, aplicação e infraestrutura.
- Executar testes unitários e testes de arquitetura com Pytest.

## Estrutura do projeto

```text
atv_financas/
├── financeiro/
│   ├── __init__.py
│   ├── dominio/
│   │   ├── __init__.py
│   │   ├── categoria.py
│   │   ├── lancamento.py
│   │   ├── conta.py
│   │   ├── fechamento.py
│   │   ├── conciliacao.py
│   │   ├── extrato.py
│   │   ├── estrategia_rendimento.py
│   │   ├── estrategia_juros.py
│   │   ├── estrategia_correcao.py
│   │   └── repositorio_lancamento.py
│   │
│   ├── aplicacao/
│   │   ├── __init__.py
│   │   ├── fabrica_importador.py
│   │   └── importar_extrato.py
│   │
│   ├── infraestrutura/
│   │   ├── __init__.py
│   │   ├── leitor.py
│   │   ├── exportador.py
│   │   ├── importador_banco.py
│   │   ├── repositorio_lancamento_memoria.py
│   │   ├── repositorio_lancamento_sqlite.py
│   │   └── sqlite.py
│   │
│   └── composicao.py
│
├── tests/
│   ├── dominio/
│   ├── aplicacao/
│   ├── infraestrutura/
│   └── test_arquitetura.py
│
├── requirements.txt
└── README.md
```

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/Nunes-Willi/atv_financas.git
cd atv_financas
```

### 2. Criar e ativar o ambiente virtual

**Windows — PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

Caso o Pytest ainda não esteja instalado no ambiente:

```bash
pip install pytest
```

### 4. Executar os testes

```bash
pytest
```

## Arquitetura

| Classe | Responsabilidade |
|---|---|
| `Conta` | Gerencia os lançamentos e calcula o saldo, podendo aplicar uma estratégia de rendimento. |
| `Categoria` | Classifica receitas e despesas. |
| `Lancamento` | Representa uma movimentação financeira, com descrição, valor, data e categoria. |
| `Fechamento` | Consolida receitas, despesas e saldo de um conjunto de lançamentos. |
| `Conciliacao` | Compara lançamentos do sistema com lançamentos bancários. |
| `Extrato` | Gera um resumo dos fechamentos de determinado período. |
| `EstrategiaRendimento` | Define a interface para os cálculos de rendimento. |
| `EstrategiaJuros` | Define a interface para os cálculos de juros. |
| `EstrategiaCorrecao` | Define a interface para os cálculos de correção monetária. |
| `RepositorioLancamento` | Define as operações de persistência dos lançamentos. |
| `RepositorioLancamentoMemoria` | Implementa o repositório utilizando memória. |
| `RepositorioLancamentoSQLite` | Implementa o repositório utilizando SQLite. |
| `ImportarExtrato` | Executa o caso de uso de importação e armazena os lançamentos no repositório. |
| `FabricaImportador` | Define o contrato para criação dos importadores. |
| `CriadorImportador` | Cria o importador adequado para o banco informado. |
| `LeitorCSV` / `LeitorJSON` | Realizam a leitura dos lançamentos em diferentes formatos. |
| `ExportarCSV` / `ExportadorHTML` / `ExportadorPDF` | Realizam a exportação dos relatórios em diferentes formatos. |

# Módulos

## Módulo 1 — Construindo o Domínio

Neste módulo foi construída a base do sistema financeiro a partir da identificação dos conceitos e responsabilidades do domínio. Foram implementadas as classes `Conta`, `Categoria` e `Lancamento`, com seus atributos e comportamentos, além dos testes automatizados correspondentes.

Também foram definidos os relacionamentos entre os objetos e as responsabilidades de cada classe, evitando concentrar regras de negócio em uma única classe. A estrutura inicial do projeto foi organizada em pacote `financeiro` e testes separados, permitindo que o domínio fosse desenvolvido de forma incremental.

> **Resposta das atividades:**  
> As principais entidades identificadas no sistema são `Conta`, `Categoria` e `Lancamento`. A `Conta` representa a conta financeira, a `Categoria` classifica os lançamentos e o `Lancamento` representa uma movimentação com descrição, valor, data e categoria.

> **Resposta das atividades:**  
> O relacionamento entre os objetos foi mantido de forma simples, deixando cada classe responsável pelo seu próprio comportamento. Não foi necessário transformar todos os relacionamentos em novas classes, pois os conceitos identificados já eram suficientes para representar o domínio inicial.

---

## Módulo 2 — Evoluindo o Domínio

Neste módulo o sistema passou a trabalhar com a evolução e consolidação das movimentações financeiras. Foi criada a classe `Fechamento`, responsável por receber lançamentos e consolidar receitas, despesas e saldo de um período.

Também foi implementada a `Conciliacao`, utilizada para comparar lançamentos e identificar diferenças entre os registros. Depois, foi criada a classe `Extrato`, responsável por reunir os fechamentos e apresentar um resumo financeiro de determinado período.

Com isso, o projeto deixou de trabalhar apenas com lançamentos individuais e passou a representar operações financeiras mais completas, mantendo cada responsabilidade em sua própria classe.

> **Resposta das atividades:**  
> O `Fechamento` foi implementado como uma classe própria porque sua responsabilidade é consolidar um conjunto de lançamentos e gerar os totais do período. A `Conciliacao` também possui uma responsabilidade diferente, pois compara conjuntos de lançamentos em vez de apenas consolidá-los.

> **Resposta das atividades:**  
> O `Extrato` foi separado do `Fechamento` porque o fechamento consolida os lançamentos de um período, enquanto o extrato reúne e apresenta informações dos fechamentos para formar uma visão mais ampla do período consultado.

---

## Módulo 3 — Estratégias

Neste módulo foi aplicado o padrão **Strategy** ao sistema financeiro. Foram criadas interfaces independentes para diferentes tipos de cálculo: `EstrategiaRendimento`, `EstrategiaJuros` e `EstrategiaCorrecao`.

Para rendimento, foram utilizadas estratégias como `SemRendimento` e `PercentualRendido`. Para juros, foram consideradas as diferentes formas de cálculo, como juros simples e compostos. Para correção monetária, foi criada uma estratégia própria para aplicação de taxas.

A estratégia de rendimento é recebida pelo método `calcular_saldo()` da `Conta`, permitindo escolher a regra de cálculo durante a execução. Dessa forma, novas regras podem ser adicionadas sem modificar a classe que utiliza a estratégia.

> **Resposta das atividades:**  
> As estratégias foram separadas porque rendimento, juros e correção monetária representam regras diferentes de cálculo. Cada conceito possui sua própria interface e suas próprias implementações.

> **Resposta das atividades:**  
> A estratégia de rendimento é escolhida no momento do cálculo e não fica armazenada como atributo da `Conta`. Assim, a mesma conta pode utilizar diferentes regras sem precisar ser modificada.

> **Resposta das atividades:**  
> O Strategy facilita a extensão porque uma nova regra pode ser criada como uma nova implementação da interface correspondente, sem alterar o código existente que utiliza essa interface.

---

## Módulo 4 — Criando Objetos

Neste módulo foram aplicados padrões relacionados à criação de objetos e à separação das responsabilidades de criação.

Para a importação de extratos, foram implementados leitores para diferentes formatos, como CSV e JSON. O `CriadorImportador` utiliza o banco de origem para escolher o importador adequado, centralizando essa decisão em uma **Simple Factory**.

Na exportação, foi utilizado **Factory Method**, permitindo que diferentes tipos de exportadores criem seus próprios formatos de documento, como CSV, HTML e PDF.

Também foi implementado o `ServicoImportacao`, que recebe suas dependências por injeção. Dessa forma, o serviço não precisa criar diretamente os objetos que utiliza, facilitando os testes e reduzindo o acoplamento.

> **Resposta das atividades:**  
> A escolha do leitor foi centralizada no `CriadorImportador`, que utiliza o banco informado para selecionar o leitor CSV ou JSON adequado.

> **Resposta das atividades:**  
> Foi utilizada **Simple Factory** para o importador porque a escolha do objeto depende de uma informação simples, como o banco de origem, e pode ser centralizada em uma única classe.

> **Resposta das atividades:**  
> O importador utiliza **Simple Factory**, enquanto o exportador utiliza **Factory Method**. No importador, a escolha pode ser centralizada; no exportador, cada tipo de exportação possui sua própria implementação para criação do documento.

> **Resposta das atividades:**  
> A injeção de dependências facilita os testes porque o `ServicoImportacao` pode receber um objeto substituto ou dublê no lugar da implementação real.

---

## Módulo 5 — Persistência, Casos de Uso e Arquitetura

Neste módulo o projeto passou por uma reorganização arquitetural maior. O domínio passou a trabalhar com a abstração `RepositorioLancamento`, enquanto as implementações concretas ficaram na infraestrutura.

Foi criada uma implementação em memória, `RepositorioLancamentoMemoria`, para armazenar os lançamentos durante a execução. Também foi criada a implementação `RepositorioLancamentoSQLite`, permitindo persistir os dados em um banco SQLite.

O `Lancamento` passou a possuir identidade própria, com um identificador atribuído pelo repositório. Dessa forma, o objeto pode ser identificado independentemente de seus valores.

A persistência em SQLite foi implementada sem colocar código de banco de dados dentro das classes de domínio. A infraestrutura é responsável por converter os dados entre o banco e os objetos do domínio.

O sistema também foi dividido em três camadas:

- **Domínio:** contém as regras e conceitos financeiros.
- **Aplicação:** contém os casos de uso e coordena as operações.
- **Infraestrutura:** contém detalhes técnicos, como SQLite, leitores, exportadores e implementações de repositórios.

Foi criado o caso de uso `ImportarExtrato`, responsável por coordenar a importação dos lançamentos e seu armazenamento no repositório. As dependências são recebidas pela aplicação através de abstrações, evitando que o caso de uso dependa diretamente de tecnologias específicas.

Também foi criado o módulo de composição, responsável por montar as dependências concretas da aplicação. Dessa forma, a escolha das implementações fica concentrada fora das camadas de domínio e aplicação.

Por fim, foram criados testes de arquitetura para verificar se as dependências entre as camadas seguem as regras definidas pelo projeto.

> **Resposta das atividades:**  
> A operação de repositório mais difícil de colocar no contrato foi a atualização, porque ela parece simples na implementação em memória, mas se torna necessária quando o armazenamento passa a ser feito em SQLite. O contrato precisa representar a necessidade do domínio/aplicação, independentemente da tecnologia utilizada.

> **Resposta das atividades:**  
> O domínio não deve conhecer SQLite ou qualquer outra tecnologia de persistência. Essas responsabilidades pertencem à infraestrutura, enquanto o domínio utiliza apenas a abstração do repositório.

> **Resposta das atividades:**  
> A aplicação não deve depender diretamente da infraestrutura. O contrato necessário para o caso de uso pertence à aplicação, e a infraestrutura fornece uma implementação desse contrato.

> **Resposta das atividades:**  
> O ponto responsável por escolher as implementações concretas é a raiz de composição. É nela que o sistema conecta o caso de uso às implementações de memória, SQLite e demais componentes necessários.

> **Resposta das atividades:**  
> Os testes de arquitetura ajudam a identificar dependências indevidas entre as camadas. No desenvolvimento do projeto, o teste identificou que a própria infraestrutura estava sendo contabilizada como uma dependência dela mesma, sendo necessário ajustar o teste para desconsiderar essa dependência interna.

## Decisões de projeto

**Fechamento:** utiliza uma referência para a lista de lançamentos, evitando duplicação de dados e mantendo a consistência com os lançamentos fornecidos à classe.

**Conciliação:** foi implementada como uma classe própria, pois sua função é comparar dois conjuntos de lançamentos, diferente do fechamento, que consolida um único conjunto.

**Estratégias separadas:** as estratégias de rendimento, juros e correção monetária possuem interfaces independentes: `EstrategiaRendimento`, `EstrategiaJuros` e `EstrategiaCorrecao`. Essa escolha foi feita porque cada conceito possui uma finalidade e uma forma de cálculo diferente. O rendimento pode acrescentar um percentual ao saldo, os juros podem ser simples ou compostos, e a correção monetária atualiza um valor conforme uma taxa. Dessa forma, cada interface possui suas próprias implementações, facilitando a manutenção e evitando misturar responsabilidades distintas.

**Escolha e armazenamento da estratégia:** na classe `Conta`, a estratégia de rendimento é passada como parâmetro para o método `calcular_saldo()`, em vez de ser armazenada como atributo da conta. Essa decisão permite escolher a regra no momento do cálculo, sem manter uma estratégia fixa durante toda a existência da conta. Assim, a mesma conta pode calcular o saldo sem rendimento ou aplicar um percentual, dependendo da estratégia recebida. As estratégias de juros e correção monetária também possuem interfaces próprias.

**Extensibilidade:** o padrão Strategy permite adicionar novas regras de cálculo sem modificar as classes existentes que utilizam a interface correspondente. Por exemplo, podemos criar uma classe `RendimentoMensal` que implemente `EstrategiaRendimento` e defina uma nova regra de rendimento. Depois de implementada, essa estratégia poderá ser utilizada por `Conta` por meio do método `calcular_saldo()`, sem necessidade de alterar o código interno desse método.

**Escolha do leitor:** o `CriadorImportador` ficou responsável por escolher o leitor, usando o banco de origem para criar o importador com `LeitorCSV` ou `LeitorJSON`.

**Simple Factory:** foi utilizada uma **Simple Factory** no importador, pois a escolha depende de um dado simples, o banco de origem, e pode ser centralizada no `CriadorImportador`.

**Importador e exportador:** o importador utiliza **Simple Factory**, pois a escolha depende do banco informado. O exportador utiliza **Factory Method**, pois cada subclasse implementa a criação do documento no seu próprio formato.

**Injeção de dependências:** ficou mais fácil testar o `ServicoImportacao`, pois ele recebe o `CriadorImportador`. Assim, esse colaborador pode ser substituído por um dublê sem alterar o serviço.

**Repositório:** a persistência foi abstraída por meio de `RepositorioLancamento`, permitindo que a aplicação utilize diferentes formas de armazenamento sem conhecer os detalhes da implementação.

**Identidade do lançamento:** o identificador pertence ao `Lancamento`, mas é atribuído pelo repositório no momento em que o objeto é persistido. A identidade só pode ser atribuída uma vez.

**Persistência:** foram utilizadas implementações distintas para memória e SQLite, mantendo o mesmo contrato de repositório. Isso permite testar o comportamento do sistema com diferentes formas de armazenamento.

**Separação em camadas:** o domínio concentra as regras financeiras, a aplicação coordena os casos de uso e a infraestrutura concentra detalhes técnicos e integrações externas.

**Injeção de dependências:** os casos de uso recebem suas dependências em vez de criá-las diretamente. Isso reduz o acoplamento e facilita a substituição das implementações durante os testes.

**Raiz de composição:** a criação dos objetos concretos fica concentrada em `composicao.py`, mantendo a escolha das tecnologias fora do domínio e da aplicação.

**Casos especiais:**

- Sem lançamentos no período: o extrato deve apresentar totais iguais a zero, conforme a implementação da classe.
- Diferença na conciliação: o sistema informa a divergência encontrada entre os conjuntos de lançamentos.
- Sem rendimento: a estratégia retorna o saldo calculado sem acréscimos.
- Taxa de rendimento igual a zero: o valor permanece inalterado.
- Percentual de rendimento inválido: `PercentualRendido` rejeita percentuais inferiores a 0 ou superiores a 100.
- Lançamento sem identidade: o repositório atribui a identidade quando o lançamento é adicionado.
- Lançamento já identificado: uma nova identidade não pode ser atribuída ao mesmo lançamento.
- Lançamento inexistente: o repositório informa erro ao tentar obter ou atualizar um lançamento que não existe.

## Testes

Os testes utilizam **Pytest** para verificar o comportamento das classes, estratégias, repositórios, casos de uso e regras arquiteturais.

Entre os cenários testados estão:

- Criação e validação de contas.
- Adição e remoção de lançamentos.
- Cálculo do saldo com receitas e despesas.
- Cálculo do saldo sem rendimento e com rendimento percentual.
- Cálculo de juros simples e compostos.
- Aplicação e ausência de correção monetária.
- Validação de percentuais de rendimento.
- Comportamentos com capital, taxa ou valores iguais a zero.
- Criação e atualização de lançamentos.
- Atribuição de identidade aos lançamentos.
- Operações do repositório em memória.
- Operações do repositório SQLite.
- Persistência e reconstrução de lançamentos.
- Importação de extratos.
- Exportação de relatórios.
- Injeção de dependências.
- Execução dos casos de uso.
- Dependências permitidas entre as camadas da aplicação.

Os testes ajudam a identificar erros e verificar se novas implementações continuam respeitando os comportamentos esperados.

## Autor

**William Roberto Nunes**

Bacharelado em Sistemas de Informação