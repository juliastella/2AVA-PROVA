from __future__ import annotations

from exceptions import MatriculaDuplicadaError, NotaInvalidaError, TurmaLotadaError


def _validar_texto(valor: str, campo: str) -> str:
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} não pode ficar vazio.")
    return valor.strip()


class Pessoa:
    def __init__(self, nome: str, cpf: str) -> None:
        self.nome = nome
        self.cpf = cpf

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        self._nome = _validar_texto(valor, "Nome")

    @property
    def cpf(self) -> str:
        return self._cpf

    @cpf.setter
    def cpf(self, valor: str) -> None:
        self._cpf = _validar_texto(valor, "CPF")

    def verificar_situacao(self) -> str:
        return f"Cadastro ativo para {self.nome}."


class Aluno(Pessoa):
    def __init__(self, nome: str, cpf: str, matricula: str) -> None:
        super().__init__(nome, cpf)
        self.matricula = matricula
        self._notas: list[float] = []

    @property
    def matricula(self) -> str:
        return self._matricula

    @matricula.setter
    def matricula(self, valor: str) -> None:
        self._matricula = _validar_texto(valor, "Matrícula")

    @property
    def notas(self) -> list[float]:
        return self._notas.copy()

    @notas.setter
    def notas(self, valores: list[float]) -> None:
        novas_notas = []
        for nota in valores:
            if isinstance(nota, bool) or not isinstance(nota, (int, float)):
                raise NotaInvalidaError("A nota deve ser um número entre 0 e 10.")
            if not 0 <= nota <= 10:
                raise NotaInvalidaError("A nota deve estar entre 0 e 10.")
            novas_notas.append(float(nota))
        self._notas = novas_notas

    def registrar_nota(self, nota: float) -> None:
        if isinstance(nota, bool) or not isinstance(nota, (int, float)):
            raise NotaInvalidaError("A nota deve ser um número entre 0 e 10.")
        if not 0 <= nota <= 10:
            raise NotaInvalidaError("A nota deve estar entre 0 e 10.")
        self._notas.append(float(nota))

    def verificar_situacao(self) -> str:
        quantidade = len(self._notas)
        if quantidade == 0:
            return "Aguardando lançamento de notas."
        return f"{quantidade} nota(s) lançada(s)."


class Professor(Pessoa):
    def __init__(self, nome: str, cpf: str, especialidade: str) -> None:
        super().__init__(nome, cpf)
        self.especialidade = especialidade

    @property
    def especialidade(self) -> str:
        return self._especialidade

    @especialidade.setter
    def especialidade(self, valor: str) -> None:
        self._especialidade = _validar_texto(valor, "Especialidade")

    def verificar_situacao(self) -> str:
        return f"Professor ativo — especialidade: {self.especialidade}."


class Curso:
    def __init__(self, codigo: str, nome: str) -> None:
        self.codigo = codigo
        self.nome = nome

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        self._codigo = _validar_texto(valor, "Código do curso")

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        self._nome = _validar_texto(valor, "Nome do curso")


class Disciplina:
    def __init__(self, codigo: str, nome: str, curso: Curso) -> None:
        self.codigo = codigo
        self.nome = nome
        self.curso = curso

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        self._codigo = _validar_texto(valor, "Código da disciplina")

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        self._nome = _validar_texto(valor, "Nome da disciplina")

    @property
    def curso(self) -> Curso:
        return self._curso

    @curso.setter
    def curso(self, valor: Curso) -> None:
        if not isinstance(valor, Curso):
            raise TypeError("A disciplina deve estar associada a um curso.")
        self._curso = valor


class Matricula:
    def __init__(self, aluno: Aluno, turma: Turma) -> None:
        self._aluno = aluno
        self._turma = turma
        self._frequencias: list[bool] = []

    @property
    def aluno(self) -> Aluno:
        return self._aluno

    @property
    def turma(self) -> Turma:
        return self._turma

    @property
    def frequencias(self) -> list[bool]:
        return self._frequencias.copy()

    @property
    def percentual_frequencia(self) -> float | None:
        if not self._frequencias:
            return None
        presencas = sum(self._frequencias)
        return presencas / len(self._frequencias) * 100

    def registrar_frequencia(self, presente: bool) -> None:
        if not isinstance(presente, bool):
            raise ValueError("A frequência deve ser informada como presente/ausente.")
        self._frequencias.append(presente)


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
        self._matriculas: list[Matricula] = []

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        self._codigo = _validar_texto(valor, "Código da turma")

    @property
    def disciplina(self) -> Disciplina:
        return self._disciplina

    @disciplina.setter
    def disciplina(self, valor: Disciplina) -> None:
        if not isinstance(valor, Disciplina):
            raise TypeError("A turma deve estar associada a uma disciplina.")
        self._disciplina = valor

    @property
    def professor(self) -> Professor:
        return self._professor

    @professor.setter
    def professor(self, valor: Professor) -> None:
        if not isinstance(valor, Professor):
            raise TypeError("A turma deve estar associada a um professor.")
        self._professor = valor

    @property
    def limite_vagas(self) -> int:
        return self._limite_vagas

    @limite_vagas.setter
    def limite_vagas(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
            raise ValueError("A capacidade da turma deve ser um inteiro positivo.")
        self._limite_vagas = valor

    @property
    def matriculas(self) -> list[Matricula]:
        return self._matriculas.copy()

    @property
    def alunos(self) -> list[Aluno]:
        return [matricula.aluno for matricula in self._matriculas]

    @property
    def vagas_disponiveis(self) -> int:
        return self.limite_vagas - len(self._matriculas)

    def adicionar_matricula(self, matricula: Matricula) -> None:
        if any(
            existente.aluno.matricula == matricula.aluno.matricula
            for existente in self._matriculas
        ):
            raise MatriculaDuplicadaError(
                f"{matricula.aluno.matricula} já está matriculado em {self.codigo}."
            )
        if self.vagas_disponiveis <= 0:
            raise TurmaLotadaError(f"A turma {self.codigo} está lotada.")
        self._matriculas.append(matricula)
