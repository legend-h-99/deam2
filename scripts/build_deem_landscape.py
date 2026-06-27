from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "مقترح برنامج مبتكر وملهم - ديم الطفولة.docx"
LOGO = ROOT / "public" / "deem-logo.png"
HERO = ROOT / "public" / "hero-children-1600.jpg"

FONT = "Arial"
PURPLE = "70427E"
PURPLE_LIGHT = "A66DB2"
TEAL = "23857F"
TEAL_LIGHT = "4DB5AE"
INK = "263630"
MUTED = "67756F"
WHITE = "FFFFFF"
PALE_PURPLE = "F4EDF6"
PALE_TEAL = "E9F7F5"
PALE_GRAY = "F4F6F5"
BORDER = "D3E0DC"
CONTENT_DXA = 15250


def rgb(value):
    return RGBColor.from_string(value)


def set_run(run, size=10, color=INK, bold=False, font=FONT):
    run.font.name = font
    run.font.size = Pt(size)
    run.font.color.rgb = rgb(color)
    run.bold = bold
    r_pr = run._element.get_or_add_rPr()
    for key in ("ascii", "hAnsi", "cs"):
        r_pr.rFonts.set(qn(f"w:{key}"), font)
    r_pr.set(qn("w:rtl"), "1")
    return run


def rtl(paragraph, align=WD_ALIGN_PARAGRAPH.RIGHT):
    paragraph.alignment = align
    p_pr = paragraph._p.get_or_add_pPr()
    bidi = p_pr.find(qn("w:bidi"))
    if bidi is None:
        bidi = OxmlElement("w:bidi")
        p_pr.append(bidi)
    bidi.set(qn("w:val"), "1")


def shade_paragraph(paragraph, fill, border=None):
    p_pr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    p_pr.append(shd)
    if border:
        p_bdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "10")
        bottom.set(qn("w:space"), "2")
        bottom.set(qn("w:color"), border)
        p_bdr.append(bottom)
        p_pr.append(p_bdr)


def paragraph(doc, text, size=10, color=INK, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
              before=0, after=5, line=1.12, keep=False):
    p = doc.add_paragraph()
    rtl(p, align)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    p.paragraph_format.keep_with_next = keep
    set_run(p.add_run(text), size=size, color=color, bold=bold)
    return p


def title_band(doc, number, title, subtitle=None):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.style = "Table Grid"
    repeat_header(table.rows[0])
    left, right = table.rows[0].cells
    set_cell_fill(left, TEAL)
    set_cell_fill(right, PURPLE)
    left_p = left.paragraphs[0]
    rtl(left_p, WD_ALIGN_PARAGRAPH.CENTER)
    set_run(left_p.add_run(number), size=20, color=WHITE, bold=True)
    right_p = right.paragraphs[0]
    rtl(right_p, WD_ALIGN_PARAGRAPH.RIGHT)
    set_run(right_p.add_run(title), size=19, color=WHITE, bold=True)
    set_table_geometry(table, [1700, CONTENT_DXA - 1700])
    if subtitle:
        paragraph(doc, subtitle, size=9.5, color=MUTED, align=WD_ALIGN_PARAGRAPH.RIGHT, after=7)
    else:
        paragraph(doc, "", size=1, after=2)


def set_cell_fill(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=85, start=120, bottom=85, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for name, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{name}"))
        if node is None:
            node = OxmlElement(f"w:{name}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    tr_pr.append(header)


def set_table_geometry(table, widths):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_pr = table._tbl.tblPr
    bidi = tbl_pr.find(qn("w:bidiVisual"))
    if bidi is None:
        bidi = OxmlElement("w:bidiVisual")
        tbl_pr.append(bidi)
    bidi.set(qn("w:val"), "1")
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths)))
    tbl_w.set(qn("w:type"), "dxa")
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)
    for row in table.rows:
        for index, cell in enumerate(row.cells):
            width = widths[index]
            cell.width = width
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell)
            tc_w = cell._tc.get_or_add_tcPr().find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                cell._tc.get_or_add_tcPr().append(tc_w)
            tc_w.set(qn("w:w"), str(width))
            tc_w.set(qn("w:type"), "dxa")


