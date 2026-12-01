# Secretaria Escolar

Programa de demonstração de operações acadêmicas com dados fictícios mantidos
em memória. Não lê nem grava arquivos.

## Interface web

Crie um ambiente virtual, instale as dependências e inicie a interface:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Abra `http://127.0.0.1:5000` no navegador. A interface Bootstrap permite
consultar alunos e turmas, matricular alunos, lançar notas, registrar frequência
e baixar um relatório CSV. Os dados ficam em memória e são reiniciados ao
encerrar o programa. O Bootstrap é carregado por CDN, então a formatação visual
requer conexão com a internet.

## Menu de terminal

O menu original continua disponível:

```bash
python3 main.py
```

