# PDF Layout Validator - Complete Setup Guide

This guide will help you set up the PDF Layout Validator from scratch with all required dependencies.

## Overview

The PDF Layout Validator compares PDF files to detect layout and formatting defects. It uses:
- **PyMuPDF** for precise text extraction and font analysis
- **Azure Document Intelligence** (optional) for advanced element detection
- **Jupyter Notebook** for interactive analysis and visualization

## Quick Start (5 Minutes)

```bash
# 1. Install poppler (for PDF rendering)
# Ubuntu/Debian:
sudo apt-get install -y poppler-utils
# macOS:
brew install poppler

# 2. Set up Python environment
cd pdf-layout-validator
python -m venv venv
source venv/bin/activate  # Linux/macOS (or venv\Scripts\activate on Windows)

# 3. Install dependencies
pip install -r requirements.txt

# 4. Verify installation
python test_installation.py

# 5. Run the notebook
jupyter notebook pdf_layout_validator.ipynb
```

## Detailed Setup Instructions

### Step 1: Install uv Package Manager

`uv` is a fast, modern Python package manager that simplifies environment management.

**Linux/macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Alternative:** Visit [uv documentation](https://docs.astral.sh/uv/getting-started/installation/)

### Step 2: Install System Dependencies

The `pdf2image` package requires **poppler** for PDF-to-image conversion.

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install -y poppler-utils
```

**macOS:**
```bash
brew install poppler
```

**Windows:**
1. Download poppler from: https://github.com/oschwartz10612/poppler-windows/releases
2. Extract to a folder (e.g., `C:\poppler`)
3. Add `C:\poppler\Library\bin` to your PATH

### Step 3: Set Up Python Environment

Navigate to the project directory:

```bash
cd pdf-layout-validator
```

**Option A: Using uv (Recommended)**

```bash
# Initialize project
uv init --no-readme

# Add all required packages
uv add PyMuPDF pandas matplotlib Pillow pdf2image azure-ai-documentintelligence ipykernel ipywidgets jupyter notebook

# Activate virtual environment
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate  # Windows
```

**Option B: Using pip**

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Verify Installation

Run the verification script:

```bash
python test_installation.py
```

Expected output:
```
✅ All required packages are installed correctly!
```

### Step 5: Configure Azure (Optional)

For enhanced checkbox and signature detection:

1. Create an Azure Document Intelligence resource in the Azure Portal
2. Get your endpoint and key
3. Set environment variables:

```bash
export AZURE_DOC_INTELLIGENCE_ENDPOINT="https://your-resource.cognitiveservices.azure.com/"
export AZURE_DOC_INTELLIGENCE_KEY="your-key-here"
```

**Note:** The validator works without Azure credentials, using PyMuPDF only for most validations.

### Step 6: Run the Notebook

**Using VS Code (Recommended):**

1. Open the folder in VS Code
2. Open `pdf_layout_validator.ipynb`
3. When prompted to select a kernel:
   - Choose **"Python"** (not Jupyter Server)
   - Select the interpreter from `.venv/` directory
4. Run the cells using Shift+Enter or "Run All"

**Using Jupyter Notebook:**

```bash
# Ensure virtual environment is activated
source .venv/bin/activate  # Linux/macOS

# Start Jupyter
jupyter notebook

# Open pdf_layout_validator.ipynb in the browser
```

## Package Reference

| Package | Version | Purpose |
|---------|---------|---------|
| **PyMuPDF** | ≥1.23.0 | PDF parsing and text extraction (provides `fitz` module) |
| **pandas** | ≥2.0.0 | Data manipulation and reporting |
| **matplotlib** | ≥3.7.0 | Visualization and defect highlighting |
| **Pillow** | ≥10.0.0 | Image processing |
| **pdf2image** | ≥1.16.0 | Convert PDF pages to images |
| **azure-ai-documentintelligence** | ≥1.0.0b1 | Azure API client (optional) |
| **ipykernel** | Latest | Jupyter kernel support |
| **ipywidgets** | Latest | Interactive widgets |
| **jupyter** | Latest | Jupyter infrastructure |
| **notebook** | ≥7.0.0 | Jupyter Notebook interface |

### System Dependencies

- **poppler-utils** - Required for pdf2image (PDF → image conversion)
  - Commands used: `pdfinfo`, `pdftoppm`

## Usage

### 1. Prepare PDF Files

Place your PDF files in the project directory or note their paths:
- **reference.pdf** - The known-good, approved PDF
- **candidate.pdf** - The PDF to validate

### 2. Configure the Notebook

Open cell 3 in the notebook and update paths:

```python
REFERENCE_PDF_PATH = "path/to/your/reference.pdf"
CANDIDATE_PDF_PATH = "path/to/your/candidate.pdf"
```

### 3. Adjust Tolerances (Optional)

```python
POSITION_TOLERANCE_PX = 5           # Position offset tolerance
FONT_SIZE_TOLERANCE_PT = 1          # Font size difference tolerance
CENTER_ALIGNMENT_TOLERANCE_PX = 10  # Center alignment tolerance
```

### 4. Run the Validation

Execute all cells in order. The notebook will:
1. Extract elements from both PDFs
2. Match corresponding elements
3. Detect defects across multiple categories
4. Generate visual overlays
5. Export reports (CSV & JSON)

### 5. Review Results

The notebook produces:
- **Console summary** - Defect counts by type and page
- **Detailed table** - All defects with descriptions
- **Visual overlays** - PDFs with highlighted defect locations
- **defects_report.csv** - Structured defect data
- **defects_report.json** - Machine-readable report

## Troubleshooting

### "ModuleNotFoundError: No module named 'fitz'"

**Solution:** Install PyMuPDF
```bash
uv add PyMuPDF
# or
pip install PyMuPDF
```

Note: PyMuPDF provides the `fitz` module.

### "Unable to get page count. Is poppler installed?"

**Solution:** Install poppler system package (see Step 2)

### "Azure credentials not set" warning

**Not an error!** The notebook will continue with PyMuPDF-only mode. To enable Azure features, set the environment variables (see Step 5).

### Kernel not found in VS Code

**Solution:**
1. Press Ctrl+Shift+P
2. Type "Python: Select Interpreter"
3. Choose the interpreter from `.venv/` or `venv/`
4. Reload the notebook

### Import errors after installation

**Solution:** Make sure the virtual environment is activated:
```bash
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate  # Windows
```

### Memory issues with large PDFs

**Solution:** Reduce DPI or limit pages in visualization:
```python
# In cell 14, reduce DPI:
images = convert_from_path(pdf_path, dpi=100)  # Instead of 150

# Or limit pages:
visualize_defects(CANDIDATE_PDF_PATH, all_defects, max_pages=2)
```

## Next Steps

After successful setup:

1. **Review the requirements:** See [requirements.md](requirements.md) for validation scope
2. **Read the implementation:** Check [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)
3. **Run test PDFs:** Start with simple PDFs to verify functionality
4. **Customize thresholds:** Adjust tolerances based on your use case
5. **Integrate into CI/CD:** Export JSON reports for automated testing

## Support

For issues or questions:
- Check [QUICKSTART.md](QUICKSTART.md) for common workflows
- Review [solution-approach.md](solution-approach.md) for design details
- Run `python test_installation.py` to diagnose setup issues

## Project Structure

```
pdf-layout-validator/
├── pdf_layout_validator.ipynb  # Main notebook
├── requirements.txt            # Package dependencies
├── requirements.md             # Functional requirements
├── README.md                   # Project overview
├── QUICKSTART.md              # Quick reference
├── SETUP_GUIDE.md             # This file
├── IMPLEMENTATION_SUMMARY.md   # Technical details
├── solution-approach.md        # Design approach
├── test_installation.py        # Verification script
├── .venv/                     # Virtual environment (created by uv)
└── pyproject.toml             # Project configuration (created by uv)
```
