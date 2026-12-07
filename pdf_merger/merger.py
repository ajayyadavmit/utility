
from pypdf import PdfWriter

# Create PDF writer
merger = PdfWriter()

# PDF files to merge (order matters)
pdf_files = [
    "ijcse.pdf",
    "man.pdf"
]

# Merge PDF files
for pdf in pdf_files:
    merger.append(pdf)

# Save the merged PDF
merger.write("merged_document.pdf")

# Close the writer
merger.close()

print("PDF files merged successfully!")
