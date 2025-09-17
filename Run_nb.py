import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
import subprocess
from pathlib import Path
from datetime import datetime

# Path to your notebook
notebook_filename = "T1student_performance.ipynb"
notebook_path = Path(__file__).parent / notebook_filename

# Step 1: Execute the notebook (runs all cells fresh)
with open(notebook_path, encoding="utf-8") as f:
    nb = nbformat.read(f, as_version=4)

ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
ep.preprocess(nb, {"metadata": {"path": str(notebook_path.parent)}})

with open(notebook_path, "w", encoding="utf-8") as f:
    nbformat.write(nb, f)

print("✅ Notebook executed successfully and saved with outputs.")

# Step 2: Export to HTML (with plots embedded) into exports/ folder
try:
    exports_dir = notebook_path.parent / "exports"
    exports_dir.mkdir(exist_ok=True)  # create folder if it doesn't exist

    # Add timestamp to filename
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    html_file = exports_dir / f"{notebook_path.stem}_{timestamp}.html"

    subprocess.run(
        ["python", "-m", "nbconvert", "--to", "html",
         str(notebook_path), "--output", str(html_file)],
        check=True
    )

    print("📄 HTML export complete!")
    print(f"👉 Open {html_file} in your browser to view results and plots.")
except Exception as e:
    print("❌ HTML export failed. Please ensure nbconvert is installed:")
    print("   pip install nbconvert")
    raise e
