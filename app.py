import secrets

from flask import Flask, flash, redirect, render_template, request, url_for

from controle import ControleAcademico
from exceptions import MatriculaDuplicadaError, TurmaLotadaError

app = Flask(__name__)
app.config["SECRET_KEY"] = secrets.token_hex(32)
controle = ControleAcademico()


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
    except (ValueError, MatriculaDuplicadaError, TurmaLotadaError) as erro:
        flash(str(erro), "danger")
    return redirect(url_for("inicio"))


@app.post("/lancar-nota")
def lancar_nota():
    matricula = request.form.get("matricula", "").strip()
    try:
        nota = float(request.form.get("nota", ""))
        controle.lancar_nota(matricula, nota)
        flash("Nota lançada com sucesso.", "success")
    except ValueError as erro:
        flash(f"Não foi possível lançar a nota: {erro}", "danger")
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run()
