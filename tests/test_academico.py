import csv
import io
import subprocess
import sys
import unittest

import app as app_module
from controle import ControleAcademico
from exceptions import (
    ErroAcademico,
    MatriculaDuplicadaError,
    NotaInvalidaError,
    RegistroNaoEncontradoError,
    TurmaLotadaError,
)
from models import Aluno, Pessoa, Professor


class ControleAcademicoTests(unittest.TestCase):
    def setUp(self) -> None:
        self.controle = ControleAcademico()

    def test_entidades_herdam_e_sobrescrevem_situacao(self) -> None:
        aluno = Aluno("Teste", "000", "TESTE01")
        professor = Professor("Professora", "001", "Matemática")

        self.assertIsInstance(aluno, Pessoa)
        self.assertIn("Aguardando", aluno.verificar_situacao())
        self.assertIn("Matemática", professor.verificar_situacao())

    def test_matricula_rejeita_duplicidade_e_turma_lotada(self) -> None:
        turma = self.controle.turmas[0]
        turma.limite_vagas = 1
        self.controle.matricular_aluno("ALU01", turma.codigo)

        with self.assertRaises(MatriculaDuplicadaError):
            self.controle.matricular_aluno("ALU01", turma.codigo)
        with self.assertRaises(TurmaLotadaError):
            self.controle.matricular_aluno("ALU02", turma.codigo)

    def test_notas_e_frequencias_validam_e_atualizam_registro(self) -> None:
        self.controle.matricular_aluno("ALU01", "TURMA01")
        self.controle.lancar_nota("ALU01", 8.5)
        self.controle.lancar_frequencia("ALU01", "TURMA01", True)
        self.controle.lancar_frequencia("ALU01", "TURMA01", False)

        self.assertEqual(self.controle.alunos[0].notas, [8.5])
        self.assertEqual(
            self.controle.turmas[0].matriculas[0].percentual_frequencia, 50.0
        )
        with self.assertRaises(NotaInvalidaError):
            self.controle.lancar_nota("ALU01", 10.1)
        with self.assertRaises(RegistroNaoEncontradoError):
            self.controle.lancar_frequencia("ALU02", "TURMA01", True)

    def test_entidades_sao_cadastradas_com_associacoes(self) -> None:
        curso = self.controle.cadastrar_curso("CURSO02", "Curso de Teste")
        professor = self.controle.cadastrar_professor(
            "Professora Teste", "444.444.444-44", "Matemática"
        )
        disciplina = self.controle.cadastrar_disciplina(
            "DISC02", "Álgebra", curso.codigo
        )
        turma = self.controle.abrir_turma(
            "TURMA02", disciplina.codigo, professor.cpf, 20
        )

        self.assertIs(turma.disciplina.curso, curso)
        self.assertIs(turma.professor, professor)

    def test_erros_de_regra_herdam_da_excecao_academica(self) -> None:
        for erro in (
            TurmaLotadaError,
            MatriculaDuplicadaError,
            NotaInvalidaError,
            RegistroNaoEncontradoError,
        ):
            with self.subTest(erro=erro.__name__):
                self.assertTrue(issubclass(erro, ErroAcademico))

    def test_exportacao_csv_usa_ponto_e_virgula_e_protege_texto(self) -> None:
        controle_original = app_module.controle
        app_module.controle = self.controle
        self.controle.alunos[0].nome = "=1+1"
        try:
            resposta = app_module.app.test_client().get("/exportar-csv")
        finally:
            app_module.controle = controle_original

        linhas = list(
            csv.reader(
                io.StringIO(resposta.data.decode("utf-8-sig")),
                delimiter=";",
            )
        )
        self.assertIn("Matrícula", linhas[0])
        self.assertTrue(any(linha[0] == "'=1+1" for linha in linhas[1:]))

    def test_cli_mantem_matricula_e_frequencia_funcionais(self) -> None:
        resultado = subprocess.run(
            [sys.executable, "main.py"],
            input="2\nALU01\nTURMA01\n5\nALU01\nTURMA01\ns\n6\n",
            text=True,
            capture_output=True,
            check=True,
        )

        self.assertIn("Aluno matriculado com sucesso.", resultado.stdout)
        self.assertIn("Frequência registrada com sucesso.", resultado.stdout)


if __name__ == "__main__":
    unittest.main()
