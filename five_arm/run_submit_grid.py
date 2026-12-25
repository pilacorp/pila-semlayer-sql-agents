"""Paths and arm names of the submit-step grid, for the analysis scripts.

The runner that played the turns had this name. It needs the layer's compiler, which is not released, so this
file keeps only what the analysis imports.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STORE = ROOT / "results-store"
ARMS = ("raw", "raw_full", "sem", "sem_full")  # the main grid
EXTRA_ARMS = ("sem_full_shown",)  # sem_full plus the definitions' SQL; ran a few hours later


def load_settings() -> None:
    """The runner set its environment here. The analysis needs none."""
