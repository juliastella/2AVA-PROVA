from controle import ControleAcademico
from exceptions import (
    MatriculaDuplicadaError,
    NotaInvalidaError,
    RegistroNaoEncontradoError,
    TurmaLotadaError,
)


def listar_alunos(controle: ControleAcademico) -> None:
    print("\nAlunos:")
    for aluno in controle.alunos:
        notas = ", ".join(f"{nota:.1f}" for nota in aluno.notas) or "sem notas"
        print(f"- {aluno.matricula}: {aluno.nome} (notas: {notas})")


def listar_turmas(controle: ControleAcademico) -> None:
    print("\nTurmas:")
    for turma in controle.turmas:
        total = len(turma.matriculas)
        print(
            f"- {turma.codigo}: {turma.disciplina.nome} | "
            f"Prof. {turma.professor.nome} | "
            f"{total}/{turma.limite_vagas} vagas ocupadas"
        )


def executar() -> None:
    controle = ControleAcademico()
    print("Secretaria Escolar - dados fictícios carregados.")

    while True:
        print(
            "\n1. Listar alunos\n"
            "2. Matricular aluno em turma\n"
            "3. Lançar nota\n"
            "4. Listar turmas\n"
            "5. Registrar frequência\n"
            "6. Sair"
        )
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            listar_alunos(controle)
        elif opcao == "2":
            matricula = input("Matrícula do aluno: ").strip()
            codigo_turma = input("Código da turma: ").strip()
            try:
                controle.matricular_aluno(matricula, codigo_turma)
                print("Aluno matriculado com sucesso.")
            except (
                MatriculaDuplicadaError,
                TurmaLotadaError,
                RegistroNaoEncontradoError,
            ) as erro:
                print(f"Não foi possível matricular: {erro}")
        elif opcao == "3":
            matricula = input("Matrícula do aluno: ").strip()
            try:
                nota = float(input("Nota (0 a 10): ").strip())
                controle.lancar_nota(matricula, nota)
                print("Nota lançada com sucesso.")
            except (
                NotaInvalidaError,
                RegistroNaoEncontradoError,
                ValueError,
            ) as erro:
                print(f"Não foi possível lançar a nota: {erro}")
        elif opcao == "4":
            listar_turmas(controle)
        elif opcao == "5":
            matricula = input("Matrícula do aluno: ").strip()
            codigo_turma = input("Código da turma: ").strip()
            presenca = input("Presente? (s/n): ").strip().lower()
            if presenca not in {"s", "n"}:
                print("Informe 's' para sim ou 'n' para não.")
                continue
            try:
                controle.lancar_frequencia(
                    matricula, codigo_turma, presenca == "s"
                )
                print("Frequência registrada com sucesso.")
            except RegistroNaoEncontradoError as erro:
                print(f"Não foi possível registrar a frequência: {erro}")
        elif opcao == "6":
            print("Até logo!")
            break
        else:
            print("Opção inválida. Escolha um número de 1 a 6.")