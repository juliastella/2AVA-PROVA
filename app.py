import csv
import io
import secrets

from flask import Flask, flash, redirect, render_template, request, send_file, url_for

from controle import ControleAcademico
from exceptions import (
    MatriculaDuplicadaError,
    NotaInvalidaError,
    RegistroNaoEncontradoError,
    TurmaLotadaError,
)

app = Flask(__name__)
app.config["SECRET_KEY"] = secrets.token_hex(32)
controle = ControleAcademico()


def _proteger_celula_csv(valor: str) -> str:
    if valor.lstrip(" \t\r\n")[:1] in {"=", "+", "-", "@"}:
        return f"'{valor}"
    return valor


@app.get("/")
def inicio():
    return render_template(
        "index.html",
        alunos=controle.alunos,
        turmas=controle.turmas,
    )


@app.post("/matricular")
def matricular():
    matricula = request.form.get("matricula", "").strip()
    codigo_turma = request.form.get("codigo_turma", "").strip()
    try:
        controle.matricular_aluno(matricula, codigo_turma)
        flash("Aluno matriculado com sucesso.", "success")
    except (
        MatriculaDuplicadaError,
        TurmaLotadaError,
        RegistroNaoEncontradoError,
        ValueError,
    ) as erro:
        flash(str(erro), "danger")
    return redirect(url_for("inicio"))


@app.post("/lancar-nota")
def lancar_nota():
    matricula = request.form.get("matricula", "").strip()
    try:
        nota = float(request.form.get("nota", ""))
        controle.lancar_nota(matricula, nota)
        flash("Nota lançada com sucesso.", "success")
    except (NotaInvalidaError, RegistroNaoEncontradoError, ValueError) as erro:
        flash(f"Não foi possível lançar a nota: {erro}", "danger")
    return redirect(url_for("inicio"))


@app.post("/lancar-frequencia")
def lancar_frequencia():
    matricula = request.form.get("matricula", "").strip()
    codigo_turma = request.form.get("codigo_turma", "").strip()
    presenca = request.form.get("presente", "")
    try:
        if presenca not in {"sim", "nao"}:
            raise ValueError("Selecione se o aluno esteve presente ou ausente.")
        controle.lancar_frequencia(matricula, codigo_turma, presenca == "sim")
        flash("Frequência registrada com sucesso.", "success")
    except (RegistroNaoEncontradoError, ValueError) as erro:
        flash(f"Não foi possível registrar a frequência: {erro}", "danger")
    return redirect(url_for("inicio"))


@app.get("/exportar-csv")
def exportar_csv():
    arquivo = io.StringIO(newline="")
    escritor = csv.writer(arquivo, delimiter=";")
    escritor.writerow(
        [
            "Aluno",
            "Matrícula",
            "CPF",
            "Turma",
            "Disciplina",
            "Professor",
            "Frequência (%)",
            "Notas",
        ]
    )

    for aluno in controle.alunos:
        notas = ", ".join(f"{nota:.1f}" for nota in aluno.notas)
        matriculas = [
            (turma, registro)
            for turma in controle.turmas
            for registro in turma.matriculas
            if registro.aluno.matricula == aluno.matricula
        ]
        if not matriculas:
            escritor.writerow(
                [
                    _proteger_celula_csv(aluno.nome),
                    _proteger_celula_csv(aluno.matricula),
                    _proteger_celula_csv(aluno.cpf),
                    "",
                    "",
                    "",
                    "",
                    notas,
                ]
            )
            continue

        for turma, registro in matriculas:
            frequencia = registro.percentual_frequencia
            escritor.writerow(
                [
                    _proteger_celula_csv(aluno.nome),
                    _proteger_celula_csv(aluno.matricula),
                    _proteger_celula_csv(aluno.cpf),
                    _proteger_celula_csv(turma.codigo),
                    _proteger_celula_csv(turma.disciplina.nome),
                    _proteger_celula_csv(turma.professor.nome),
                    "" if frequencia is None else f"{frequencia:.1f}",
                    notas,
                ]
            )

    conteudo = io.BytesIO(arquivo.getvalue().encode("utf-8-sig"))
    return send_file(
        conteudo,
        mimetype="text/csv",
        as_attachment=True,
        download_name="relatorio_escolar.csv",
    )


if __name__ == "__main__":
    app.run()
