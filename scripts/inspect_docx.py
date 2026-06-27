from pathlib import Path
import sys

from docx import Document


path = Path(sys.argv[1])
doc = Document(path)

print(f"paragraphs={len(doc.paragraphs)} tables={len(doc.tables)} sections={len(doc.sections)}")
for index, paragraph in enumerate(doc.paragraphs):
    text = " ".join(paragraph.text.split())
    if text:
        print(f"P{index:03d} [{paragraph.style.name}] {text}")

for table_index, table in enumerate(doc.tables):
    print(f"\nTABLE {table_index} rows={len(table.rows)} cols={len(table.columns)}")
    for row_index, row in enumerate(table.rows):
        values = [" ".join(cell.text.split()) for cell in row.cells]
        print(f"R{row_index:02d}: " + " | ".join(values))

for section_index, section in enumerate(doc.sections):
    print(
        f"\nSECTION {section_index}: "
        f"{section.page_width}x{section.page_height}, "
        f"margins={section.top_margin},{section.right_margin},{section.bottom_margin},{section.left_margin}"
    )
    print("HEADER:", " | ".join(p.text for p in section.header.paragraphs if p.text))
    print("FOOTER:", " | ".join(p.text for p in section.footer.paragraphs if p.text))
