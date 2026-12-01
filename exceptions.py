class ErroAcademico(Exception):
    """Classe base para erros das regras acadêmicas."""


class TurmaLotadaError(ErroAcademico):
    """Tentativa de matricular aluno em turma sem vagas."""


class MatriculaDuplicadaError(ErroAcademico):
    """Aluno já matriculado na turma."""


class NotaInvalidaError(ErroAcademico):
    """Nota fora do intervalo permitido."""


class RegistroNaoEncontradoError(ErroAcademico):
    """Registro solicitado não cadastrado."""
