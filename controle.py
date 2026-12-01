from exceptions import MatriculaDuplicadaError, TurmaLotadaError
from models import Aluno, Disciplina, Professor, Turma


class ControleAcademico:
    def __init__(self) -> None:
        self.alunos: list[Aluno] = []
        self.professores: list[Professor] = []
        self.disciplinas: list[Disciplina] = []
        self.turmas: list[Turma] = []
        self.carregar_dados_iniciais()

    def carregar_dados_iniciais(self) -> None:
        professor = Professor("Carlos Silva", "111.111.111-11", "PROF01")
        alunos = [
            Aluno("Ana Souza", "222.222.222-22", "ALU01"),
            Aluno("Bruno Lima", "333.333.333-33", "ALU02"),
        ]
        disciplina = Disciplina(
            "Programação Orientada a Objetos", "Técnico em Informática"
        )
        turma = Turma("TURMA01", disciplina, professor, 30)

        self.professores.append(professor)
        self.alunos.extend(alunos)
        self.disciplinas.append(disciplina)
        self.turmas.append(turma)

    def matricular_aluno(self, matricula: str, codigo_turma: str) -> None:
        aluno = self._buscar_aluno(matricula)
        turma = self._buscar_turma(codigo_turma)

        if any(matriculado.matricula == matricula for matriculado in turma.alunos):
            raise MatriculaDuplicadaError(
                f"{matricula} já está matriculado em {codigo_turma}."
            )
        if len(turma.alunos) >= turma.limite_vagas:
            raise TurmaLotadaError(f"A turma {codigo_turma} está lotada.")

        turma.alunos.append(aluno)

    def lancar_nota(self, matricula: str, nota: float) -> None:
        aluno = self._buscar_aluno(matricula)
        if not 0 <= nota <= 10:
            raise ValueError("A nota deve estar entre 0 e 10.")
        aluno.notas.append(nota)

    def _buscar_aluno(self, matricula: str) -> Aluno:
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                return aluno
        raise ValueError(f"Aluno com matrícula {matricula} não encontrado.")

    def _buscar_turma(self, codigo: str) -> Turma:
        for turma in self.turmas:
            if turma.codigo == codigo:
                return turma
        raise ValueError(f"Turma {codigo} não encontrada.")
