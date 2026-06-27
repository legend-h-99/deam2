from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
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
PURPLE = "A66DB2"
PURPLE_DARK = "6F3F7D"
TEAL = "49B3AC"
TEAL_DARK = "237F7A"
INK = "263630"
MUTED = "66756F"
PALE_PURPLE = "F4EDF6"
PALE_TEAL = "EAF7F5"
PALE_GRAY = "F4F6F5"
WHITE = "FFFFFF"
BORDER = "D6E2DE"
PAGE_WIDTH_DXA = 11906
MARGIN_DXA = 1080
CONTENT_WIDTH_DXA = PAGE_WIDTH_DXA - 2 * MARGIN_DXA


def rgb(hex_value):
    return RGBColor.from_string(hex_value)


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=110, start=140, bottom=110, end=140):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for tag, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{tag}"))
        if node is None:
            node = OxmlElement(f"w:{tag}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_paragraph_rtl(paragraph, alignment=WD_ALIGN_PARAGRAPH.RIGHT):
    paragraph.alignment = alignment
    p_pr = paragraph._p.get_or_add_pPr()
    bidi = p_pr.find(qn("w:bidi"))
    if bidi is None:
        bidi = OxmlElement("w:bidi")
        p_pr.append(bidi)
    bidi.set(qn("w:val"), "1")


def set_run(run, size=11, color=INK, bold=False, italic=False, font=FONT):
    run.font.name = font
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), font)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), font)
    run._element.get_or_add_rPr().rFonts.set(qn("w:cs"), font)
    run.font.size = Pt(size)
    run.font.color.rgb = rgb(color)
    run.bold = bold
    run.italic = italic
    run._element.get_or_add_rPr().set(qn("w:rtl"), "1")
    run._element.get_or_add_rPr().set(qn("w:lang"), "ar-SA")
    return run


def set_picture_alt(inline_shape, title, description):
    doc_pr = inline_shape._inline.docPr
    doc_pr.set("title", title)
    doc_pr.set("descr", description)


def add_text(doc, text, size=11, color=INK, bold=False, italic=False,
             align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=7,
             line=1.25, keep=False):
    p = doc.add_paragraph()
    set_paragraph_rtl(p, align)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    p.paragraph_format.keep_with_next = keep
    set_run(p.add_run(text), size=size, color=color, bold=bold, italic=italic)
    return p


def add_bullet(doc, text, level=0, color=INK, after=3):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT)
    p.paragraph_format.right_indent = Inches(0.28 + level * 0.22)
    p.paragraph_format.left_indent = Inches(0)
    p.paragraph_format.first_line_indent = Inches(-0.18)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.18
    set_run(p.add_run(text), size=10.7, color=color)
    return p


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
        bottom.set(qn("w:space"), "4")
        bottom.set(qn("w:color"), border)
        p_bdr.append(bottom)
        p_pr.append(p_bdr)


def add_section_title(doc, title, subtitle=None):
    p = doc.add_paragraph()
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(12 if subtitle is None else 3)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.left_indent = Pt(8)
    p.paragraph_format.right_indent = Pt(8)
    set_run(p.add_run(title), size=18, color=WHITE, bold=True)
    shade_paragraph(p, PURPLE_DARK)
    if subtitle:
        add_text(doc, subtitle, size=9.5, color=MUTED, align=WD_ALIGN_PARAGRAPH.RIGHT,
                 after=12, keep=True)


def add_subheading(doc, title, color=TEAL_DARK, before=9, after=5):
    p = add_text(doc, title, size=13, color=color, bold=True,
                 align=WD_ALIGN_PARAGRAPH.RIGHT, before=before, after=after, keep=True)
    return p


