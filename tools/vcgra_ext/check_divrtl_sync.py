#!/usr/bin/env python3
"""Fails if TranslatableDivRTL's control logic has drifted from upstream DivRTL.

Both `comb_logic` update blocks are parsed and their ASTs must match. The
divider datapath lives outside `comb_logic` on both sides (upstream's
`comb_div_rem` block, UDivComb here) and is not compared.
"""

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UPSTREAM = ROOT / "third_party" / "VectorCGRA" / "fu" / "single" / "DivRTL.py"
OURS = Path(__file__).resolve().parent / "TranslatableDivRTL.py"


def comb_logic(path):
  tree = ast.parse(path.read_text())
  for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef) and node.name == "comb_logic":
      return ast.dump(node, annotate_fields=False, include_attributes=False)
  raise SystemExit(f"no comb_logic update block in {path}")


def main():
  upstream = comb_logic(UPSTREAM)
  ours = comb_logic(OURS)
  if upstream != ours:
    print("TranslatableDivRTL is out of sync with VectorCGRA's DivRTL comb_logic.\n"
          f"Re-copy the comb_logic block from {UPSTREAM.relative_to(ROOT)} into "
          f"{OURS.relative_to(ROOT)}.")
    return 1
  print("TranslatableDivRTL matches upstream DivRTL (modulo the divider datapath).")
  return 0


if __name__ == "__main__":
  sys.exit(main())
