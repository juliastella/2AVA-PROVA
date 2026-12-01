# Secretaria Escolar

Projeto didático de secretaria escolar. Permite consultar alunos e turmas,
matricular alunos, lançar notas, registrar frequências e exportar um relatório
CSV. Os dados fictícios ficam em memória e são reiniciados quando o programa
encerra; não há banco de dados nem leitura ou gravação de arquivos de dados.

## Estrutura do projeto

```text
2ava-prova/
├── app.py                    # Rotas da interface web e exportação CSV
├── cli.py                    # Menu interativo no terminal
├── controle.py               # Regras de negócio e listas do sistema
├── docs/
│   └── controle_academico.mdj # Projeto UML editável no StarUML
├── exceptions.py             # Exceções acadêmicas personalizadas
├── main.py                   # Ponto de entrada do menu de terminal
├── models.py                 # Classes do domínio acadêmico
├── requirements.txt          # Dependências Python
├── templates/
│   └── index.html            # Tela Bootstrap renderizada pelo Flask
├── tests/
│   └── test_academico.py     # Testes das regras e dos fluxos principais
├── .gitignore                # Arquivos locais ignorados pelo Git
└── README.md                 # Este guia
```

## Arquivos e classes

### `models.py` — entidades e relacionamentos

- **`Pessoa`** é a classe base com nome e CPF encapsulados em atributos
  protegidos. As propriedades validam os valores; `verificar_situacao()` fornece
  o comportamento comum.
- **`Aluno`** herda de `Pessoa` e acrescenta matrícula e notas. Seu método
  `verificar_situacao()` informa se aguarda notas ou quantas foram lançadas.
- **`Professor`** herda de `Pessoa` e acrescenta a especialidade. Também
  sobrescreve `verificar_situacao()` para descrever o professor.
- **`Curso`** representa um curso, identificado por código e nome.
- **`Disciplina`** representa uma disciplina associada a um `Curso`.
- **`Turma`** associa uma disciplina e um professor, controla o limite de vagas
  e mantém as matrículas. A propriedade `alunos` permite consultar os alunos da
  turma.
- **`Matricula`** associa um aluno a uma turma e guarda os registros de presença
  e o percentual de frequência.

As propriedades (`@property` e `@setter`) controlam a leitura e a alteração de
atributos. Listas expostas por `notas`, `matriculas` e `frequencias` são cópias,
para que alterações externas não modifiquem diretamente o estado interno.

### `exceptions.py` — erros do domínio

`ErroAcademico` é a exceção base. As exceções específicas herdam dela:

- `TurmaLotadaError`: não há vagas para a matrícula.
- `MatriculaDuplicadaError`: o aluno já está na turma.
- `NotaInvalidaError`: a nota não é um número entre 0 e 10.
- `RegistroNaoEncontradoError`: aluno, curso, disciplina, professor, turma ou
  matrícula não foi localizado.

### `controle.py` — controlador acadêmico

A classe `ControleAcademico` mantém as listas de alunos, professores, cursos,
disciplinas e turmas. Ao iniciar, `carregar_dados_iniciais()` cria exemplos
fictícios para facilitar a demonstração.

Seus métodos concentram as regras usadas pelas duas interfaces:

- `cadastrar_aluno()`, `cadastrar_professor()`, `cadastrar_curso()` e
  `cadastrar_disciplina()` criam entidades.
- `abrir_turma()` associa disciplina e professor e define a capacidade.
- `matricular_aluno()` verifica registros, duplicidade e vagas.
- `lancar_nota()` valida e registra uma nota.
- `lancar_frequencia()` registra presença ou ausência de um aluno matriculado.

### `app.py` e `templates/index.html` — interface web

`app.py` cria a aplicação Flask e define as rotas:

| Rota | Ação |
| --- | --- |
| `/` | Exibe o painel com alunos e turmas. |
| `/matricular` | Processa a matrícula enviada pelo formulário. |
| `/lancar-nota` | Valida e registra uma nota. |
| `/lancar-frequencia` | Registra presença ou ausência na turma. |
| `/exportar-csv` | Baixa o relatório escolar em CSV. |

As rotas tratam erros acadêmicos e mostram mensagens no painel. O CSV usa `;`
como separador e codificação compatível com Excel em português.
`templates/index.html` contém os formulários, tabelas e estilos Bootstrap. O
Bootstrap é carregado por CDN; a conexão com a internet é necessária para os
estilos.

### `cli.py` e `main.py` — interface de terminal

