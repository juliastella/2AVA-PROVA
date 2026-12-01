class TurmaLotadaError(Exception):
    """Tentativa de matricular aluno em uma turma sem vagas."""


class MatriculaDuplicadaError(Exception):
    """Aluno já matriculado na turma."""