# PDF Layout Validator — Solution Approach

## Recommendation: Jupyter Notebook (with path to Python package)

A **Jupyter Notebook is a strong fit** for this problem, especially in the early phases. Here is why — and what to watch for as the solution matures.

### Why a notebook works well here

| Benefit | Relevance to this problem |
|---|---|
| **Visual debugging** | You need to see bounding boxes, overlay misaligned elements, and render PDF pages inline — notebooks handle this natively. |
| **Iterative threshold tuning** | Tolerance values for "misaligned" vs. "acceptable" will require experimentation. A notebook lets you adjust and re-run cells instantly. |
| **Inline documentation** | The validation logic is non-trivial; markdown cells keep the rationale next to the code. |
| **Stakeholder demos** | Business users can review a notebook report with images and tables — no separate reporting layer needed. |

### When to graduate beyond a notebook

If the solution later needs to run unattended in a CI/CD pipeline or process high volumes, refactor the core comparison logic into a Python package and call it from both the notebook (for exploration) and a CLI or API (for automation).

---

## Proposed technology stack

### 1. PDF element extraction

| Option | Strengths | Use when |
|---|---|---|
| **Azure AI Document Intelligence** (Layout model) | Extracts text, tables, selection marks (checkboxes), signatures, and bounding boxes via API. Handles scanned and digital PDFs. | PDFs may be scanned or image-based; you want managed, cloud-scale extraction. |
| **PyMuPDF (`fitz`)** | Fast, local extraction of text spans with exact coordinates, font metadata (name, size, bold, italic), and drawn objects. | PDFs are digitally generated (not scanned); you need precise font-level detail. |

**Recommended approach:** Use both in combination.

- **Azure AI Document Intelligence** to identify high-level elements — signatures, checkboxes (selection marks), tables, and paragraph regions.
- **PyMuPDF** to extract precise font attributes (size, style) and exact text-span bounding boxes for overlap and clipping checks.

### 2. Comparison and defect detection

- **Element matching:** For each element in the reference, find the corresponding element in the candidate by label proximity or coordinate mapping.
- **Position comparison:** Compare bounding-box coordinates with a configurable pixel/point tolerance.
- **Font comparison:** Compare `font_name`, `font_size`, `is_bold`, `is_italic` between matched text spans.
- **Checkbox state:** Compare the selection-mark `state` field returned by Document Intelligence (`selected` vs. `unselected`) or analyze fill patterns.
- **Empty-field detection:** Identify labeled regions in the reference that expect a value; verify the candidate has non-empty content in the same region.

### 3. Visualization and reporting

| Library | Purpose |
|---|---|
| **pdf2image** + **Pillow** | Convert PDF pages to images for side-by-side visual comparison in the notebook. |
| **matplotlib** | Draw bounding boxes and annotations over page images to highlight defects. |
| **pandas** | Structure defect results into a DataFrame for filtering, sorting, and export. |

### 4. Output

- Inline notebook report with annotated page images and a defect summary table.
- Exportable defect report (CSV or JSON) for downstream consumption.

---

## High-level notebook structure

```text
Cell 1  — Configuration (file paths, tolerance thresholds)
Cell 2  — Extract reference PDF elements
Cell 3  — Extract candidate PDF elements
Cell 4  — Match elements between reference and candidate
Cell 5  — Compare positions (detect misalignment)
Cell 6  — Compare checkbox states
Cell 7  — Compare signatures
Cell 8  — Check text clipping, wrapping, overflow
Cell 9  — Check text/field overlap
Cell 10 — Compare font attributes
Cell 11 — Detect empty required fields
Cell 12 — Check center-alignment
Cell 13 — Aggregate defect report (DataFrame)
Cell 14 — Visual overlay of defects on page images
Cell 15 — Export results
```

---

## Azure services involved

| Service | Role |
|---|---|
| **Azure AI Document Intelligence** | Layout extraction (text, tables, selection marks, signatures). |
| **Azure Blob Storage** (optional) | Store reference and candidate PDFs if running at scale. |

## Python dependencies

```text
azure-ai-documentintelligence
PyMuPDF
pdf2image
Pillow
matplotlib
pandas
```

## Next step

Confirm this approach and I will scaffold the Jupyter Notebook with the structure above, wired to Azure AI Document Intelligence and PyMuPDF.
