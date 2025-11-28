from __future__ import annotations

import argparse
from typing import Optional

from .logging_utils import setup_logging
from .pipelines.news import main as news_main
from .pipelines.tenq import main as tenq_main
from .pipelines.hidden_states import main as hs_main


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="surprise-sae-lite",
        description="Research pipelines for Surprise SAE (lightweight layout).",
    )

    p.add_argument("--verbose", action="store_true", help="Enable debug logging.")
    p.add_argument("--log-file", default=None, help="Optional log file path.")

    sub = p.add_subparsers(dest="cmd", required=True)

    p_news = sub.add_parser("process-news", help="Process news into SAE-ready text.")
    p_news.add_argument("--input", required=True, help="Path to raw news input.")
    p_news.add_argument("--output", required=True, help="Path to write processed output.")

    p_tenq = sub.add_parser("process-10q", help="Process 10-Q filings into SAE-ready text.")
    p_tenq.add_argument("--input", required=True, help="Path to raw 10-Q input.")
    p_tenq.add_argument("--output", required=True, help="Path to write processed output.")

    p_hs = sub.add_parser("extract-hidden-states", help="Extract hidden states from a dataset.")
    p_hs.add_argument("--model", required=True, help="HF model name or local path.")
    p_hs.add_argument("--input", required=True, help="Path to processed dataset.")
    p_hs.add_argument("--output-dir", required=True, help="Directory to write embeddings/hiddens.")
    p_hs.add_argument("--batch-size", type=int, default=8)
    p_hs.add_argument("--max-length", type=int, default=2048)
    p_hs.add_argument("--layer", type=int, default=None)

    return p


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    setup_logging(verbose=args.verbose, log_file=args.log_file)

    if args.cmd == "process-news":
        return news_main(args.input, args.output)
    if args.cmd == "process-10q":
        return tenq_main(args.input, args.output)
    if args.cmd == "extract-hidden-states":
        return hs_main(args.model, args.input, args.output_dir, batch_size=args.batch_size, max_length=args.max_length, layer=args.layer)

    raise RuntimeError(f"Unknown command: {args.cmd}")


if __name__ == "__main__":
    raise SystemExit(main())
