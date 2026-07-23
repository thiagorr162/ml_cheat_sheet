# ML Cheat Sheet

Material introdutório de ciência de dados e machine learning, com slides em
LaTeX e um exemplo prático de pipeline em Python.

## Conteúdo

- `tex/main.tex`: apresentação sobre Git, organização de projetos, fundamentos
  de ML, modelos e métricas de avaliação.
- `meu-projeto/`: pipeline de exemplo que gera dados sintéticos, prepara os
  dados, treina uma Random Forest e avalia o modelo.

## Executando o exemplo

Requer Python 3.11+ e [`uv`](https://docs.astral.sh/uv/).

```bash
cd meu-projeto
uv sync
uv run python -m src.data.generate_sintetic_data
uv run python -m src.data.process
uv run python -m src.models.rf
uv run python -m src.eval.metrics
```

Os artefatos são salvos nas pastas `data/`, `models/` e `reports/`.

## Gerando os slides

```bash
cd tex
pdflatex main.tex
```
