# PDF Layout Validator

Automated validation of PDF layout and formatting defects by comparing candidate PDFs against reference PDFs.

## Features

This validator detects the following types of defects:

- **Position Misalignment** - Elements that have shifted from their expected positions
- **Checkbox State Mismatches** - Checkboxes that are checked/unchecked incorrectly
- **Signature Issues** - Missing or extra signatures
- **Text Clipping/Wrapping/Overflow** - Text that doesn't fit properly in its container
- **Text/Field Overlaps** - Elements that overlap when they shouldn't
- **Font Attribute Differences** - Font name, size, or style mismatches
- **Empty Required Fields** - Fields that should contain data but are empty
- **Center-Alignment Issues** - Elements that should be center-aligned but aren't

## Architecture

The solution uses a combination of:

- **Azure AI Document Intelligence** - Extracts high-level elements (paragraphs, tables, checkboxes, signatures)
- **PyMuPDF** - Extracts precise font-level details and exact text-span coordinates
- **Jupyter Notebook** - Provides interactive development, visual debugging, and inline reporting

## Prerequisites

- Python 3.10 or higher
- `uv` package manager (recommended) or `pip`
- poppler-utils (for pdf2image - converts PDFs to images for visualization)
- Azure subscription with Document Intelligence resource (optional, for advanced checkbox/signature detection)

## Installation

### 1. Install system dependencies (poppler)

**Ubuntu/Debian:**
```bash
sudo apt-get update && sudo apt-get install -y poppler-utils
```

**macOS:**
```bash
brew install poppler
```

**Windows:**
Download from: https://github.com/oschwartz10612/poppler-windows/releases

### 2. Set up Python environment

**Create and activate virtual environment:**

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

## Required Python Packages

| Package | Version | Purpose |
|---------|---------|----------|
| **PyMuPDF** | ≥1.23.0 | PDF text extraction with font details (provides `fitz` module) |
| **pandas** | ≥2.0.0 | Data manipulation and defect reporting |
| **matplotlib** | ≥3.7.0 | Visualization and defect overlay rendering |
| **Pillow** | ≥10.0.0 | Image processing |
| **pdf2image** | ≥1.16.0 | Convert PDF pages to images (requires poppler) |
| **azure-ai-documentintelligence** | ≥1.0.0b1 | Azure Document Intelligence API client (optional) |
| **ipykernel** | Latest | Jupyter kernel support |
| **ipywidgets** | Latest | Interactive notebook widgets |

### 3. Configure Azure credentials (optional)

If using Azure AI Document Intelligence:

```bash
export AZURE_DOC_INTELLIGENCE_ENDPOINT="https://your-resource.cognitiveservices.azure.com/"
export AZURE_DOC_INTELLIGENCE_KEY="your-key-here"
```

## Generating Synthetic Test Data

The repository includes a script to generate synthetic test PDFs with various types of defects. This is useful for testing the validator without needing real documents.

### Generate test PDFs

```bash
python scripts/generate_test_pdfs.py --output-dir test_data/generated
```

This creates 5 test scenarios in `test_data/generated/`:

1. **Scenario 1 - Checkboxes**: Filled/unfilled states, misaligned checkmarks, different checkbox styles
2. **Scenario 2 - Signatures**: Present vs. missing signatures
3. **Scenario 3 - Text Fields**: Text clipping, overflow, font size differences, alignment issues
4. **Scenario 4 - Tables**: Structured data with misaligned cells and content
5. **Scenario 5 - Comprehensive**: Multiple defect types combined in a single form

Each scenario includes:
- `scenario_N_*_reference.pdf` - The correct/expected version
- `scenario_N_*_candidate.pdf` - Version with intentional defects

### Using generated test data

The generated PDFs are located in `test_data/generated/` and are pre-configured in the notebook. Simply run all cells to validate against Scenario 5 (comprehensive test), or modify the paths to test other scenarios.

## Usage

### 1. Start Jupyter Notebook

```bash
jupyter notebook
```

### 2. Open the validator notebook

Navigate to `pdf_layout_validator.ipynb` in the Jupyter interface.

### 3. Configure paths

In Cell 1, update the PDF paths:

```python
REFERENCE_PDF_PATH = "path/to/reference.pdf"
CANDIDATE_PDF_PATH = "path/to/candidate.pdf"
```

### 4. Adjust tolerance thresholds (optional)

```python
POSITION_TOLERANCE_PX = 5           # Position tolerance in pixels
FONT_SIZE_TOLERANCE_PT = 1          # Font size tolerance in points
CENTER_ALIGNMENT_TOLERANCE_PX = 10  # Center alignment tolerance
```

### 5. Run all cells

Use "Run All" from the Cell menu, or execute cells sequentially with Shift+Enter.

## Output

The notebook generates:

1. **Console summary** - Statistics about detected defects by type and page
2. **Detailed defect table** - Complete list of all defects with metadata
3. **Visual overlay** - PDF page images with defects highlighted in different colors
4. **Exported reports**:
   - `defects_report.csv` - Tabular format for analysis
   - `defects_report.json` - Structured format for programmatic consumption

## Defect Color Legend

When viewing the visual overlay:

- **RED** - Position misalignment
- **ORANGE** - Checkbox state mismatch
- **YELLOW** - Text wrapping
- **PURPLE** - Text clipping
- **PINK** - Text overlap
- **BLUE** - Font name mismatch
- **CYAN** - Font size mismatch
- **LIGHTBLUE** - Font style mismatch
- **GREEN** - Empty field
- **BROWN** - Center-alignment issue

## Scaling Beyond Notebooks

When ready to integrate into CI/CD pipelines:

1. Extract the core functions into a Python package
2. Create a CLI wrapper using `argparse` or `click`
3. Run headless with `jupyter nbconvert --execute`
4. Or build a REST API with Flask/FastAPI

## Troubleshooting

### "Azure credentials not set" warning

This is expected if not using Azure Document Intelligence. The notebook will continue using PyMuPDF only.

### pdf2image errors

Ensure poppler is installed and accessible in your PATH.

### Memory issues with large PDFs

Process PDFs page-by-page or reduce image DPI in the visualization functions.

## Project Structure

```
pdf-layout-validator/
├── pdf_layout_validator.ipynb  # Main validation notebook
├── requirements.txt             # Python dependencies
├── requirements.md              # Original requirements document
├── solution-approach.md         # Technical approach and rationale
├── README.md                    # This file
├── defects_report.csv          # Generated after running validation
├── defects_report.json         # Generated after running validation
├── scripts/
│   └── generate_test_pdfs.py   # Generate synthetic test PDFs
└── test_data/
    └── generated/               # Synthetic test PDFs (reference & candidate pairs)
```

## License

Proprietary - Internal use only

## Support

For questions or issues, contact the testing automation team.
