from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from ..paths import ProjectPaths

log = logging.getLogger(__name__)


@dataclass
class HiddenStatesConfig:
    model_name_or_path: str
    input_path: Path
    output_dir: Path
    batch_size: int = 8
    max_length: int = 2048
    layer: Optional[int] = None


def run(config: HiddenStatesConfig) -> None:
    """Extract hidden states for a dataset.

    Placeholder. Put your existing 'extract_hidden_states.py' logic here.
    """
    log.info("Hidden state extraction starting")
    log.info("Model: %s", config.model_name_or_path)
    log.info("Input: %s", config.input_path)
    log.info("Output dir: %s", config.output_dir)
    log.info("Batch size: %d | Max length: %d | Layer: %s", config.batch_size, config.max_length, config.layer)

    raise NotImplementedError(
        "Pipeline not implemented in this template. "
        "Move your existing extract_hidden_states.py logic into surprise_sae_lite/pipelines/hidden_states.py::run"
    )


def main(model_name_or_path: str, input_path: str, output_dir: str, batch_size: int = 8, max_length: int = 2048, layer=None) -> int:
    paths = ProjectPaths.from_root()
    paths.ensure_dirs()

    cfg = HiddenStatesConfig(
        model_name_or_path=model_name_or_path,
        input_path=Path(input_path),
        output_dir=Path(output_dir),
        batch_size=batch_size,
        max_length=max_length,
        layer=layer,
    )
    run(cfg)
    return 0
