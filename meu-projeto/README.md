# Meu Projeto

Exemplo pequeno de organizacao de projeto para ciencia de dados com `uv`,
`pandas` e `scikit-learn`.

## Estrutura

```text
meu-projeto/
  pyproject.toml
  uv.lock
  .gitignore
  README.md

  src/
    data/
      generate_sintetic_data.py
      process.py
    models/
      rf.py
    eval/
      metrics.py
    utils/
      files.py

  data/
  models/
  reports/
```

## Fluxo

Rode os comandos sempre da raiz do projeto, isto e, de dentro de `meu-projeto/`.
Usamos `python -m` para executar um modulo do projeto. Assim os caminhos
relativos como `data/train.csv` funcionam e os imports de funcoes criadas por
nos tambem.

O `-m` diz para o Python rodar um modulo, como `src.models.rf`, em vez de rodar
um arquivo diretamente pelo caminho.

```bash
uv run python -m src.data.generate_sintetic_data
uv run python -m src.data.process
uv run python -m src.models.rf
uv run python -m src.eval.metrics
```

## Argumentos

Os scripts usam `argparse`, entao voce pode trocar entradas, saidas e parametros
sem editar o codigo.

```bash
uv run python -m src.data.generate_sintetic_data --n-rows 500
uv run python -m src.models.rf --n-estimators 200 --max-depth 6
```

## Utils

A pasta `src/utils/` guarda funcoes usadas por varias etapas. Por exemplo, os
scripts usam funcoes de `src/utils/files.py` para salvar JSON, pickle e criar
pastas de saida.

```python
from src.utils.files import save_json, save_pickle
```

O script `src/models/rf.py` treina um `RandomForestClassifier` e salva o modelo
em `models/rf.pkl` usando `pickle`.

O Git deve guardar principalmente `src/` e arquivos de configuracao. Pastas como
`data/`, `models/` e `reports/` guardam artefatos gerados pelo pipeline.
