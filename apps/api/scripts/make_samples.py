"""Regenerate the 10 fictional sample documents into apps/api/samples/."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kavach.samples_gen import main  # noqa: E402

main()
