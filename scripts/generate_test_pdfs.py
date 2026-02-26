#!/usr/bin/env python3
"""
Generate test PDF pairs for layout validation testing.
Creates reference PDFs (correct) and candidate PDFs (with various defects).

Usage:
    python scripts/generate_test_pdfs.py --output-dir test_data/generated
"""
import argparse
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


class TestPDFGenerator:
    """Generate test PDFs with controlled variations for validation testing."""
    
    def __init__(self, output_dir: Path):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def draw_checkbox(self, c, x, y, size=12, filled=False, style='solid', 
                     misaligned=False, label=None):
        """
        Draw a checkbox with various states.
        
        Args:
            c: Canvas object
            x, y: Position
            size: Checkbox size in points
            filled: Whether checkbox is filled
            style: 'solid', 'x', or 'check'
            misaligned: If True, offset the mark
            label: Optional label text to the right
        """
        # Draw checkbox border
        c.setStrokeColor(colors.black)
        c.setLineWidth(1)
        c.rect(x, y, size, size)
        
        if filled:
            offset_x = 2 if misaligned else 0
            offset_y = -2 if misaligned else 0
            
            if style == 'solid':
                # Solid fill
                c.setFillColor(colors.black)
                c.rect(x + 2 + offset_x, y + 2 + offset_y, 
                      size - 4, size - 4, fill=1, stroke=0)
            elif style == 'x':
                # X mark
                c.setLineWidth(2)
                c.line(x + 2 + offset_x, y + 2 + offset_y, 
                      x + size - 2 + offset_x, y + size - 2 + offset_y)
                c.line(x + size - 2 + offset_x, y + 2 + offset_y, 
                      x + 2 + offset_x, y + size - 2 + offset_y)
            elif style == 'check':
                # Check mark (✓)
                c.setLineWidth(2)
                c.line(x + 2 + offset_x, y + size/2 + offset_y, 
                      x + size/2 + offset_x, y + 2 + offset_y)
                c.line(x + size/2 + offset_x, y + 2 + offset_y, 
                      x + size - 2 + offset_x, y + size - 2 + offset_y)
        
        # Draw label if provided
        if label:
            c.setFillColor(colors.black)
            c.drawString(x + size + 5, y + 2, label)
    
    def draw_signature_field(self, c, x, y, width, height, signed=False, 
                           signature_text="John Doe", label=None):
        """
        Draw a signature field.
        
        Args:
            c: Canvas object
            x, y: Position
            width, height: Field dimensions
            signed: Whether field is signed
            signature_text: Text to show if signed
            label: Optional label above the field
        """
        if label:
            c.setFont("Helvetica", 9)
            c.drawString(x, y + height + 5, label)
        
        # Draw signature line
        c.setStrokeColor(colors.black)
        c.setLineWidth(0.5)
        c.line(x, y, x + width, y)
        
        if signed:
            # Draw signature in cursive style (italic)
            c.setFont("Helvetica-Oblique", 16)
            c.setFillColor(colors.darkblue)
            c.drawString(x + 5, y + 5, signature_text)
    
    def draw_text_field(self, c, x, y, width, label, value, font_size=10,
                       clipped=False, overflow=False, italic=False,
                       misaligned=False):
        """
        Draw a labeled text field with value.
        
        Args:
            c: Canvas object
            x, y: Position
            width: Field width
            label: Field label
            value: Field value
            font_size: Text size
            clipped: If True, value extends beyond field boundary
            overflow: If True, text is too long for field
            italic: If True, use italic font
            misaligned: If True, offset the value
        """
        # Draw label
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(colors.black)
        c.drawString(x, y + 15, label)
        
        # Draw field border
        c.setStrokeColor(colors.gray)
        c.setLineWidth(0.5)
        c.rect(x, y, width, 12)
        
        # Draw value
        font = "Helvetica-Oblique" if italic else "Helvetica"
        c.setFont(font, font_size)
        c.setFillColor(colors.black)
        
        offset_x = 5 if misaligned else 2
        offset_y = -2 if misaligned else 2
        
        # Save graphics state for clipping
        c.saveState()
        
        if not clipped:
            # Create clipping path to field boundary
            clip_path = c.beginPath()
            clip_path.rect(x, y, width, 12)
            c.clipPath(clip_path, stroke=0)
        
        display_value = value
        if overflow:
            # Make text purposely too long
            display_value = value + " EXTRA TEXT THAT OVERFLOWS"
        
        c.drawString(x + offset_x, y + offset_y, display_value)
        c.restoreState()
    
    def draw_table(self, c, x, y, headers, rows, col_widths, row_height=20,
                  misaligned_cell=None):
        """
        Draw a simple table.
        
        Args:
            c: Canvas object
            x, y: Top-left position
            headers: List of header strings
            rows: List of row data (list of lists)
            col_widths: List of column widths
            row_height: Height of each row
            misaligned_cell: Tuple (row_idx, col_idx) for misaligned cell
        """
        c.setStrokeColor(colors.black)
        c.setLineWidth(0.5)
        
        total_width = sum(col_widths)
        num_rows = len(rows) + 1  # +1 for header
        
        # Draw grid
        for i in range(num_rows + 1):
            c.line(x, y - i * row_height, x + total_width, y - i * row_height)
        
        col_x = x
        for width in col_widths:
            c.line(col_x, y, col_x, y - num_rows * row_height)
            col_x += width
        c.line(col_x, y, col_x, y - num_rows * row_height)
        
        # Draw headers
        c.setFont("Helvetica-Bold", 10)
        col_x = x
        for i, header in enumerate(headers):
            c.drawString(col_x + 5, y - row_height + 5, header)
            col_x += col_widths[i]
        
        # Draw rows
        c.setFont("Helvetica", 9)
        for row_idx, row in enumerate(rows):
            col_x = x
            for col_idx, cell in enumerate(row):
                offset_x = 10 if misaligned_cell == (row_idx, col_idx) else 5
                offset_y = -5 if misaligned_cell == (row_idx, col_idx) else 5
                c.drawString(col_x + offset_x, 
                           y - (row_idx + 2) * row_height + offset_y, 
                           str(cell))
                col_x += col_widths[col_idx]

    def generate_scenario_1_checkboxes(self):
        """Scenario 1: Checkbox variations."""
        print("Generating Scenario 1: Checkbox variations...")
        
        # Reference PDF
        ref_path = self.output_dir / "scenario_1_checkboxes_reference.pdf"
        c = canvas.Canvas(str(ref_path), pagesize=letter)
        c.setTitle("Checkbox Test - Reference")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "Checkbox Test Form - REFERENCE")
        
        c.setFont("Helvetica", 12)
        c.drawString(72, 690, "Section A: Selection Options")
        
        # Properly aligned checkboxes
        self.draw_checkbox(c, 90, 650, filled=True, style='solid', 
                          label="Option 1: Solid fill (selected)")
        self.draw_checkbox(c, 90, 620, filled=False, 
                          label="Option 2: Unfilled")
        self.draw_checkbox(c, 90, 590, filled=True, style='check', 
                          label="Option 3: Check mark (selected)")
        self.draw_checkbox(c, 90, 560, filled=True, style='x', 
                          label="Option 4: X mark (selected)")
        
        c.save()
        
        # Candidate PDF with defects
        cand_path = self.output_dir / "scenario_1_checkboxes_candidate.pdf"
        c = canvas.Canvas(str(cand_path), pagesize=letter)
        c.setTitle("Checkbox Test - Candidate (with defects)")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "Checkbox Test Form - CANDIDATE")
        
        c.setFont("Helvetica", 12)
        c.drawString(72, 690, "Section A: Selection Options")
        
        # Defects: misaligned checkmarks, italic font for labels
        self.draw_checkbox(c, 90, 650, filled=True, style='solid', 
                          misaligned=True, label="Option 1: Solid fill (selected)")
        self.draw_checkbox(c, 90, 620, filled=True, style='x',  # Wrong: should be unfilled
                          label="Option 2: Unfilled")
        self.draw_checkbox(c, 90, 590, filled=True, style='check', 
                          misaligned=True, label="Option 3: Check mark (selected)")
        
        # Italic font for this label
        c.setFont("Helvetica-Oblique", 12)
        self.draw_checkbox(c, 90, 560, filled=True, style='x')
        c.drawString(107, 562, "Option 4: X mark (selected)")
        
        c.save()
        print(f"  ✓ Created {ref_path.name} and {cand_path.name}")
    
    def generate_scenario_2_signatures(self):
        """Scenario 2: Signature field variations."""
        print("Generating Scenario 2: Signature fields...")
        
        # Reference PDF
        ref_path = self.output_dir / "scenario_2_signatures_reference.pdf"
        c = canvas.Canvas(str(ref_path), pagesize=letter)
        c.setTitle("Signature Test - Reference")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "Signature Test Form - REFERENCE")
        
        c.setFont("Helvetica", 12)
        c.drawString(72, 690, "Authorization Section")
        
        # Signed fields
        self.draw_signature_field(c, 90, 620, 200, 30, signed=True, 
                                 signature_text="Jane Smith",
                                 label="Applicant Signature:")
        self.draw_signature_field(c, 90, 550, 200, 30, signed=True,
                                 signature_text="Dr. Robert Johnson",
                                 label="Physician Signature:")
        self.draw_signature_field(c, 90, 480, 200, 30, signed=False,
                                 label="Witness Signature (optional):")
        
        c.save()
        
        # Candidate PDF with missing signatures
        cand_path = self.output_dir / "scenario_2_signatures_candidate.pdf"
        c = canvas.Canvas(str(cand_path), pagesize=letter)
        c.setTitle("Signature Test - Candidate (missing signatures)")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "Signature Test Form - CANDIDATE")
        
        c.setFont("Helvetica", 12)
        c.drawString(72, 690, "Authorization Section")
        
        # Missing required signatures
        self.draw_signature_field(c, 90, 620, 200, 30, signed=False,  # Missing!
                                 label="Applicant Signature:")
        self.draw_signature_field(c, 90, 550, 200, 30, signed=True,
                                 signature_text="Dr. Robert Johnson",
                                 label="Physician Signature:")
        self.draw_signature_field(c, 90, 480, 200, 30, signed=False,
                                 label="Witness Signature (optional):")
        
        c.save()
        print(f"  ✓ Created {ref_path.name} and {cand_path.name}")
    
    def generate_scenario_3_text_fields(self):
        """Scenario 3: Text field issues."""
        print("Generating Scenario 3: Text field issues...")
        
        # Reference PDF
        ref_path = self.output_dir / "scenario_3_text_fields_reference.pdf"
        c = canvas.Canvas(str(ref_path), pagesize=letter)
        c.setTitle("Text Fields Test - Reference")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "Personal Information Form - REFERENCE")
        
        # Properly formatted fields
        self.draw_text_field(c, 90, 650, 150, "First Name:", "Mary", font_size=10)
        self.draw_text_field(c, 260, 650, 150, "Middle Name:", "Jane", font_size=10)
        self.draw_text_field(c, 430, 650, 100, "Age:", "25", font_size=10)
        
        self.draw_text_field(c, 90, 600, 320, "Address:", 
                           "123 Main Street, Apartment 4B", font_size=10)
        
        self.draw_text_field(c, 90, 550, 150, "City:", "Springfield", font_size=10)
        self.draw_text_field(c, 260, 550, 80, "State:", "IL", font_size=10)
        self.draw_text_field(c, 360, 550, 80, "ZIP:", "62701", font_size=10)
        
        self.draw_text_field(c, 90, 500, 200, "Phone:", "(555) 123-4567", font_size=10)
        
        c.save()
        
        # Candidate PDF with various text defects
        cand_path = self.output_dir / "scenario_3_text_fields_candidate.pdf"
        c = canvas.Canvas(str(cand_path), pagesize=letter)
        c.setTitle("Text Fields Test - Candidate (with defects)")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "Personal Information Form - CANDIDATE")
        
        # Various defects
        self.draw_text_field(c, 90, 650, 150, "First Name:", "Mary", 
                           font_size=10, italic=True)  # Wrong font style
        self.draw_text_field(c, 260, 650, 150, "Middle Name:", "Jane", 
                           font_size=10, misaligned=True)  # Misaligned
        self.draw_text_field(c, 430, 650, 100, "Age:", "25", 
                           font_size=6)  # Too small font
        
        self.draw_text_field(c, 90, 600, 320, "Address:", 
                           "123 Main Street, Apartment 4B", 
                           font_size=10, overflow=True, clipped=True)  # Overflow
        
        self.draw_text_field(c, 90, 550, 150, "City:", "Springfield", font_size=10)
        self.draw_text_field(c, 260, 550, 80, "State:", "IL", 
                           font_size=10, clipped=True)  # Clipped
        self.draw_text_field(c, 360, 550, 80, "ZIP:", "62701", 
                           font_size=10, misaligned=True)  # Misaligned
        
        self.draw_text_field(c, 90, 500, 200, "Phone:", "(555) 123-4567", 
                           font_size=4)  # Illegibly small
        
        c.save()
        print(f"  ✓ Created {ref_path.name} and {cand_path.name}")
    
    def generate_scenario_4_tables(self):
        """Scenario 4: Table with structured data."""
        print("Generating Scenario 4: Tables and structured data...")
        
        headers = ["Item", "Quantity", "Unit Price", "Total"]
        col_widths = [200, 80, 100, 100]
        rows = [
            ["Widget A", "5", "$10.00", "$50.00"],
            ["Widget B", "3", "$15.00", "$45.00"],
            ["Widget C", "10", "$5.00", "$50.00"],
        ]
        
        # Reference PDF
        ref_path = self.output_dir / "scenario_4_tables_reference.pdf"
        c = canvas.Canvas(str(ref_path), pagesize=letter)
        c.setTitle("Table Test - Reference")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "Invoice - REFERENCE")
        
        c.setFont("Helvetica", 12)
        c.drawString(72, 690, "Order Details:")
        
        self.draw_table(c, 90, 650, headers, rows, col_widths)
        
        c.save()
        
        # Candidate PDF with misaligned cell
        cand_path = self.output_dir / "scenario_4_tables_candidate.pdf"
        c = canvas.Canvas(str(cand_path), pagesize=letter)
        c.setTitle("Table Test - Candidate (with defects)")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 720, "Invoice - CANDIDATE")
        
        c.setFont("Helvetica", 12)
        c.drawString(72, 690, "Order Details:")
        
        # Misaligned cell (row 1, column 2)
        self.draw_table(c, 90, 650, headers, rows, col_widths, 
                       misaligned_cell=(1, 2))
        
        c.save()
        print(f"  ✓ Created {ref_path.name} and {cand_path.name}")
    
    def generate_scenario_5_comprehensive(self):
        """Scenario 5: Comprehensive form with multiple issue types."""
        print("Generating Scenario 5: Comprehensive form...")
        
        # Reference PDF
        ref_path = self.output_dir / "scenario_5_comprehensive_reference.pdf"
        c = canvas.Canvas(str(ref_path), pagesize=letter)
        c.setTitle("Comprehensive Form - Reference")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 750, "Medical Records Request Form - REFERENCE")
        
        # Personal Information
        c.setFont("Helvetica-Bold", 12)
        c.drawString(72, 710, "Section 1: Patient Information")
        
        c.setFont("Helvetica", 10)
        self.draw_text_field(c, 90, 670, 150, "Last Name:", "Johnson", font_size=10)
        self.draw_text_field(c, 260, 670, 120, "First Name:", "Sarah", font_size=10)
        self.draw_text_field(c, 400, 670, 50, "MI:", "K", font_size=10)
        
        self.draw_text_field(c, 90, 640, 120, "Date of Birth:", "03/15/1985", font_size=10)
        self.draw_text_field(c, 230, 640, 150, "SSN:", "123-45-6789", font_size=10)
        
        # Request Type
        c.setFont("Helvetica-Bold", 12)
        c.drawString(72, 600, "Section 2: Type of Records Requested")
        
        self.draw_checkbox(c, 90, 570, filled=True, style='check', 
                          label="Medical History")
        self.draw_checkbox(c, 90, 545, filled=False, 
                          label="Lab Results")
        self.draw_checkbox(c, 90, 520, filled=True, style='check', 
                          label="Imaging Reports")
        self.draw_checkbox(c, 90, 495, filled=False, 
                          label="Billing Records")
        
        # Authorization
        c.setFont("Helvetica-Bold", 12)
        c.drawString(72, 455, "Section 3: Authorization")
        
        c.setFont("Helvetica", 9)
        c.drawString(90, 435, "I authorize the release of my medical records as specified above.")
        
        self.draw_signature_field(c, 90, 380, 200, 30, signed=True,
                                 signature_text="Sarah K Johnson",
                                 label="Patient Signature:")
        
        self.draw_text_field(c, 310, 380, 100, "Date:", "02/15/2026", font_size=10)
        
        c.save()
        
        # Candidate PDF with MULTIPLE defects
        cand_path = self.output_dir / "scenario_5_comprehensive_candidate.pdf"
        c = canvas.Canvas(str(cand_path), pagesize=letter)
        c.setTitle("Comprehensive Form - Candidate (with defects)")
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(72, 750, "Medical Records Request Form - CANDIDATE")
        
        # Personal Information - with defects
        c.setFont("Helvetica-Bold", 12)
        c.drawString(72, 710, "Section 1: Patient Information")
        
        c.setFont("Helvetica", 10)
        self.draw_text_field(c, 90, 670, 150, "Last Name:", "Johnson", 
                           font_size=10, italic=True)  # Wrong font
        self.draw_text_field(c, 260, 670, 120, "First Name:", "Sarah", 
                           font_size=10)
        self.draw_text_field(c, 400, 670, 50, "MI:", "K", 
                           font_size=6)  # Too small
        
        self.draw_text_field(c, 90, 640, 120, "Date of Birth:", "03/15/1985", 
                           font_size=10, misaligned=True)  # Misaligned
        self.draw_text_field(c, 230, 640, 150, "SSN:", "", 
                           font_size=10)  # MISSING DATA
        
        # Request Type - with defects
        c.setFont("Helvetica-Bold", 12)
        c.drawString(72, 600, "Section 2: Type of Records Requested")
        
        self.draw_checkbox(c, 90, 570, filled=True, style='check', 
                          misaligned=True,  # Misaligned mark
                          label="Medical History")
        self.draw_checkbox(c, 90, 545, filled=True, style='x',  # Wrong: should be unfilled
                          label="Lab Results")
        self.draw_checkbox(c, 90, 520, filled=True, style='check', 
                          label="Imaging Reports")
        self.draw_checkbox(c, 90, 495, filled=False, 
                          label="Billing Records")
        
        # Authorization - missing signature
        c.setFont("Helvetica-Bold", 12)
        c.drawString(72, 455, "Section 3: Authorization")
        
        c.setFont("Helvetica", 9)
        c.drawString(90, 435, "I authorize the release of my medical records as specified above.")
        
        self.draw_signature_field(c, 90, 380, 200, 30, signed=False,  # MISSING SIGNATURE
                                 label="Patient Signature:")
        
        self.draw_text_field(c, 310, 380, 100, "Date:", "", 
                           font_size=10)  # MISSING DATE
        
        c.save()
        print(f"  ✓ Created {ref_path.name} and {cand_path.name}")
    
    def generate_all_scenarios(self):
        """Generate all test scenarios."""
        print("\n" + "="*60)
        print("Generating Test PDF Pairs for Layout Validation")
        print("="*60 + "\n")
        
        self.generate_scenario_1_checkboxes()
        self.generate_scenario_2_signatures()
        self.generate_scenario_3_text_fields()
        self.generate_scenario_4_tables()
        self.generate_scenario_5_comprehensive()
        
        print("\n" + "="*60)
        print(f"✓ All test PDFs generated in: {self.output_dir}")
        print("="*60)
        print("\nTest Scenarios Created:")
        print("  1. Checkboxes: filled/unfilled, misaligned, different styles")
        print("  2. Signatures: present vs. missing")
        print("  3. Text Fields: clipping, overflow, font size, alignment")
        print("  4. Tables: structured data with misaligned cells")
        print("  5. Comprehensive: multiple defect types in one form")
        print("\nEach scenario has a REFERENCE (correct) and CANDIDATE (defects) PDF.")
        print("Use these pairs to test your layout validator.\n")


def main():
    parser = argparse.ArgumentParser(
        description="Generate test PDF pairs for layout validation testing"
    )
    parser.add_argument(
        "--output-dir",
        default="test_data/generated",
        help="Output directory for generated PDFs (default: test_data/generated)"
    )
    args = parser.parse_args()
    
    generator = TestPDFGenerator(args.output_dir)
    generator.generate_all_scenarios()


if __name__ == "__main__":
    main()