`main.py` chama a função `executar()` de `cli.py`. O menu oferece as ações de
listar alunos, matricular, lançar nota, listar turmas, registrar frequência e
sair. A CLI usa o mesmo `ControleAcademico` e as mesmas regras da interface web.

### `requirements.txt`, `.gitignore` e testes

- `requirements.txt` lista o Flask, necessário para a interface web.
- `.gitignore` evita versionar o ambiente virtual `.venv` e os caches Python.
- `tests/test_academico.py` verifica herança e polimorfismo, associações,
  matrículas, limites de vagas, notas, frequências, exportação CSV e CLI.

## Fluxo das operações

### Pela interface web

1. O usuário abre o painel e envia um formulário em `index.html`.
2. O navegador envia os dados para a rota correspondente em `app.py`.
3. A rota chama o método apropriado de `ControleAcademico`.
4. O controlador consulta ou altera as entidades de `models.py`.
5. Se uma regra não for atendida, uma exceção acadêmica é levantada e a rota
   apresenta uma mensagem; caso contrário, apresenta uma confirmação.

### Pelo terminal

1. `main.py` inicia `cli.executar()`.
2. `cli.py` lê a opção e os dados digitados.
3. A CLI chama o mesmo controlador e apresenta o resultado ou o erro.

## Diagrama UML e evolução do projeto

O arquivo [docs/controle_academico.mdj](docs/controle_academico.mdj) é o modelo
UML editável do sistema, criado no formato de projeto do StarUML. Ele documenta
o desenho planejado antes e durante a implementação; não é executado pelo
programa.

O modelo contém quatro visões:

1. **Casos de uso** — descreve as ações dos usuários, como cadastrar e listar
   registros, abrir turmas, matricular alunos, lançar notas e frequência e
   consultar o boletim.
2. **Diagrama de classes** — mostra as entidades acadêmicas, suas
   responsabilidades, herança e relacionamentos. A implementação atual
   distribui essas classes entre `models.py`, `controle.py` e `exceptions.py`.
3. **Diagrama de sequência de matrícula** — detalha a interação entre o menu,
   o controlador, o aluno e a turma ao validar uma matrícula e registrar sua
   associação.
4. **Diagrama de atividades de situação final** — especifica a validação de
   duas notas e da frequência, o cálculo da média e os possíveis resultados
   acadêmicos.

### Como o modelo foi traduzido para código

As entidades do diagrama foram implementadas como classes Python. `Pessoa` é a
base de `Aluno` e `Professor`; `Disciplina` referencia um `Curso`; `Turma`
associa professor e disciplina e contém objetos `Matricula`. O
`ControleAcademico` centraliza as coleções e as regras, enquanto a CLI e as
rotas Flask chamam esse mesmo controlador. Assim, a regra de vagas e
duplicidade não precisa ser reimplementada em cada interface.

### Melhorias já incorporadas

- Exceções acadêmicas têm uma classe base comum e são tratadas para apresentar
  mensagens compreensíveis ao usuário.
- Propriedades e atributos protegidos validam dados e protegem as coleções
  internas.
- Matrícula associa aluno e turma; a frequência é registrada nessa associação.
- A interface web em Bootstrap complementa a CLI e oferece exportação CSV com
  separador `;`.
- Testes automatizados cobrem herança, associações, validações, exportação e
  uso da CLI.

### Próximos alinhamentos com o diagrama

O UML também descreve campos como e-mail, SIAPE/titulação, carga horária e
semestre, além de uma situação acadêmica calculada. Esses itens ainda não estão
todos presentes na implementação atual. Em particular, o diagrama de atividades
prevê duas notas, média `(nota1 + nota2) / 2`, frequência mínima de 75% e
resultados como aprovado, prova final ou reprovação. O sistema atual aceita
notas individuais e calcula a frequência registrada, mas ainda não aplica essas
regras de aprovação. Implementá-las por matrícula é uma evolução futura que
aproximaria o código do modelo UML.

## Como executar

### Interface web

Na pasta do projeto, crie o ambiente virtual, instale as dependências e inicie
o servidor:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Abra <http://127.0.0.1:5000> no navegador. Se a porta 5000 já estiver ocupada,
use:

```bash
.venv/bin/python -m flask --app app run --port 5001
```

Nesse caso, abra <http://127.0.0.1:5001>.

### Menu de terminal

```bash
.venv/bin/python main.py
```

### Testes

```bash
.venv/bin/python -m unittest discover -s tests -v
```
