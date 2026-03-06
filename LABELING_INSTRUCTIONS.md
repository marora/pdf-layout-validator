# PDF Layout Defect Labeling Instructions

## Task Overview

Examine each form page image and identify visual layout defects. Draw a tight bounding box around each defect and assign one of the 10 labels defined below. Judge quality based solely on what you see in the image — there is no reference document.

A defect is anything that would cause a reasonable person to say "this form looks broken, incomplete, or incorrectly rendered."

---

## Label Definitions

### Group 1: Spatial Defects

#### 1. `TEXT_CLIPPING`

Text is cut off by an enclosing field boundary. Part of the text is visually truncated or extends past a drawn box/rectangle.

**Look for**: Text that runs into or past the edge of a visible form field box, appearing partially hidden.

**Examples**:

- A date value extends 5pt below the bottom edge of its field box
- A name field is too narrow and the last characters are cut off at the right edge

**Not a defect**: Text that fits entirely within its field with visible margin on all sides.

**How to annotate**: Box the clipped text region. Note which edge(s) are clipped (left, right, top, bottom).

---

#### 2. `TEXT_OVERLAP`

Two distinct text elements visually overlap — their rendered regions intersect on the page.

**Look for**: Text from one field or label colliding with text from another. Characters may be stacked, interleaved, or partially occluded.

**Examples**:

- A "Patient Name:" label overlaps the "Date of Birth:" label below it due to insufficient spacing
- A long address value runs into an adjacent column's label

**Not a defect**: Elements that are close but do not actually intersect. Intentional overlays like watermarks or headers.

**How to annotate**: Box the intersection region where the two elements collide.

---

#### 3. `TEXT_WRAPPING`

Text that should fit on a single line has wrapped onto multiple lines, distorting the form layout.

**Look for**: Text entries that are unexpectedly multi-line when the surrounding layout suggests a single-line field. The field height appears stretched compared to its neighbors.

**Examples**:

- An address wraps onto 3 lines inside a single-line field, pushing fields below it down
- A name breaks mid-word onto a second line inside a narrow field

**Not a defect**: Multi-line fields intentionally designed for paragraph text (e.g., "Notes:", "Comments:"). Use surrounding context to judge intent.

**How to annotate**: Box the wrapped text. Note the apparent single-line intent vs. actual multi-line rendering.

---

#### 4. `ELEMENT_MISALIGNMENT`

A form element (text, checkbox, field box) is visually out of alignment with its row, column, or neighboring elements. It breaks the expected grid or layout pattern.

**Look for**: Scan each row or column. If one element is noticeably shifted relative to its neighbors (off-baseline, not aligned with its column), label it.

**Examples**:

- All labels start at the same left edge, but one label is indented 5px to the right
- A field value sits noticeably below the baseline of its adjacent label, while all other rows are aligned
- One checkbox row is shifted down relative to the others in a group

**Not a defect**: Intentional indentation (e.g., sub-items). Elements in different sections with naturally different alignment.

**How to annotate**: Box the misaligned element. Indicate shift direction (e.g., "shifted right", "shifted down") relative to neighbors.

---

### Group 2: Checkbox Defects

#### 5. `CHECKBOX_NOT_CENTERED`

The checkmark (tick, X, or fill) inside a checkbox is not centered within its box boundary.

**Look for**: Check each checked checkbox. Is the mark visually centered? If it is noticeably closer to one edge, label it.

**Examples**:

- A checkmark is pressed against the right and bottom edges, leaving large whitespace on the left and top
- An "X" mark fills only the upper-left quadrant of the checkbox

**Not a defect**: A mark that is approximately centered (minor sub-pixel differences). Empty/unchecked checkboxes.

**How to annotate**: Box the entire checkbox (box + mark). Report shift direction (e.g., "right-bottom").

---

#### 6. `CHECKBOX_RENDERING_ERROR`

A checkbox is visually malformed — the box is distorted, the mark is unrecognizable, or the checkbox is partially drawn.

**Look for**: Broken bounding rectangles, marks that don't resemble a standard check/X/fill, or duplicated/corrupted rendering.

**Examples**:

- A checkbox box is drawn as a parallelogram instead of a rectangle
- Checkmark strokes extend well outside the checkbox boundary
- A checkbox appears double-drawn with overlapping duplicate marks

**Not a defect**: A cleanly rendered checkbox that is simply off-center (use `CHECKBOX_NOT_CENTERED` for that).

**How to annotate**: Box the entire checkbox. Describe the rendering issue.

---

### Group 3: Completeness Defects

#### 7. `EMPTY_REQUIRED_FIELD`

A field that appears required (based on form context) is blank — the label is present but no value follows.

**Look for**: Field labels (typically ending with `:`) followed by empty space. Use context: if *other* fields on the form are filled, a blank one is likely a defect.

**Examples**:

- "SSN: ___________" with no value, while "Name: John Doe" and "DOB: 03/15/1985" are filled
- "Date:" field next to a completed signature is blank

**Not a defect**: A field blank on a form where *all* fields are blank (empty template). Fields explicitly marked "(optional)."

**How to annotate**: Box the field label area. Record the field name (e.g., "SSN:").

---

#### 8. `SIGNATURE_MISSING`

A signature field has no signature content — no typed name, drawn mark, or image in the signature zone.

**Look for**: Labels containing the word "signature" (e.g., "Patient Signature:"). Check the zone below the label (typically above a horizontal line) for any content.

**Examples**:

- "Patient Signature:" with a horizontal line below it, but nothing between label and line
- "Witness Signature:" zone is empty while the adjacent "Patient Signature:" is signed

**Not a defect**: A signature zone containing a typed name, drawn signature, or scanned image. An entirely blank form (template).

**How to annotate**: Box the entire signature zone (from label to the line below). Record the field name.

---

### Group 4: Typography Defects

#### 9. `FONT_INCONSISTENCY`

A text element uses a different font family, size, or style than other elements of the same logical type in the document.

**Look for**: Scan all elements of the same type (all field labels, all field values, all headings). If one deviates from the pattern used by its peers, label it.

**Examples**:

- All field values are in regular upright text, but one value appears in italic
- All labels are the same size, but one label is noticeably smaller
- A section heading is bold, but one heading at the same level is regular weight

**Not a defect**: Intentional style differences (headings bold, values regular). Consistent size differences between labels and values across the entire form.

**How to annotate**: Box the inconsistent text. Note what deviates (font name, size, or style) and what the expected pattern is.

---

#### 10. `ILLEGIBLE_TEXT`

Text is rendered at a size or in a manner that makes it difficult or impossible to read.

**Look for**: Text below approximately 6pt, extremely low contrast against its background, or visually garbled rendering.

**Examples**:

- A middle initial rendered at 6pt while surrounding text is 10pt, making it nearly invisible
- Text color is light gray on white background

**Not a defect**: Small but legible fine print that is intentionally small (copyright notices, disclaimers). Standard body text at 8pt+ that is clearly readable.

**How to annotate**: Box the illegible text. Record the apparent font size and the readability issue.

---

## Annotation Protocol

1. **One bounding box per defect instance.** If one element has multiple issues (e.g., clipped AND misaligned), create separate boxes with separate labels.

2. **Draw tight boxes** around the affected element, not the entire page or section.

3. **Recommended workflow** — scan the image 4 times, once per group:
   - Pass 1: Spatial (clipping, overlap, wrapping, misalignment)
   - Pass 2: Checkboxes (centering, rendering errors)
   - Pass 3: Completeness (empty fields, missing signatures)
   - Pass 4: Typography (font inconsistency, illegibility)

4. **If unsure**, label it. Borderline cases will go through review.

5. **Skip entirely blank forms.** If every field on the page is empty, it is a template, not a set of defects.

---

## Common Pitfalls

- Do not label *intentional* style differences as `FONT_INCONSISTENCY` (e.g., bold headings with regular body text is by design).
- Do not label empty fields on a blank template as `EMPTY_REQUIRED_FIELD` — only flag them when other fields on the same form are filled.
- `CHECKBOX_NOT_CENTERED` and `CHECKBOX_RENDERING_ERROR` are mutually exclusive per checkbox — use the one that best describes the issue.
- Minor sub-pixel misalignments that are not visible to the naked eye should not be labeled.
