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
ou
```bash
python -m  pytest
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
>
> ## Módulo 6 — Eventos

Neste módulo o projeto passou a trabalhar com eventos de domínio, permitindo que diferentes partes do sistema reajam a acontecimentos sem que os casos de uso precisem conhecer diretamente todos os componentes envolvidos.

Inicialmente, foi estudado o padrão **Observer**, que permite que objetos interessados sejam avisados quando determinada operação acontece. No Projeto Financeiro, essa ideia foi aplicada ao registro de lançamentos, pois uma mesma operação pode gerar diferentes reações, como registrar uma auditoria, emitir uma notificação e verificar se uma meta financeira foi ultrapassada.

Depois, essa estrutura evoluiu para um **barramento de eventos**, que centraliza a publicação e a inscrição dos interessados. Foi criado o evento `LancamentoRegistrado`, representando o fato de que um lançamento foi registrado. O caso de uso `RegistrarLancamento` publica esse evento depois de armazenar o lançamento no repositório.

Também foram criados os manipuladores `RegistrarAuditoria`, `RegistrarNotificacao` e `AlertaMetaEstourada`. Cada um possui uma responsabilidade específica e pode reagir ao evento sem que o caso de uso precise conhecer suas implementações.

O projeto também passou a tratar as falhas dos manipuladores. O `BarramentoMemoria` permite receber uma função `ao_falhar`, que registra os erros ocorridos durante o processamento e permite que os próximos manipuladores continuem sendo executados.

Além disso, foi criada a classe `Meta`, responsável por representar um limite financeiro associado a uma categoria. O manipulador `AlertaMetaEstourada` acumula os valores dos lançamentos da categoria e identifica quando o limite definido foi ultrapassado.

Na sequência, foi criada a camada de entrada, organizada no pacote `financeiro/entrada/`. Essa camada contém o cenário demonstrativo, o menu interativo e o ponto de entrada principal. Também foi implementado o caso de uso `ListarLancamentos`, permitindo consultar os lançamentos armazenados.

O arquivo `main.py` passou a ser o ponto de partida da aplicação, enquanto `cenario.py` demonstra o funcionamento do sistema com dados fixos e `menu.py` permite a interação pelo terminal. Dessa forma, a interface fica separada das camadas internas e utiliza os casos de uso disponibilizados pela raiz de composição.

Por fim, no capítulo bônus, foi escolhido o padrão **Decorator** para adicionar registros de execução ao caso de uso `ImportarExtrato`. Foi criada a classe `ComLog`, que envolve o caso de uso original e registra o início da importação, sua conclusão e possíveis falhas, sem modificar a implementação de `ImportarExtrato`.

> **Resposta das atividades:**  
> O registro de um lançamento é a responsabilidade principal do caso de uso `RegistrarLancamento`. A auditoria, a notificação e a verificação de metas são reações ao acontecimento e, por isso, não precisam fazer parte da lógica principal do caso de uso. Separar essas responsabilidades permite adicionar novos comportamentos sem modificar a operação de registro.

> **Resposta das atividades:**  
> O Observer permite que diferentes componentes sejam avisados quando um lançamento é registrado. Entretanto, manter uma lista de observadores dentro de cada caso de uso gera repetição e faz com que cada observador fique associado a um tipo específico de acontecimento. Por isso, a solução evoluiu para um barramento de eventos, que centraliza as inscrições e publicações.

> **Resposta das atividades:**  
> O evento `LancamentoRegistrado` carrega o próprio objeto `Lancamento`, pois os manipuladores precisam acessar informações como valor, categoria, descrição e data. Dessa forma, eles conseguem executar suas responsabilidades sem precisar reconstruir o objeto ou realizar uma nova consulta ao repositório.

> **Resposta das atividades:**  
> O evento é publicado pelo caso de uso `RegistrarLancamento`, depois que o lançamento é armazenado no repositório. Assim, os manipuladores recebem a informação de que o registro realmente aconteceu, e não uma intenção de registrar um lançamento.

> **Resposta das atividades:**  
> A interface foi separada em uma quarta camada, chamada `entrada`. Ela recebe os dados do usuário, chama os casos de uso e apresenta os resultados. O domínio e a aplicação não precisam conhecer o menu ou o terminal, e a camada de entrada não deve importar diretamente a infraestrutura.

> **Resposta das atividades:**  
> O cenário demonstrativo utiliza dados fixos para mostrar o funcionamento do sistema, enquanto o menu permite que o usuário escolha as operações. O `main.py` centraliza a inicialização e entrega à interface a aplicação já montada pela raiz de composição.

> **Resposta das atividades:**  
> Quando o alerta de meta estourada lança uma exceção, o lançamento já foi armazenado antes da publicação do evento. Para evitar que a falha de um manipulador interrompa os demais ou faça a operação parecer malsucedida, foi escolhida a estratégia de isolar e registrar a falha. A função `ao_falhar` registra a ocorrência na auditoria e no mecanismo de log, permitindo que os próximos manipuladores continuem sendo executados.

> **Resposta das atividades:**  
> O repositório persiste os lançamentos quando a aplicação utiliza SQLite. A meta, os registros de auditoria, as notificações e os estados internos dos manipuladores permanecem em memória e não são preservados após o encerramento do processo. Para tornar o sistema mais completo, seria necessário implementar a persistência dessas informações.

> **Resposta das atividades:**  
> O padrão Decorator foi escolhido porque a importação precisava registrar informações de execução sem adicionar essa responsabilidade diretamente ao caso de uso `ImportarExtrato`. O `ComLog` envolve o caso de uso, executa os registros antes e depois da operação e propaga novamente as exceções quando ocorre uma falha.

> **Resposta das atividades:**  
> Uma alternativa considerada seria adicionar os registros diretamente em `ImportarExtrato`. Essa solução foi descartada porque misturaria a lógica de importação com a responsabilidade de logging. O Decorator permite acrescentar esse comportamento sem modificar o caso de uso original, embora introduza uma classe adicional e uma camada de delegação.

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

**Observer e eventos:** inicialmente, foi estudado o padrão Observer para permitir que diferentes componentes reagissem ao registro de um lançamento. A solução evoluiu para um barramento de eventos, evitando manter listas de observadores dentro de cada caso de uso. Assim, `RegistrarLancamento` publica `LancamentoRegistrado`, e os componentes interessados se inscrevem no barramento.

**Evento de domínio:** `LancamentoRegistrado` representa um fato que já aconteceu. O evento utiliza o nome no passado e é imutável por meio de `@dataclass(frozen=True)`. Ele carrega o objeto `Lancamento`, permitindo que os manipuladores acessem as informações necessárias para executar suas responsabilidades.

**Publicação dos eventos:** o caso de uso `RegistrarLancamento` publica o evento somente depois de adicionar o lançamento ao repositório. Essa ordem garante que os manipuladores recebam a notificação depois que o registro já foi realizado.

**Barramento de eventos:** a abstração `BarramentoEventos` pertence à aplicação, enquanto `BarramentoMemoria` implementa o contrato na infraestrutura. O barramento centraliza as inscrições e publicações, permitindo que os casos de uso desconheçam quais componentes estão reagindo aos acontecimentos.

**Manipuladores:** `RegistrarAuditoria`, `RegistrarNotificacao` e `AlertaMetaEstourada` são responsáveis por reagir ao evento `LancamentoRegistrado`. Cada manipulador possui uma responsabilidade independente, e novos comportamentos podem ser adicionados por meio de novas inscrições, sem modificar `RegistrarLancamento`.

**Falhas nos manipuladores:** foi utilizada uma função `ao_falhar` no `BarramentoMemoria` para tratar exceções durante a execução dos manipuladores. A falha é registrada na auditoria e no mecanismo de log, enquanto os próximos manipuladores continuam sendo executados. Essa decisão evita que uma falha secundária faça a operação principal parecer que não foi concluída.

**Meta financeira:** a classe `Meta` representa um limite de gastos associado a uma categoria. O método `verificar()` compara o total acumulado com o limite definido e retorna verdadeiro quando o valor ultrapassa a meta. O limite precisa ser positivo.

**Alerta de meta:** `AlertaMetaEstourada` acompanha os lançamentos de uma categoria e acumula seus valores. Quando o total ultrapassa o limite da meta, o manipulador sinaliza a ocorrência por meio de uma exceção. Dessa forma, a regra de alerta fica separada do caso de uso que registra o lançamento.

**Camada de entrada:** foi criada a camada `entrada` para separar a interação com o usuário das regras internas do sistema. Ela funciona como um adaptador de entrada e pode ser substituída por outra interface, como uma API REST ou uma interface gráfica, sem exigir que o domínio conheça esses detalhes.

**Cenário demonstrativo:** `cenario.py` utiliza dados fixos para demonstrar o registro de lançamentos, a publicação de eventos, a execução dos manipuladores e o estouro de uma meta. Essa implementação facilita a demonstração do funcionamento do sistema sem depender de entradas manuais.

**Menu interativo:** `menu.py` permite que o usuário escolha as operações disponíveis no terminal. A interface recebe os casos de uso já configurados, apresenta os resultados e traduz exceções para mensagens compreensíveis.

**Ponto de entrada:** `main.py` centraliza a inicialização do programa e chama o cenário demonstrativo ou o menu. Dessa forma, existe um único ponto de partida para executar a aplicação.

**Persistência e dados temporários:** os lançamentos podem ser armazenados em memória ou SQLite, conforme a configuração da raiz de composição. Entretanto, a meta, a auditoria e as notificações permanecem em memória. Essa diferença deve ser considerada ao reiniciar a aplicação.

**Tratamento de falhas:** o lançamento é armazenado antes da publicação do evento. Por isso, uma falha em um manipulador não desfaz automaticamente o registro. O barramento isola e registra a falha, mas não garante que todas as reações sejam concluídas. Essa situação representa uma forma de consistência eventual e exige acompanhamento dos erros registrados.

**Padrão Decorator:** foi utilizado o padrão Decorator na classe `ComLog`, que envolve `ImportarExtrato` e adiciona registros de execução sem modificar o caso de uso original. O decorador registra o início da operação, a quantidade de lançamentos importados e eventuais falhas.

**Escolha do Decorator:** o padrão foi escolhido porque o registro de logs é uma responsabilidade adicional à importação. Uma alternativa seria implementar os registros diretamente em `ImportarExtrato`, mas isso aumentaria as responsabilidades da classe. O Decorator mantém essa funcionalidade separada e permite adicionar outros comportamentos semelhantes futuramente.

**Custos do Decorator:** a solução introduz uma classe adicional e uma camada de delegação entre quem utiliza o caso de uso e sua implementação original. Em contrapartida, permite adicionar comportamentos sem modificar a lógica de importação. O decorador também preserva o resultado da execução e propaga as exceções ocorridas.

**Testes do Decorator:** foram criados testes para verificar os registros de início e conclusão, a quantidade de lançamentos importados, o registro de falhas e a propagação das exceções. Também foi testado se a raiz de composição disponibiliza o caso de uso já envolvido pelo decorador.

**Casos especiais:**

- Sem lançamentos no período: o extrato deve apresentar totais iguais a zero, conforme a implementação da classe.
- Diferença na conciliação: o sistema informa a divergência encontrada entre os conjuntos de lançamentos.
- Sem rendimento: a estratégia retorna o saldo calculado sem acréscimos.
- Taxa de rendimento igual a zero: o valor permanece inalterado.
- Percentual de rendimento inválido: `PercentualRendido` rejeita percentuais inferiores a 0 ou superiores a 100.
- Lançamento sem identidade: o repositório atribui a identidade quando o lançamento é adicionado.
- Lançamento já identificado: uma nova identidade não pode ser atribuída ao mesmo lançamento.
- Lançamento inexistente: o repositório informa erro ao tentar obter ou atualizar um lançamento que não existe.
- - Evento sem manipuladores inscritos: o barramento não executa nenhuma reação.
- Lançamento registrado: o evento `LancamentoRegistrado` é publicado depois que o lançamento é armazenado.
- Meta não ultrapassada: o manipulador não gera alerta enquanto o total permanece dentro do limite.
- Meta ultrapassada: o manipulador `AlertaMetaEstourada` sinaliza a ocorrência quando o total supera o limite.
- Falha em manipulador sem tratamento configurado: a exceção é propagada e interrompe as próximas reações.
- Falha em manipulador com `ao_falhar`: a ocorrência é registrada e os próximos manipuladores continuam sendo executados.
- Lançamento após falha de manipulador: o registro permanece armazenado, pois a persistência acontece antes da publicação do evento.
- Execução do cenário demonstrativo: utiliza dados fixos para apresentar as operações do sistema.
- Entrada inválida no menu: a interface informa o erro sem precisar modificar as regras do domínio.
- Importação concluída: o `ComLog` registra a quantidade de lançamentos importados.
- Falha durante a importação: o `ComLog` registra a exceção e a propaga novamente.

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
- - Criação e validação de metas financeiras.
- Verificação de limites de metas.
- Criação e imutabilidade dos eventos de domínio.
- Publicação de eventos de domínio.
- Inscrição de manipuladores no barramento.
- Entrega de eventos aos manipuladores correspondentes.
- Ordem de execução dos manipuladores.
- Publicação sem manipuladores inscritos.
- Registro de auditoria dos acontecimentos.
- Registro de notificações.
- Verificação de metas por meio de manipuladores.
- Tratamento de falhas durante a execução dos manipuladores.
- Continuidade da execução após uma falha isolada.
- Persistência do lançamento mesmo quando um manipulador falha.
- Consulta dos lançamentos por meio de `ListarLancamentos`.
- Execução do cenário demonstrativo.
- Funcionamento do menu interativo.
- Tradução de exceções para mensagens da interface.
- Integração entre a camada de entrada e a raiz de composição.
- Regras de dependência da quarta camada.
- Registro de início e conclusão da importação pelo Decorator.
- Registro e propagação de falhas pelo Decorator.
- Integração do Decorator na composição da aplicação.

Os testes ajudam a identificar erros e verificar se novas implementações continuam respeitando os comportamentos esperados.

## Autor

**William Roberto Nunes**

Bacharelado em Sistemas de Informação