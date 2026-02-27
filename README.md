---
title: PDF Layout Validator
description: Compare reference and candidate PDFs to detect layout and formatting defects.
author: Testing Automation Team
ms.date: 2026-02-27
ms.topic: overview
keywords:
    - pdf
    - validation
    - layout
    - testing
estimated_reading_time: 8
---

## Overview

Automated validation of PDF layout and formatting defects by comparing candidate PDFs against reference PDFs.

## Scope and defect types

The validator detects layout and formatting issues only. It does not validate document content or business meaning.

* Position misalignment
* Checkbox state mismatches
* Signature presence or absence
* Text clipping, wrapping, or overflow
* Text or field overlaps
* Font name, size, or style differences
* Empty required fields
* Center-alignment issues

## Quickstart

1. Install poppler for PDF rendering.
2. Create and activate a virtual environment.
3. Install dependencies.
4. Verify installation.
5. Open the notebook and run all cells.

```bash
sudo apt-get update && sudo apt-get install -y poppler-utils
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python test_installation.py
jupyter notebook pdf_layout_validator.ipynb
```

## Installation

### System dependencies

**Ubuntu/Debian**

```bash
sudo apt-get update && sudo apt-get install -y poppler-utils
```

**macOS**

```bash
brew install poppler
```

**Windows**

Download poppler from <https://github.com/oschwartz10612/poppler-windows/releases> and add the `bin` directory to your PATH.

### Python environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

### Azure configuration (optional)

```bash
export AZURE_DOC_INTELLIGENCE_ENDPOINT="https://your-resource.cognitiveservices.azure.com/"
export AZURE_DOC_INTELLIGENCE_KEY="your-key-here"
```

If Azure credentials are not set, the notebook continues in PyMuPDF-only mode.

## Generate synthetic test PDFs

```bash
python scripts/generate_test_pdfs.py --output-dir test_data/generated
```

The script creates five scenarios under `test_data/generated/`. Each scenario includes a reference PDF and a candidate PDF with intentional defects.

## Use the notebook

1. Open `pdf_layout_validator.ipynb`.
2. Update the paths in Cell 1.
3. Adjust tolerances if needed.
4. Run all cells.

```python
REFERENCE_PDF_PATH = "path/to/reference.pdf"
CANDIDATE_PDF_PATH = "path/to/candidate.pdf"
POSITION_TOLERANCE_PX = 5
FONT_SIZE_TOLERANCE_PT = 1
CENTER_ALIGNMENT_TOLERANCE_PX = 10
```

## Outputs

* Console summary with defect counts
* Detailed defect table
* Visual overlay with highlighted defects
* Exported reports in `defects_report.csv` and `defects_report.json`

## Troubleshooting

* Azure credentials not set: expected when Azure is not configured.
* pdf2image errors: confirm poppler is installed and on PATH.
* Memory pressure on large PDFs: reduce DPI in visualization or limit pages.

## Project structure

```text
pdf-layout-validator/
├── pdf_layout_validator.ipynb  # Main validation notebook
├── README.md                   # Project documentation
├── requirements.txt            # Python dependencies
├── scripts/
│   ├── generate_pdf.py         # Minimal PDF generation example
│   └── generate_test_pdfs.py   # Generate synthetic test PDFs
└── test_data/
        └── generated/              # Synthetic test PDFs (reference and candidate pairs)
```

## License

Proprietary. Internal use only.

## Support

Contact the testing automation team for questions or issues.
