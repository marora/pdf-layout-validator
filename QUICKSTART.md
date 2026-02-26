# Quick Start Guide

## 5-Minute Setup

### 1. Install Poppler (for PDF rendering)

**Ubuntu/Debian:**
```bash
sudo apt-get update && sudo apt-get install -y poppler-utils
```

**macOS:**
```bash
brew install poppler
```

### 2. Set Up Python Environment

```bash
cd pdf-layout-validator
python -m venv venv
source venv/bin/activate  # Linux/macOS (or venv\Scripts\activate on Windows)
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python test_installation.py
```

### 5. (Optional) Configure Azure

```bash
export AZURE_DOC_INTELLIGENCE_ENDPOINT="https://your-resource.cognitiveservices.azure.com/"
export AZURE_DOC_INTELLIGENCE_KEY="your-key-here"
```

### 6. Open in VS Code or Jupyter

**VS Code (Recommended):**
1. Open the folder in VS Code
2. Open `pdf_layout_validator.ipynb`
3. When prompted, select the Python interpreter from `venv/`
4. Select "Python" when asked to choose between Python and Jupyter Server

**Jupyter Notebook:**
```bash
jupyter notebook
```

### 7. Run Validation

1. Open `pdf_layout_validator.ipynb`
2. Update Cell 1 with your PDF paths
3. Run All Cells (Cell → Run All)

## Sample Usage

```python
# In Cell 1, configure:
REFERENCE_PDF_PATH = "reference.pdf"
CANDIDATE_PDF_PATH = "candidate.pdf"

# Adjust tolerances if needed:
POSITION_TOLERANCE_PX = 5
FONT_SIZE_TOLERANCE_PT = 1
CENTER_ALIGNMENT_TOLERANCE_PX = 10
```

Then run all cells to get:
- Console summary of defects
- Visual overlay with highlighted issues
- Exported reports (CSV + JSON)

## Expected Output

```
✓ Reference extraction complete:
  - Paragraphs: 45
  - Tables: 3
  - Selection marks: 12
  - PyMuPDF text spans: 328

✓ Found 7 position misalignment defects
✓ Found 2 checkbox state mismatch defects
✓ Found 0 text clipping/wrapping/overflow defects
...

DEFECT SUMMARY
==================================================
Total defects found: 15

Defects by type:
POSITION_MISALIGNMENT    7
FONT_SIZE_MISMATCH       5
CHECKBOX_STATE_MISMATCH  2
CENTER_ALIGNMENT_ISSUE   1
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Azure credentials not set" | This is optional - notebook will work with PyMuPDF only |
| "poppler not found" | Install poppler-utils (see step 2) |
| "ModuleNotFoundError" | Run `pip install -r requirements.txt` |
| Memory errors | Reduce DPI in visualization or process fewer pages |

## Next Steps

- Run validation on your PDF pairs
- Review the visual overlays
- Export defect reports for analysis
- Adjust tolerance thresholds as needed
- Integrate into CI/CD when ready

## Support

For detailed documentation, see `README.md`.

For technical approach details, see `solution-approach.md`.