def add_callout(doc, label, body, fill=PALE_TEAL, accent=TEAL_DARK):
    p = doc.add_paragraph()
    set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.RIGHT)
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Pt(10)
    p.paragraph_format.right_indent = Pt(10)
    p.paragraph_format.line_spacing = 1.25
    set_run(p.add_run(f"{label}  "), size=11, color=accent, bold=True)
    set_run(p.add_run(body), size=10.8, color=INK)
    shade_paragraph(p, fill, accent)
    return p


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
    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), "140")
    tbl_ind.set(qn("w:type"), "dxa")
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
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(width))
            tc_w.set(qn("w:type"), "dxa")
            set_cell_margins(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def add_table(doc, headers, rows, widths, header_fill=TEAL_DARK, compact=False):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    header = table.rows[0]
    set_repeat_table_header(header)
    for index, value in enumerate(headers):
        cell = header.cells[index]
        set_cell_shading(cell, header_fill)
        p = cell.paragraphs[0]
        set_paragraph_rtl(p, WD_ALIGN_PARAGRAPH.CENTER)
        p.paragraph_format.space_after = Pt(0)
        set_run(p.add_run(value), size=10.2, color=WHITE, bold=True)
    for row_index, values in enumerate(rows):
        cells = table.add_row().cells
        for index, value in enumerate(values):
            cell = cells[index]
            if row_index % 2:
                set_cell_shading(cell, PALE_GRAY)
            p = cell.paragraphs[0]
            align = WD_ALIGN_PARAGRAPH.CENTER if index == 0 or compact else WD_ALIGN_PARAGRAPH.RIGHT
            set_paragraph_rtl(p, align)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.1
            set_run(p.add_run(str(value)), size=9.6 if compact else 9.9, color=INK,
                    bold=index == 0)
    set_table_geometry(table, widths)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(2)
    return table


def add_page_break(doc):
    doc.add_page_break()


def add_page_field(paragraph):
    set_paragraph_rtl(paragraph, WD_ALIGN_PARAGRAPH.LEFT)
    run = paragraph.add_run()
    set_run(run, size=8.5, color=MUTED)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for node in (begin, instr, separate, text, end):
        run._r.append(node)


def configure_styles(doc):
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(11)
    normal.font.color.rgb = rgb(INK)
    normal._element.rPr.rFonts.set(qn("w:ascii"), FONT)
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
    normal._element.rPr.rFonts.set(qn("w:cs"), FONT)
    normal.paragraph_format.space_after = Pt(7)
    normal.paragraph_format.line_spacing = 1.25
    for name, size, color, before, after in (
        ("Title", 26, PURPLE_DARK, 0, 8),
        ("Subtitle", 14, TEAL_DARK, 0, 10),
        ("Heading 1", 18, PURPLE_DARK, 16, 8),
        ("Heading 2", 13, TEAL_DARK, 12, 6),
        ("Heading 3", 11.5, PURPLE_DARK, 8, 4),
    ):
        style = styles[name]
        style.font.name = FONT
        style.font.size = Pt(size)
        style.font.color.rgb = rgb(color)
        style.font.bold = name != "Subtitle"
        style._element.rPr.rFonts.set(qn("w:ascii"), FONT)
        style._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
        style._element.rPr.rFonts.set(qn("w:cs"), FONT)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True
    for name in ("List Bullet", "List Bullet 2"):
        style = styles[name]
        style.font.name = FONT
        style.font.size = Pt(10.7)
        style._element.rPr.rFonts.set(qn("w:ascii"), FONT)
        style._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
        style._element.rPr.rFonts.set(qn("w:cs"), FONT)


def configure_section(section, first=False):
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.72)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)
    section.header_distance = Inches(0.3)
    section.footer_distance = Inches(0.3)
    section.different_first_page_header_footer = False
    header = section.header
    hp = header.paragraphs[0]
    set_paragraph_rtl(hp, WD_ALIGN_PARAGRAPH.RIGHT)
    hp.paragraph_format.space_after = Pt(0)
    set_run(hp.add_run("جمعية ديم للطفولة  |  برنامج مبتكر وملهم"), size=8.5,
            color=MUTED, bold=True)
    shade_paragraph(hp, WHITE, TEAL)
    footer = section.footer
    table = footer.add_table(rows=1, cols=2, width=Inches(7.27))
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    left, right = table.rows[0].cells
    set_repeat_table_header(table.rows[0])
    left.width = Inches(1.2)
    right.width = Inches(6.07)
    add_page_field(left.paragraphs[0])
    rp = right.paragraphs[0]
    set_paragraph_rtl(rp, WD_ALIGN_PARAGRAPH.RIGHT)
    set_run(rp.add_run("من الفكرة إلى الأثر... طفلٌ مُلهم يكتشف ويبتكر"), size=8.5,
            color=PURPLE_DARK, bold=True)
    for cell in (left, right):
        set_cell_margins(cell, top=30, start=40, bottom=20, end=40)
    set_table_geometry(table, [1700, CONTENT_WIDTH_DXA - 1700])


