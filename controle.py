from exceptions import RegistroNaoEncontradoError
from models import Aluno, Curso, Disciplina, Matricula, Professor, Turma


class ControleAcademico:
    def __init__(self) -> None:
        self.alunos: list[Aluno] = []
        self.professores: list[Professor] = []
        self.cursos: list[Curso] = []
        self.disciplinas: list[Disciplina] = []
        self.turmas: list[Turma] = []
        self.carregar_dados_iniciais()

    def carregar_dados_iniciais(self) -> None:
        curso = self.cadastrar_curso("CURSO01", "Técnico em Informática")
        professor = self.cadastrar_professor(
            "Carlos Silva",
            "111.111.111-11",
            "Programação Orientada a Objetos",
        )
        self.cadastrar_aluno("Ana Souza", "222.222.222-22", "ALU01")
        self.cadastrar_aluno("Bruno Lima", "333.333.333-33", "ALU02")
        disciplina = self.cadastrar_disciplina(
            "DISC01", "Programação Orientada a Objetos", curso.codigo
        )
        self.abrir_turma("TURMA01", disciplina.codigo, professor.cpf, 30)

    def cadastrar_aluno(self, nome: str, cpf: str, matricula: str) -> Aluno:
        if any(aluno.matricula == matricula for aluno in self.alunos):
            raise ValueError(f"A matrícula {matricula} já está cadastrada.")
        aluno = Aluno(nome, cpf, matricula)
        self.alunos.append(aluno)
        return aluno

    def cadastrar_professor(
        self, nome: str, cpf: str, especialidade: str
    ) -> Professor:
        if any(professor.cpf == cpf for professor in self.professores):
            raise ValueError(f"O CPF {cpf} já está cadastrado.")
        professor = Professor(nome, cpf, especialidade)
        self.professores.append(professor)
        return professor

    def cadastrar_curso(self, codigo: str, nome: str) -> Curso:
        if any(curso.codigo == codigo for curso in self.cursos):
            raise ValueError(f"O curso {codigo} já está cadastrado.")
        curso = Curso(codigo, nome)
        self.cursos.append(curso)
        return curso

    def cadastrar_disciplina(
        self, codigo: str, nome: str, codigo_curso: str
    ) -> Disciplina:
        if any(disciplina.codigo == codigo for disciplina in self.disciplinas):
            raise ValueError(f"A disciplina {codigo} já está cadastrada.")
        curso = self._buscar_curso(codigo_curso)
        disciplina = Disciplina(codigo, nome, curso)
        self.disciplinas.append(disciplina)
        return disciplina

    def abrir_turma(
        self,
        codigo: str,
        codigo_disciplina: str,
        cpf_professor: str,
        capacidade: int,
    ) -> Turma:
        if any(turma.codigo == codigo for turma in self.turmas):
            raise ValueError(f"A turma {codigo} já está cadastrada.")
        disciplina = self._buscar_disciplina(codigo_disciplina)
        professor = self._buscar_professor(cpf_professor)
        turma = Turma(codigo, disciplina, professor, capacidade)
        self.turmas.append(turma)
        return turma

    def matricular_aluno(self, matricula: str, codigo_turma: str) -> Matricula:
        aluno = self._buscar_aluno(matricula)
        turma = self._buscar_turma(codigo_turma)
        registro = Matricula(aluno, turma)
        turma.adicionar_matricula(registro)
        return registro

    def lancar_nota(self, matricula: str, nota: float) -> None:
        aluno = self._buscar_aluno(matricula)
        aluno.registrar_nota(nota)

    def lancar_frequencia(
        self, matricula: str, codigo_turma: str, presente: bool
    ) -> None:
        aluno = self._buscar_aluno(matricula)
        turma = self._buscar_turma(codigo_turma)
        for registro in turma.matriculas:
            if registro.aluno.matricula == aluno.matricula:
                registro.registrar_frequencia(presente)
                return
        raise RegistroNaoEncontradoError(
            f"{matricula} não está matriculado na turma {codigo_turma}."
        )

    def _buscar_aluno(self, matricula: str) -> Aluno:
        for aluno in self.alunos:
            if aluno.matricula == matricula:
                return aluno
        raise RegistroNaoEncontradoError(
            f"Aluno com matrícula {matricula} não encontrado."
        )

    def _buscar_professor(self, cpf: str) -> Professor:
        for professor in self.professores:
            if professor.cpf == cpf:
                return professor
        raise RegistroNaoEncontradoError(f"Professor com CPF {cpf} não encontrado.")

    def _buscar_curso(self, codigo: str) -> Curso:
        for curso in self.cursos:
            if curso.codigo == codigo:
                return curso
        raise RegistroNaoEncontradoError(f"Curso {codigo} não encontrado.")

    def _buscar_disciplina(self, codigo: str) -> Disciplina:
        for disciplina in self.disciplinas:
            if disciplina.codigo == codigo:
                return disciplina
        raise RegistroNaoEncontradoError(f"Disciplina {codigo} não encontrada.")

    def _buscar_turma(self, codigo: str) -> Turma:
        for turma in self.turmas:
            if turma.codigo == codigo:
                return turma
        raise RegistroNaoEncontradoError(f"Turma {codigo} não encontrada.")