def table(doc, headers, rows, widths, font_size=8.6, header_fill=TEAL, first_bold=True):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    repeat_header(t.rows[0])
    for i, text in enumerate(headers):
        cell = t.rows[0].cells[i]
        set_cell_fill(cell, header_fill)
        p = cell.paragraphs[0]
        rtl(p, WD_ALIGN_PARAGRAPH.CENTER)
        p.paragraph_format.space_after = Pt(0)
        set_run(p.add_run(str(text)), size=font_size, color=WHITE, bold=True)
    for row_index, values in enumerate(rows):
        cells = t.add_row().cells
        for i, value in enumerate(values):
            if row_index % 2:
                set_cell_fill(cells[i], PALE_GRAY)
            p = cells[i].paragraphs[0]
            rtl(p, WD_ALIGN_PARAGRAPH.CENTER if i < 2 else WD_ALIGN_PARAGRAPH.RIGHT)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.02
            set_run(p.add_run(str(value)), size=font_size, color=INK, bold=first_bold and i == 0)
    set_table_geometry(t, widths)
    paragraph(doc, "", size=1, after=1)
    return t


def cards(doc, items, fills=None, number_size=23, label_size=9.5):
    fills = fills or [PALE_PURPLE, PALE_TEAL] * 4
    t = doc.add_table(rows=1, cols=len(items))
    t.style = "Table Grid"
    repeat_header(t.rows[0])
    widths = [CONTENT_DXA // len(items)] * len(items)
    widths[-1] += CONTENT_DXA - sum(widths)
    for i, (value, label) in enumerate(items):
        cell = t.rows[0].cells[i]
        set_cell_fill(cell, fills[i % len(fills)])
        p = cell.paragraphs[0]
        rtl(p, WD_ALIGN_PARAGRAPH.CENTER)
        p.paragraph_format.space_after = Pt(1)
        set_run(p.add_run(value), size=number_size, color=PURPLE if i % 2 == 0 else TEAL, bold=True)
        p2 = cell.add_paragraph()
        rtl(p2, WD_ALIGN_PARAGRAPH.CENTER)
        p2.paragraph_format.space_after = Pt(0)
        set_run(p2.add_run(label), size=label_size, color=INK, bold=True)
    set_table_geometry(t, widths)
    paragraph(doc, "", size=1, after=1)


def bullets(doc, items, columns=2, font_size=9.6, fill=PALE_TEAL):
    rows_count = (len(items) + columns - 1) // columns
    t = doc.add_table(rows=rows_count, cols=columns)
    t.style = "Table Grid"
    repeat_header(t.rows[0])
    widths = [CONTENT_DXA // columns] * columns
    widths[-1] += CONTENT_DXA - sum(widths)
    for idx in range(rows_count * columns):
        row, col = divmod(idx, columns)
        cell = t.rows[row].cells[col]
        set_cell_fill(cell, fill if idx % 2 == 0 else PALE_PURPLE)
        p = cell.paragraphs[0]
        rtl(p, WD_ALIGN_PARAGRAPH.RIGHT)
        p.paragraph_format.space_after = Pt(0)
        text = items[idx] if idx < len(items) else ""
        set_run(p.add_run(("●  " + text) if text else ""), size=font_size, color=INK)
    set_table_geometry(t, widths)
    paragraph(doc, "", size=1, after=1)


def steps(doc, items):
    t = doc.add_table(rows=1, cols=len(items))
    t.style = "Table Grid"
    repeat_header(t.rows[0])
    widths = [CONTENT_DXA // len(items)] * len(items)
    widths[-1] += CONTENT_DXA - sum(widths)
    for i, (days, title, output) in enumerate(items):
        cell = t.rows[0].cells[i]
        set_cell_fill(cell, PALE_PURPLE if i % 2 == 0 else PALE_TEAL)
        p = cell.paragraphs[0]
        rtl(p, WD_ALIGN_PARAGRAPH.CENTER)
        set_run(p.add_run(days), size=8.5, color=PURPLE if i % 2 == 0 else TEAL, bold=True)
        p2 = cell.add_paragraph()
        rtl(p2, WD_ALIGN_PARAGRAPH.CENTER)
        p2.paragraph_format.space_after = Pt(2)
        set_run(p2.add_run(title), size=11, color=INK, bold=True)
        p3 = cell.add_paragraph()
        rtl(p3, WD_ALIGN_PARAGRAPH.CENTER)
        p3.paragraph_format.space_after = Pt(0)
        set_run(p3.add_run(output), size=8.1, color=MUTED)
    set_table_geometry(t, widths)
    paragraph(doc, "", size=1, after=1)


def page_break(doc):
    doc.add_page_break()


def page_field(paragraph):
    run = paragraph.add_run()
    set_run(run, size=8, color=MUTED)
    for kind, text in (("begin", None), (None, " PAGE "), ("separate", None), (None, "1"), ("end", None)):
        if kind:
            node = OxmlElement("w:fldChar")
            node.set(qn("w:fldCharType"), kind)
        else:
            node = OxmlElement("w:instrText" if text == " PAGE " else "w:t")
            node.text = text
        run._r.append(node)


def configure(doc):
    section = doc.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width = Cm(29.7)
    section.page_height = Cm(21)
    section.top_margin = Inches(0.62)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.55)
    section.right_margin = Inches(0.55)
    section.header_distance = Inches(0.2)
    section.footer_distance = Inches(0.2)

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(10)
    normal.font.color.rgb = rgb(INK)
    normal._element.rPr.rFonts.set(qn("w:ascii"), FONT)
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
    normal._element.rPr.rFonts.set(qn("w:cs"), FONT)

    header = section.header
    ht = header.add_table(rows=1, cols=2, width=Inches(10.55))
    ht.style = "Table Grid"
    left, right = ht.rows[0].cells
    set_cell_fill(left, PALE_TEAL)
    set_cell_fill(right, WHITE)
    lp = left.paragraphs[0]
    rtl(lp, WD_ALIGN_PARAGRAPH.RIGHT)
    set_run(lp.add_run("برنامج مبتكر وملهم  |  جمعية ديم للطفولة"), size=8.5, color=TEAL, bold=True)
    rp = right.paragraphs[0]
    rp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    picture = rp.add_run().add_picture(str(LOGO), width=Inches(0.85))
    doc_pr = picture._inline.docPr
    doc_pr.set("title", "شعار جمعية ديم للطفولة")
    doc_pr.set("descr", "الشعار الرسمي لجمعية ديم للطفولة")
    repeat_header(ht.rows[0])
    set_table_geometry(ht, [CONTENT_DXA - 1800, 1800])

    footer = section.footer
    ft = footer.add_table(rows=1, cols=2, width=Inches(10.55))
    ft.style = "Table Grid"
    left, right = ft.rows[0].cells
    lp = left.paragraphs[0]
    rtl(lp, WD_ALIGN_PARAGRAPH.LEFT)
    page_field(lp)
    rp = right.paragraphs[0]
    rtl(rp, WD_ALIGN_PARAGRAPH.RIGHT)
    set_run(rp.add_run("من الفكرة إلى الأثر... طفل ملهم يكتشف ويبتكر"), size=8, color=PURPLE, bold=True)
    repeat_header(ft.rows[0])
    set_table_geometry(ft, [1800, CONTENT_DXA - 1800])


def build():
    doc = Document()
    configure(doc)

    # 01 Cover
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(5)
    picture = p.add_run().add_picture(str(HERO), width=Inches(7.1), height=Inches(3.55))
    picture._inline.docPr.set("descr", "طفلان يعملان على نشاط إبداعي بإشراف مربية")
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(1)
    picture = p2.add_run().add_picture(str(LOGO), width=Inches(2.2))
    picture._inline.docPr.set("descr", "الشعار الرسمي لجمعية ديم للطفولة")
    paragraph(doc, "مقترح دعم برنامج مبتكر وملهم", size=26, color=PURPLE, bold=True,
              align=WD_ALIGN_PARAGRAPH.CENTER, after=2, line=1)
    paragraph(doc, "برنامج تطبيقي لتنمية الإبداع وحل المشكلات لدى الأطفال", size=13, color=TEAL,
              bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=3)
    paragraph(doc, "جمعية ديم للطفولة - منطقة جازان  |  الموازنة التقديرية: 80,000 ريال سعودي",
              size=10, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)

    # 02 TOC + snapshot
    page_break(doc)
    title_band(doc, "02", "محتويات المقترح", "مسار قراءة مختصر للجهة الداعمة")
    toc = [
        ("03", "جمعية ديم للطفولة"), ("04", "السياق وتعريف البرنامج"),
        ("05", "المبررات والأهداف"), ("06", "نموذج التنفيذ والفئات"),
        ("07", "جاهزية البرنامج"), ("08", "مراحل الإعداد والتجهيز"),
        ("09", "المسار التدريبي"), ("10", "المخرجات وقياس الأثر"),
        ("11", "القيمة المقدمة للمانح"), ("12", "الموازنة التقديرية"),
        ("13", "الخاتمة"),
    ]
    bullets(doc, [f"{n}  {label}" for n, label in toc], columns=3, font_size=10.4)
    paragraph(doc, "ملخص الأرقام", size=12, color=PURPLE, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=4, after=4)
    cards(doc, [("80", "طفلًا وطفلة"), ("15", "يومًا تدريبيًا"), ("90", "ساعة تدريبية"),
                ("15+", "نموذجًا أوليًا"), ("80,000", "ريال سعودي")], number_size=20)

    # 03 About
    page_break(doc)
    title_band(doc, "03", "جمعية ديم للطفولة", "الجمعية الأولى المتخصصة في قطاع الطفولة بمنطقة جازان")
    paragraph(doc, "سجل المركز الوطني لتنمية القطاع غير الربحي جمعية ديم للطفولة بترخيص رقم (1000824700). تأسست الجمعية بتاريخ 22/11/2025م لتقديم برامج متخصصة للأطفال والمربين والعاملين في قطاع الطفولة.", size=11)
    cards(doc, [("الرؤية", "تكامل تربوي يصنع طفلًا واثقًا ومربيًا ملهمًا"),
                ("الرسالة", "تنمية قدرات الطفل وكشف مواهبه وتحصين بيئته"),
                ("المنهج", "تمكين المختص والمربي والطفل")], number_size=13, label_size=9)
    paragraph(doc, "أهداف الجمعية", size=12, color=TEAL, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=3)
    bullets(doc, [
        "تعزيز قدرات الطفل المعرفية والسلوكية.", "تقديم برامج تربوية ومهارية للأطفال.",
        "تأهيل العاملين المتخصصين في مرحلة الطفولة.", "تمكين المربين من أدوات التربية الحديثة.",
        "رفع وعي المجتمع بخصائص الطفولة واحتياجاتها.",
    ], columns=3, font_size=10)

    # 04 Context and definition
    page_break(doc)
    title_band(doc, "04", "السياق الوطني وتعريف البرنامج", "برنامج يربط التعلم باللعب والتطبيق")
    paragraph(doc, "تضع رؤية المملكة 2030 تنمية القدرات البشرية ضمن أولوياتها. وتحتاج الأجيال الجديدة إلى مهارات التعلم المستمر والتفكير المرن وصناعة الحلول. صممت جمعية ديم برنامج «مبتكر وملهم» لتدريب الأطفال على هذه المهارات في بيئة تراعي خصائصهم العمرية.", size=11)
    paragraph(doc, "يختار كل طفل مشكلة من المنزل أو المدرسة أو الحي. يساعده المدربون على فهمها، وتحديد احتياجات المتأثرين بها، وتوليد البدائل، واختيار الحل، وبناء نموذج أولي وتحسينه. ويعرض المشاركون مشروعاتهم في معرض «كأس المبدعين».", size=11)
    paragraph(doc, "رحلة الطفل داخل البرنامج", size=12, color=PURPLE, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=4)
    steps(doc, [
        ("01", "اختيار المشكلة", "مشكلة من حياة الطفل"),
        ("02", "فهم المستفيد", "احتياجات وأسباب واضحة"),
        ("03", "توليد الحلول", "بدائل متعددة"),
        ("04", "بناء النموذج", "اختبار وتحسين"),
        ("05", "العرض", "مشروع أمام لجنة التحكيم"),
    ])

    # 05 Rationale and goals
    page_break(doc)
    title_band(doc, "05", "مبررات المشروع وأهدافه", "الاحتياج الذي يعالجه البرنامج والمهارات التي يطورها")
    bullets(doc, [
        "تفتقر جازان إلى برامج تطبيقية متخصصة للأطفال في الابتكار وحل المشكلات.",
        "يحتاج الأطفال إلى بيئة آمنة لاختبار الأفكار والتعلم من الخطأ.",
        "تساعد البرامج المبكرة على اكتشاف المواهب وتوجيهها.",
        "يدعم البرنامج مستهدفات تنمية القدرات البشرية في رؤية المملكة 2030.",
    ], columns=2, font_size=10.2)
    paragraph(doc, "الهدف العام", size=12, color=PURPLE, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=4)
    p = paragraph(doc, "إكساب الأطفال معارف ومهارات عملية في الإبداع والابتكار وفق منهجية التفكير التصميمي، وتأهيلهم لتطوير حلول ونماذج أولية وعرضها بثقة.", size=10.5, after=5)
    shade_paragraph(p, PALE_PURPLE, PURPLE_LIGHT)
    bullets(doc, [
        "الملاحظة وطرح الأسئلة.", "تحليل المشكلات وصياغة التحدي.",
        "توليد الأفكار واختيار الحل.", "بناء النماذج واختبارها.",
        "التواصل والقيادة والعمل الجماعي.", "العرض أمام الجمهور بثقة.",
        "التعرف إلى نماذج محلية ملهمة.", "تصميم حلول تخدم المجتمع.",
    ], columns=4, font_size=9.2)

    # 06 Operating model
    page_break(doc)
    title_band(doc, "06", "نموذج التنفيذ والفئات المستهدفة", "أربع مجموعات منفصلة للبنين والبنات")
    cards(doc, [("80", "طفلًا وطفلة"), ("40", "بنتًا"), ("40", "ولدًا"),
                ("4", "مجموعات"), ("9-15", "سنة")], number_size=22)
    paragraph(doc, "توزيع المشاركين", size=12, color=TEAL, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=3)
    table(doc, ("الفئة", "العدد", "العمر", "التنظيم"), [
        ("البنات", "40", "9-15 سنة", "مجموعتان بحسب الفئة العمرية"),
        ("الأولاد", "40", "9-15 سنة", "مجموعتان بحسب الفئة العمرية"),
    ], [2800, 2100, 2700, CONTENT_DXA - 7600], font_size=9.8)
    paragraph(doc, "المدة والساعات", size=12, color=PURPLE, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=3)
    cards(doc, [("15", "يومًا تدريبيًا"), ("45", "ساعة لكل مسار"), ("90", "ساعة إجمالًا"),
                ("85%", "حضور مستهدف")], number_size=21)

    # 07 Readiness
    page_break(doc)
    title_band(doc, "07", "جاهزية البرنامج", "مقومات التنفيذ التي أعدتها الجمعية")
    readiness = [
        ("مقر مناسب ومهيأ", "متوفر"), ("موافقة الجهة الإشرافية", "متوفرة"),
        ("جاهزية إدارية وتنظيمية", "مكتملة"), ("فريق تدريبي مؤهل", "جاهز"),
        ("محتوى وحقائب وأنشطة", "مكتمل"), ("أدوات قياس ومتابعة", "جاهزة"),
        ("خطة مخاطر وتوثيق وحفل", "جاهزة"),
    ]
    table(doc, ("مقوّم الجاهزية", "الحالة"), readiness,
          [CONTENT_DXA - 3200, 3200], font_size=10.2)
    p = paragraph(doc, "يبدأ فريق الجمعية الجدول التنفيذي بعد اعتماد التمويل وتاريخ الانطلاق مع الجهة الداعمة.", size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=4)
    shade_paragraph(p, PALE_TEAL, TEAL_LIGHT)

    # 08 Preparation schedule
    page_break(doc)
    title_band(doc, "08", "مراحل الإعداد والتجهيز", "أعمال مكتملة وخطوات قصيرة تسبق التدريب")
    paragraph(doc, "الأعمال المكتملة", size=11.5, color=PURPLE, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, after=3)
    table(doc, ("المرحلة", "الحالة", "المخرج"), [
        ("تصميم وبناء المشروع", "مكتملة", "تصور متكامل للبرنامج"),
        ("تطوير المحتوى والمواد", "مكتملة", "حقائب وأنشطة وأدوات جاهزة"),
        ("مراجعة الأفكار واعتماد الخطة", "مكتملة", "خطة تنفيذية وتوزيع مهام"),
        ("استكمال الموافقات والتصاريح", "مكتملة", "جاهزية نظامية للبدء"),
    ], [3900, 2500, CONTENT_DXA - 6400], font_size=8.8)
    paragraph(doc, "التجهيز قبل التنفيذ", size=11.5, color=TEAL, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=2, after=3)
    table(doc, ("الخطوة", "المدة", "المخرج"), [
        ("تجهيز الهوية والإعلان", "يوم", "مواد تعريفية جاهزة"),
        ("الإعلان وفتح التسجيل", "3 أيام", "قائمة أولية"),
        ("الفرز وتقسيم المجموعات", "يومان", "أربع مجموعات"),
        ("التواصل مع أولياء الأمور", "يوم", "موافقات وتأكيد مشاركة"),
        ("تجهيز المقر والحقائب", "يومان", "مقر وأدوات جاهزة"),
        ("الاجتماع النهائي للفريق", "يوم", "خطة تشغيل نهائية"),
    ], [3900, 2500, CONTENT_DXA - 6400], font_size=8.5)

    # 09 Training pathway
    page_break(doc)
    title_band(doc, "09", "المسار التدريبي", "خمسة عشر يومًا من الإلهام إلى العرض")
    steps(doc, [
        ("الأيام 1-3", "الإلهام والتهيئة", "الإبداع والثقة والعمل الجماعي"),
        ("الأيام 4-6", "اكتشاف المشكلة", "فهم المستفيد وصياغة التحدي"),
        ("الأيام 7-9", "توليد الحلول", "أفكار متعددة واختيار الحل"),
        ("الأيام 10-12", "البناء والاختبار", "نموذج أولي وتحسينات"),
        ("الأيام 13-15", "العرض والاحتفاء", "عرض أمام لجنة التحكيم"),
    ])
    paragraph(doc, "الإغلاق والتوثيق", size=12, color=PURPLE, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=5)
    cards(doc, [("1 يوم", "معرض ابتكارات الأطفال والحفل الختامي"),
                ("3 أيام", "القياس البعدي والتقرير الفني والمالي")], number_size=17, label_size=10)
    p = paragraph(doc, "يستضيف البرنامج طلبة وطالبات من أبناء جازان فازوا في مسابقات الابتكار لعرض تجاربهم أمام المشاركين.", size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, before=4)
    shade_paragraph(p, PALE_TEAL, TEAL_LIGHT)

    # 10 Measurement
    page_break(doc)
    title_band(doc, "10", "المخرجات وقياس الأداء والأثر", "مؤشرات محددة وأدوات توثيق واضحة")
    table(doc, ("المحور", "المؤشر المستهدف"), [
        ("نطاق الاستفادة", "80 طفلًا وطفلة ضمن 4 مجموعات"),
        ("الالتزام", "حضور لا يقل عن 85%"),
        ("الأثر المهاري", "تحسن لا يقل عن 80%"),
        ("جودة المخرجات", "15 نموذجًا أوليًا على الأقل"),
        ("رضا المستفيدين", "رضا لا يقل عن 85%"),
        ("توثيق الأثر", "تقرير فني ومالي ختامي"),
    ], [4200, CONTENT_DXA - 4200], font_size=9)
    paragraph(doc, "أدوات القياس والتوثيق", size=11.5, color=TEAL, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=2)
    bullets(doc, [
        "قياس قبلي وبعدي للمهارات.", "بطاقات ملاحظة الأداء والحضور.",
        "تقييم المدربين للمشاركين.", "بطاقة تحكيم النماذج الأولية.",
        "استبانات رضا الأطفال والأسر.", "توثيق الأنشطة والمشروعات.",
        "تقرير لجنة التحكيم.", "تقرير فني ومالي ختامي.",
    ], columns=4, font_size=8.8)

    # 11 Sponsor value
    page_break(doc)
    title_band(doc, "11", "القيمة المقدمة للجهة المانحة", "حقوق ظهور وتقارير ومشاركة تحددها اتفاقية الشراكة")
    bullets(doc, [
        "إبراز شعار الجهة في المواد التعريفية والتصاميم والتقرير الختامي.",
        "إظهار اسم الجهة وشعارها في المعرض والحفل وشهادات التكريم.",
        "ذكر الجهة في التغطيات الإعلامية المعتمدة.",
        "تزويد الجهة بمواد مختارة قابلة للنشر.",
        "توثيق مشاركة ممثلي الجهة في المعرض والحفل.",
        "تسليم تقرير فني ومالي بنتائج التنفيذ.",
    ], columns=2, font_size=10.3)
    paragraph(doc, "نطاق الأثر المرتبط بالدعم", size=12, color=PURPLE, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, before=4)
    cards(doc, [("80", "طفلًا وطفلة"), ("15+", "نموذجًا أوليًا"),
                ("85%", "رضا مستهدف"), ("1", "تقرير فني ومالي")], number_size=22)

    # 12 Budget
    page_break(doc)
    title_band(doc, "12", "الموازنة التقديرية", "إجمالي الموازنة: 80,000 ريال سعودي")
    budget = [
        ("الكوادر البشرية", "17.5%", "14,000", "التدريب والتيسير والإشراف"),
        ("المحتوى والحقائب والأدوات", "30%", "24,000", "الحقائب والخامات والنماذج"),
        ("الموقع والتجهيزات", "7.5%", "6,000", "القاعات والأجهزة والمساحات"),
        ("الضيافة والإعاشة", "10%", "8,000", "المياه والوجبات الخفيفة"),
        ("التوثيق والتقرير", "3.75%", "3,000", "التصوير والتقرير الختامي"),
        ("مواصلات الأطفال", "3.75%", "3,000", "النقل من نقاط التجمع"),
        ("معرض ابتكارات الأطفال", "8.75%", "7,000", "الأركان واللوحات وطاولات العرض"),
        ("استضافة المبتكرين", "2.5%", "2,000", "اللقاءات والضيافة والتكريم"),
        ("القياس والاحتياطي", "3.75%", "3,000", "الأدوات والتحليل والطوارئ"),
        ("جوائز الأطفال", "5%", "4,000", "جوائز ودروع وهدايا"),
        ("الحفل الختامي", "7.5%", "6,000", "التنظيم والشهادات والتكريم"),
        ("الإجمالي", "100%", "80,000", "جميع تكاليف التنفيذ المباشرة"),
    ]
    table(doc, ("البند", "النسبة", "القيمة (ريال)", "يشمل"), budget,
          [4400, 1900, 2600, CONTENT_DXA - 8900], font_size=7.8, header_fill=PURPLE)

    # 13 Closing
    page_break(doc)
    title_band(doc, "13", "الخاتمة")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    picture = p.add_run().add_picture(str(LOGO), width=Inches(2.8))
    picture._inline.docPr.set("descr", "الشعار الرسمي لجمعية ديم للطفولة")
    paragraph(doc, "يمول دعم برنامج «مبتكر وملهم» تدريب 80 طفلًا وطفلة على التفكير الإبداعي وحل المشكلات وبناء النماذج الأولية.", size=15, color=INK, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=8)
    paragraph(doc, "تقدم الجمعية للجهة الداعمة تقريرًا فنيًا وماليًا، وتوثق مؤشرات التحسن والمشروعات التي أنجزها الأطفال.", size=12, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    p = paragraph(doc, "شراكتكم تمول فرصة تعلم وتطبيق لـ80 طفلًا وطفلة في جازان", size=18, color=PURPLE, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=8)
    shade_paragraph(p, PALE_PURPLE, PURPLE_LIGHT)
    paragraph(doc, "جمعية ديم للطفولة - منطقة جازان", size=11, color=TEAL, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)

    core = doc.core_properties
    core.title = "مقترح برنامج مبتكر وملهم"
    core.subject = "مقترح دعم مقدم من جمعية ديم للطفولة"
    core.author = "جمعية ديم للطفولة"
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
