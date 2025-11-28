## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m surprise_sae_lite.cli --help
```

## Data layout

- `data/raw/`      raw downloads / zips (gitignored)
- `data/interim/`  intermediate artifacts (gitignored)
- `data/processed/` final processed data (gitignored)
- `outputs/`       model outputs, hidden states, SAE artifacts (gitignored)