def build():
    doc = Document()
    configure_styles(doc)
    section = doc.sections[0]
    configure_section(section)

    # Cover: proposal_centerpiece pattern, adapted to Deem's identity.
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    picture = p.add_run().add_picture(str(LOGO), width=Inches(2.7))
    set_picture_alt(picture, "شعار جمعية ديم للطفولة", "الشعار الرسمي لجمعية ديم للطفولة")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    picture = p.add_run().add_picture(str(HERO), width=Inches(7.15), height=Inches(3.55))
    set_picture_alt(picture, "أطفال يتعلمون ويبتكرون", "طفلان يعملان على نشاط إبداعي في بيئة تعليمية بإشراف مربية")
    p.paragraph_format.space_after = Pt(18)
    add_text(doc, "مقترح برنامج", size=12, color=TEAL_DARK, bold=True,
             align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
    add_text(doc, "مبتكر وملهم", size=29, color=PURPLE_DARK, bold=True,
             align=WD_ALIGN_PARAGRAPH.CENTER, after=4, line=1.0)
    add_text(doc, "برنامج ابتكاري لتنمية قدرات الأطفال وصناعة الحلول", size=14,
             color=INK, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    add_text(doc, "من الفكرة إلى الأثر... طفلٌ مُلهم يكتشف ويبتكر", size=11.5,
             color=TEAL_DARK, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=12)
    add_text(doc, "مقدم من جمعية ديم للطفولة - منطقة جازان", size=10.5,
             color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)

    add_page_break(doc)
    add_section_title(doc, "جمعية ديم للطفولة", "جمعية أهلية متخصصة في قطاع الطفولة بمنطقة جازان")
    add_text(doc, "جمعية أهلية مسجلة لدى المركز الوطني لتنمية القطاع غير الربحي بترخيص رقم (1000824700)، وتأسست بتاريخ 22/11/2025م. وهي الجمعية الأولى المتخصصة في قطاع الطفولة بمنطقة جازان.")
    add_text(doc, "تبني الجمعية برامجها بما ينسجم مع مستهدفات رؤية المملكة 2030 في تنمية القدرات البشرية. وتعتمد منهجيتها على «مثلث التمكين»: المختص، والمربي، والطفل. تؤهل الجمعية الكوادر، وتزود المربين بالأدوات، وتقدم للأطفال برامج معرفية ومهارية.")
    add_text(doc, "تجمع الجمعية الخبرة العلمية بالتطبيق. ويعمل فريقها على تنمية مدارك الطفل، ودعم سلوكه الإيجابي، واكتشاف قدراته في مرحلة مبكرة.")
    add_callout(doc, "الرؤية", "تكامل تربوي يصنع طفلًا واثقًا ومربيًا ملهمًا.", PALE_PURPLE, PURPLE_DARK)
    add_callout(doc, "الرسالة", "نصنع أثرًا في حياة الطفل: نُنمي قدراته، ونكشف مواهبه، ونُحصن بيئته؛ بتأهيل المختصين، وتمكين المربين، ورفع وعي المجتمع.")
    add_subheading(doc, "أهداف الجمعية")
    for item in (
        "تعزيز قدرات الطفل في الجوانب المعرفية والسلوكية.",
        "تقديم البرامج التربوية والمهارية للطفل.",
        "تأهيل العاملين المتخصصين في مجال الطفولة.",
        "تمكين المربين من الأدوات والوسائل الحديثة في تربية الطفل.",
        "توعية المجتمع بخصائص مرحلة الطفولة واحتياجاتها وتحدياتها.",
    ):
        add_bullet(doc, item)

    add_page_break(doc)
    add_section_title(doc, "الملخص التنفيذي", "برنامج تدريبي للأطفال من عمر 9 إلى 15 سنة")
    add_text(doc, "تقدم جمعية ديم للطفولة برنامج «مبتكر وملهم» بوصفه تجربة تدريبية تطبيقية تستهدف تنمية مهارات الإبداع والابتكار وحل المشكلات لدى الأطفال المشاركين.")
    add_text(doc, "تنفذ الجمعية البرنامج خلال خمسة عشر يومًا تدريبيًا، بواقع 45 ساعة لكل مسار، وبإجمالي 90 ساعة تدريبية للمسارين. ويشارك فيه 100 طفل وطفلة من عمر 9 إلى 15 سنة ضمن أربع مجموعات منفصلة للبنين والبنات.")
    add_text(doc, "يختار الأطفال مشكلات من حياتهم وبيئتهم. يساعدهم المدربون على فهم المشكلة وتحليلها، ثم توليد الأفكار واختيار الحل وبناء نموذج أولي واختباره. ويعرض المشاركون مشروعاتهم أمام الجمهور في معرض «كأس المبدعين».")
    add_callout(doc, "أسلوب التدريب", "يعمل الأطفال في فرق، ويجربون أفكارهم، ويناقشون النتائج مع المدربين. يوثق فريق البرنامج تقدم كل مشارك ويقيس التحسن قبل التدريب وبعده.")
    rows = [
        ("الجهة المنفذة", "جمعية ديم للطفولة - منطقة جازان"),
        ("اسم البرنامج", "مبتكر وملهم"),
        ("الفئة المستهدفة", "الأطفال من عمر 9 إلى 15 سنة"),
        ("عدد المستفيدين", "100 طفل وطفلة"),
        ("عدد المجموعات", "4 مجموعات منفصلة للبنين والبنات"),
        ("مدة التنفيذ", "15 يومًا تدريبيًا"),
        ("الساعات التدريبية", "45 ساعة لكل مسار - 90 ساعة إجمالًا"),
        ("أبرز المخرجات", "تدريب 100 مشارك وإنتاج 15 نموذجًا أوليًا على الأقل"),
        ("الفعالية الختامية", "معرض كأس المبدعين وحفل التكريم"),
        ("الموازنة التقديرية", "80,000 ريال سعودي"),
    ]
    add_table(doc, ("العنصر", "التفاصيل"), rows, [2600, CONTENT_WIDTH_DXA - 2600], compact=True)

    add_page_break(doc)
    add_section_title(doc, "الاحتياج والحل المقترح", "برامج تطبيقية محدودة مقابل مواهب تحتاج إلى التدريب")
    add_subheading(doc, "الاحتياج")
    add_text(doc, "تضم منطقة جازان أطفالًا يملكون قدرات ومواهب واعدة، بينما تظل البرامج التي تجمع التدريب الإبداعي بالتطبيق محدودة. يحتاج هؤلاء الأطفال إلى فرص تساعدهم على:")
    for item in (
        "طرح الأسئلة والتفكير خارج الأنماط المعتادة.",
        "تجربة أفكارهم دون خوف من الخطأ.",
        "تحويل المعرفة إلى تطبيقات عملية.",
        "بناء نماذج ومشروعات حقيقية.",
        "التعرف إلى نماذج ناجحة من بيئتهم المحلية.",
        "تطوير مهارات التواصل والعمل الجماعي والعرض.",
    ):
        add_bullet(doc, item)
    add_callout(doc, "المشكلة", "لا يجد كثير من الأطفال تدريبًا منتظمًا على التفكير الإبداعي وحل المشكلات، ولا مساحة لاختبار أفكارهم وبناء نماذج أولية.", PALE_PURPLE, PURPLE_DARK)
    add_subheading(doc, "آثار المشكلة")
    for item in (
        "ضعف الثقة بالنفس والتردد في التعبير عن الأفكار.",
        "محدودية القدرة على مواجهة التحديات.",
        "هدر طاقات إبداعية دون اكتشاف أو توجيه.",
        "ضعف الاستعداد لمتطلبات المستقبل.",
    ):
        add_bullet(doc, item)

    add_section_title(doc, "منهج التدريب", "خمسة مكونات تربط الفكرة بالتجربة والقياس")
    add_text(doc, "يستخدم المدربون التفكير التصميمي والتعلم باللعب والعمل الجماعي. ويطبق الأطفال هذه الأدوات على مشكلة يختارونها، ثم يبنون نموذجًا ويعرضون نتائجهم.")
    solution_rows = [
        ("التفكير التصميمي", "فهم المشكلة وبناء حلول متمحورة حول المستفيد."),
        ("التعلم باللعب", "تعزيز المشاركة والفضول في بيئة محفزة."),
        ("العصف الذهني", "إنتاج أكبر قدر ممكن من الأفكار قبل الاختيار."),
        ("التعلم التعاوني", "بناء مهارات الفريق والقيادة وتقاسم المسؤوليات."),
        ("النماذج الأولية", "تحويل الفكرة إلى نموذج قابل للاختبار والتحسين."),
        ("النماذج الملهمة", "الاستفادة من تجارب مبتكرين محليين ناجحين."),
        ("العرض والتقييم", "عرض المشروعات وقياس الأثر والتحسن."),
    ]
    add_table(doc, ("المكوّن", "دوره في التجربة"), solution_rows,
              [2500, CONTENT_WIDTH_DXA - 2500])
    add_subheading(doc, "خصائص التنفيذ")
    for item in (
        "يختار الطفل المشكلة التي سيعمل عليها.",
        "يبني كل فريق فكرة وحلًا ونموذجًا أوليًا.",
        "يستخدم المدربون أنشطة لعب وتطبيقات عملية.",
        "يقيّم المدربون النماذج وفق معايير موحدة.",
        "يعرض طلبة فائزون في مسابقات الاختراعات تجاربهم للمشاركين.",
        "يعرض الأطفال مشروعاتهم في معرض ختامي أمام لجنة تحكيم.",
    ):
        add_bullet(doc, item)

    add_section_title(doc, "أهداف البرنامج", "مهارات محددة يتعلمها الأطفال ويطبقونها")
    add_callout(doc, "الهدف العام", "إكساب الأطفال معارف ومهارات عملية تنمي قدراتهم الإبداعية والابتكارية وفق منهجية التفكير التصميمي، وتأهيلهم لتطوير حلول ومشروعات أولية وعرضها بثقة ووضوح.", PALE_PURPLE, PURPLE_DARK)
    add_subheading(doc, "الأهداف التفصيلية")
    for item in (
        "تنمية مهارات الملاحظة وطرح الأسئلة.",
        "تدريب الأطفال على تحليل المشكلات.",
        "تنمية القدرة على توليد الأفكار.",
        "تدريب الأطفال على اتخاذ القرار واختيار الحل المناسب.",
        "بناء النماذج الأولية واختبارها وتحسينها.",
        "تنمية مهارات التواصل والقيادة والعمل الجماعي.",
        "تعزيز الثقة بالنفس والعرض أمام الجمهور.",
        "التعريف بجهود المملكة في دعم الموهبة والابتكار.",
        "ربط الأطفال بنماذج محلية ملهمة.",
        "تشجيع الأطفال على تقديم حلول تخدم مجتمعهم.",
    ):
        add_bullet(doc, item, after=4)

    add_section_title(doc, "المسار التدريبي", "خمس مراحل خلال خمسة عشر يومًا")
    training_rows = [
        ("الإلهام والتهيئة", "1-3", "فهم الإبداع، وبناء الثقة، والاستعداد للتجربة."),
        ("اكتشاف المشكلة", "4-6", "تحديد مشكلة واضحة وفهم المستفيدين منها."),
        ("توليد الحلول", "7-9", "إنتاج أفكار متعددة واختيار الحل الأنسب."),
        ("البناء والاختبار", "10-12", "بناء نموذج أولي واختباره وتحسينه."),
        ("العرض والاحتفاء", "13-15", "تقديم المشروع أمام الجمهور والمشاركة في المعرض."),
    ]
    add_table(doc, ("المرحلة", "الأيام", "المخرج"), training_rows,
              [2400, 1500, CONTENT_WIDTH_DXA - 3900])
    add_subheading(doc, "استضافة المبتكرين")
    add_text(doc, "تستضيف الجمعية طلبة وطالبات من أبناء جازان فازوا في مسابقات الاختراعات والابتكار خلال المراحل الابتدائية والمتوسطة والثانوية.")
    add_text(doc, "يشرح الضيوف كيف اختاروا الفكرة، وما الصعوبات التي واجهوها، وكيف طوروا اختراعاتهم حتى شاركوا في المسابقات.")
    add_callout(doc, "الفعالية الختامية", "يختتم البرنامج بمعرض «كأس المبدعين» لعرض النماذج الأولية أمام الجمهور ولجنة التحكيم، مع تكريم المشروعات والأفكار المتميزة.")

    add_page_break(doc)
    add_section_title(doc, "جاهزية البرنامج", "المقر والفريق والمحتوى وأدوات القياس جاهزة للتنفيذ")
    add_text(doc, "أعدت الجمعية متطلبات التنفيذ الآتية:")
    readiness = (
        "توفر مقر مناسب وآمن.",
        "وجود موافقة من الجهة الإشرافية.",
        "جاهزية جمعية ديم إداريًا وتنظيميًا.",
        "جاهزية الفريق التدريبي.",
        "اكتمال ملف البرنامج من الفكرة إلى التنفيذ.",
        "جاهزية المحتوى والحقائب والأنشطة.",
        "توفر أدوات القياس والمتابعة.",
        "وجود خطة للمخاطر والتوثيق والحفل الختامي.",
    )
    for item in readiness:
        add_bullet(doc, item, after=5)
    add_callout(doc, "بدء التنفيذ", "يبدأ فريق الجمعية الجدول التنفيذي بعد اعتماد التمويل وتاريخ الانطلاق مع الجهة الداعمة.", PALE_PURPLE, PURPLE_DARK)

    add_section_title(doc, "المخرجات المتوقعة", "نتائج محددة للأطفال والمشروعات والأسر")
    add_subheading(doc, "على مستوى الطفل")
    for item in (
        "تدريب 100 طفل وطفلة.", "تنمية مهارات التفكير الإبداعي.",
        "رفع مستوى الثقة بالنفس.", "تحسين مهارات العرض والتواصل.",
        "تنمية القدرة على حل المشكلات.", "اكتساب مهارات العمل الجماعي والقيادة.",
    ):
        add_bullet(doc, item)
    add_subheading(doc, "على مستوى المشروعات")
    for item in (
        "إنتاج ما لا يقل عن 15 نموذجًا أوليًا.",
        "إعداد ملف مختصر لكل مشروع.",
        "عرض المشروعات أمام لجنة تحكيم.",
        "تكريم المشروعات والأفكار المتميزة.",
    ):
        add_bullet(doc, item)
    add_subheading(doc, "على مستوى الأسرة والمجتمع")
    for item in (
        "رفع وعي الأسر بأهمية الإبداع.", "إبراز مواهب الأطفال.",
        "نشر ثقافة الابتكار في المجتمع.", "بناء شراكات مجتمعية جديدة.",
    ):
        add_bullet(doc, item)

    add_page_break(doc)
    add_section_title(doc, "مؤشرات القياس", "مستهدفات يعتمدها فريق البرنامج في التقرير النهائي")
    indicator_rows = [
        ("عدد الأطفال المستفيدين", "100 طفل وطفلة"),
        ("مستوى التحسن المهاري", "لا يقل عن 80%"),
        ("عدد النماذج الأولية", "15 نموذجًا على الأقل"),
        ("مشاركة الأسر", "حضور الفعالية الختامية"),
        ("رضا المستفيدين", "قياس باستبانات قبلية وبعدية"),
        ("الشراكات الجديدة", "رصد الشراكات والطلبات اللاحقة"),
    ]
    add_table(doc, ("المؤشر", "المستهدف"), indicator_rows,
              [CONTENT_WIDTH_DXA // 2, CONTENT_WIDTH_DXA - CONTENT_WIDTH_DXA // 2])
    add_callout(doc, "منهجية القياس", "يطبق فريق البرنامج أدوات قبلية وبعدية، ويقيّم النماذج الأولية، ويقيس رضا المستفيدين ومشاركة الأسر. ويقدم الفريق النتائج في تقرير فني ومالي.")
    add_subheading(doc, "الموازنة التقديرية")
    p = add_text(doc, "80,000 ريال سعودي", size=24, color=PURPLE_DARK, bold=True,
                 align=WD_ALIGN_PARAGRAPH.CENTER, before=8, after=3, line=1.0)
    shade_paragraph(p, PALE_PURPLE, PURPLE)
    add_text(doc, "تشمل القيمة تنفيذ المسارين والأنشطة والمعرض الختامي.",
             size=9.5, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, after=5)

    add_section_title(doc, "حقوق الجهة الداعمة", "ظهور الهوية والتقارير والمشاركة في الفعالية الختامية")
    for item in (
        "تضع الجمعية هوية الجهة الداعمة في المواد الإعلامية والتوثيق.",
        "تدعو الجمعية ممثلي الجهة إلى الحفل والمعرض الختامي.",
        "تسلم الجمعية الجهة تقريرًا فنيًا وماليًا بنتائج التنفيذ.",
        "تتضمن التقارير مؤشرات التحسن والرضا وعدد النماذج.",
        "تشارك الجهة في لجنة التحكيم عند الاتفاق.",
        "يظهر اسم الجهة في الشهادات ومواد التكريم.",
        "تملك الجهة خيار مناقشة تمويل نسخ لاحقة من البرنامج.",
    ):
        add_bullet(doc, item, after=6)
    add_callout(doc, "نطاق الشراكة", "تمول الجهة تدريب 100 طفل وطفلة وإنتاج 15 نموذجًا أوليًا على الأقل، وتحصل على تقارير التنفيذ والقياس.", PALE_PURPLE, PURPLE_DARK)

    add_page_break(doc)
    add_section_title(doc, "الخاتمة")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(15)
    p.paragraph_format.space_after = Pt(15)
    picture = p.add_run().add_picture(str(LOGO), width=Inches(2.5))
    set_picture_alt(picture, "شعار جمعية ديم للطفولة", "الشعار الرسمي لجمعية ديم للطفولة")
    add_text(doc, "يمول دعم برنامج «مبتكر وملهم» تدريب 100 طفل وطفلة على التفكير الإبداعي وحل المشكلات وبناء النماذج الأولية.",
             size=13, color=INK, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=12)
    add_text(doc, "تقدم الجمعية للجهة الداعمة تقريرًا فنيًا وماليًا بنتائج البرنامج، وتوثق مؤشرات التحسن والمشروعات التي أنجزها الأطفال.",
             size=11.5, color=INK, align=WD_ALIGN_PARAGRAPH.CENTER, after=22)
    p = add_text(doc, "شراكتكم تصنع أثرًا يبدأ بفكرة طفل", size=19, color=PURPLE_DARK,
                 bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=12)
    shade_paragraph(p, PALE_PURPLE, PURPLE)
    add_text(doc, "جمعية ديم للطفولة - جازان", size=11, color=TEAL_DARK,
             bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)

    core = doc.core_properties
    core.title = "مقترح برنامج مبتكر وملهم"
    core.subject = "مقترح دعم مقدم من جمعية ديم للطفولة"
    core.author = "جمعية ديم للطفولة"
    core.keywords = "ديم للطفولة، مبتكر وملهم، جازان، الأطفال، الابتكار"
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
