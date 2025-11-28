# Commands


## Process news

```bash
python -m surprise_sae_lite.cli process-news --input data/raw/news.jsonl --output data/processed/news_sae.jsonl
```

## Process 10-Q

```bash
python -m surprise_sae_lite.cli process-10q --input data/raw/tenq/ --output data/processed/tenq_sae.jsonl
```

## Extract hidden states

```bash
python -m surprise_sae_lite.cli extract-hidden-states --model google/gemma-2b --input data/processed/news_sae.jsonl --output-dir outputs/hidden_states/
```
