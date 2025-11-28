from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from ..paths import ProjectPaths
from ..text.clean import clean_text

log = logging.getLogger(__name__)


@dataclass
class NewsPipelineConfig:
    input_path: Path
    output_path: Path


def run(config: NewsPipelineConfig) -> None:
    """Process news into a model-ready format.

    This is a placeholder implementation. Replace the body with your repo's logic.

    Typical responsibilities:
    - load raw news dataset (jsonl/csv/etc.)
    - clean/normalize text
    - chunk/tokenize (if needed)
    - write processed output

    Keep I/O isolated here; keep pure transforms in surprise_sae_lite/text.
    """
    log.info("News pipeline starting")
    log.info("Input: %s", config.input_path)
    log.info("Output: %s", config.output_path)

    raise NotImplementedError(
        "Pipeline not implemented in this template. "
        "Move your existing process_news_to_sae.py logic into surprise_sae_lite/pipelines/news.py::run"
    )


def main(input_path: str, output_path: str) -> int:
    paths = ProjectPaths.from_root()
    paths.ensure_dirs()

    cfg = NewsPipelineConfig(
        input_path=Path(input_path),
        output_path=Path(output_path),
    )
    run(cfg)
    return 0
