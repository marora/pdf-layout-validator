# PDF Layout Validator — Requirements

## Use case

Increase efficiency in testing by automating PDF validations. The validator compares a known-good (approved) **reference PDF** against a **candidate PDF** to determine whether the candidate matches the expected layout.

> **Scope constraint:** Do not validate document content or business meaning. Detect only layout and formatting defects.

## Validation approach

| Term | Definition |
|---|---|
| **Reference PDF** | A pre-approved, known-good PDF that defines the expected layout. |
| **Candidate PDF** | A newly generated or uploaded PDF that must be checked against the reference. |

The system extracts structural and positional metadata from both PDFs, then compares element-by-element to surface any discrepancies.

## Defect categories

The validator must detect the following classes of layout and formatting defects.

### Signatures

- Missing signatures (present in reference, absent in candidate).
- Misaligned signatures (position deviates beyond an acceptable tolerance).

### Checkboxes

- Missing checkboxes.
- Misaligned checkboxes.
- Checkbox state mismatch — solid fill vs. "X" mark.

### Element positioning

- Elements positioned incorrectly relative to their labels or columns.
- Elements not center-aligned where center alignment is expected.

### Text issues

- Text clipping, wrapping, or overflow beyond the expected bounding box.
- Text or fields overlapping other elements.

### Font issues

- Unexpected font size (differs from reference).
- Unexpected font style — for example, italic where bold is expected, or vice-versa.

### Required fields

- Required fields are present in the layout but rendered empty (no value filled in).

## Non-functional considerations

- The solution should produce a clear, human-readable report of all detected defects.
- Each defect should reference the page number, element location, and a description of the mismatch.
- The comparison should be tolerant of minor rendering differences (configurable tolerance thresholds).

## Technical dependencies

### Python packages

The implementation requires the following Python packages:

| Package | Version | Purpose | Note |
|---------|---------|---------|------|
| **PyMuPDF** | ≥1.23.0 | PDF text extraction with precise font and coordinate data | Provides the `fitz` module |
| **pandas** | ≥2.0.0 | Data manipulation and defect report generation | |
| **matplotlib** | ≥3.7.0 | Visualization and defect overlay rendering | |
| **Pillow** | ≥10.0.0 | Image processing for visual overlays | |
| **pdf2image** | ≥1.16.0 | Convert PDF pages to images for visualization | Requires poppler (system dependency) |
| **azure-ai-documentintelligence** | ≥1.0.0b1 | Azure Document Intelligence API client for advanced element detection | Optional - can work without Azure |
| **ipykernel** | Latest | Jupyter notebook kernel support | |
| **ipywidgets** | Latest | Interactive notebook widgets | |

### System dependencies

- **poppler-utils** - Required by pdf2image for PDF to image conversion
  - Ubuntu/Debian: `sudo apt-get install -y poppler-utils`
  - macOS: `brew install poppler`
  - Windows: Download from [poppler-windows releases](https://github.com/oschwartz10612/poppler-windows/releases)

### Environment setup

**Recommended approach:**

Use `uv` for fast, reliable package management with automatic virtual environment handling:

```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Set up project
cd pdf-layout-validator
uv init --no-readme
uv add PyMuPDF pandas matplotlib Pillow pdf2image azure-ai-documentintelligence ipykernel ipywidgets

# Activate environment
source .venv/bin/activate  # Linux/macOS
```

**Alternative approach:**

Traditional pip with manual virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
```

### Azure configuration (optional)

For enhanced checkbox and signature detection using Azure Document Intelligence:

```bash
export AZURE_DOC_INTELLIGENCE_ENDPOINT="https://your-resource.cognitiveservices.azure.com/"
export AZURE_DOC_INTELLIGENCE_KEY="your-key-here"
```

If Azure credentials are not configured, the notebook gracefully degrades to PyMuPDF-only mode, which still provides:
- Position misalignment detection
- Font attribute differences
- Text overflow/clipping detection
- Text overlap detection
- Empty field detection
- Center-alignment validation
