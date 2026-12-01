class Pessoa:
    def __init__(self, nome: str, cpf: str) -> None:
        self._nome = nome
        self._cpf = cpf

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def cpf(self) -> str:
        return self._cpf


class Aluno(Pessoa):
    def __init__(self, nome: str, cpf: str, matricula: str) -> None:
        super().__init__(nome, cpf)
        self.matricula = matricula
        self.notas: list[float] = []


class Professor(Pessoa):
    def __init__(self, nome: str, cpf: str, registro: str) -> None:
        super().__init__(nome, cpf)
        self.registro = registro


class Disciplina:
    def __init__(self, nome: str, curso: str) -> None:
        self.nome = nome
        self.curso = curso


class Turma:
    def __init__(
        self,
        codigo: str,
        disciplina: Disciplina,
        professor: Professor,
        limite_vagas: int,
    ) -> None:
        self.codigo = codigo
        self.disciplina = disciplina
        self.professor = professor
        self.limite_vagas = limite_vagas
        self.alunos: list[Aluno] = []