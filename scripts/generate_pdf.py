from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# Generate reference PDF with checkbox at (100, 200)
c = canvas.Canvas("reference.pdf", pagesize=letter)
c.rect(100, 200, 20, 20, stroke=1, fill=0)  # Checkbox
c.drawString(130, 205, "I agree to terms")
c.save()

# Generate broken PDF with checkbox at (110, 200) — misaligned by 10px
c2 = canvas.Canvas("candidate_misaligned.pdf", pagesize=letter)
c2.rect(110, 200, 20, 20, stroke=1, fill=0)
c2.drawString(130, 205, "I agree to terms")
c2.save()