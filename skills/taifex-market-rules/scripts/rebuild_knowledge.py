#!/usr/bin/env python3
"""Rebuild and audit every generated TAIFEX knowledge artifact."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STEPS = [
    "build_reference_indexes.py",
    "build_manual_outlines.py",
    "build_domain_guides.py",
    "build_architecture_guides.py",
    "build_source_file_qa.py",
    "build_expert_self_exam.py",
    "audit_qa_bank.py",
    "audit_expert_self_exam.py",
]


def main() -> int:
    for script in STEPS:
        print(f"==> {script}", flush=True)
        subprocess.run([sys.executable, str(ROOT / "scripts" / script)], cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
