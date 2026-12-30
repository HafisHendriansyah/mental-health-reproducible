from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOK = ROOT / "notebooks" / "mental-health-text-classification-analysis.ipynb"
OUTPUT_DIR = ROOT / "results"

if not NOTEBOOK.exists():
    sys.exit(f"Notebook not found: {NOTEBOOK}")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

command = [
    "jupyter",
    "nbconvert",
    "--to",
    "notebook",
    "--execute",
    "--ExecutePreprocessor.kernel_name=python3",
    "--ExecutePreprocessor.cwd=.",
    "--ExecutePreprocessor.timeout=-1",
    "--output",
    "executed-notebook.ipynb",
    "--output-dir",
    str(OUTPUT_DIR),
    str(NOTEBOOK),
]

print("Executing original notebook...")
print("Output:", OUTPUT_DIR / "executed-notebook.ipynb")

subprocess.run(command, cwd=ROOT, check=True)

print("Notebook execution completed successfully.")
