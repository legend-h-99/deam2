from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path('/Users/hossam/Documents/موقع ديم مشابه أجيال')
OUT = ROOT / 'output' / 'docs' / 'برنامج مبتكر وملهم - تصميم أفقي بخلفيات.docx'
LOGO = ROOT / 'public' / 'deem-logo.png'
HERO = ROOT / 'public' / 'hero-children-1200.jpg'

C = {
    'deep': '0F6072', 'teal': '71C2D0', 'green': '86C440',
    'purple': '8F72B5', 'yellow': 'F2D64B', 'ink': '263238',
    'muted': '66777D', 'line': 'D9E4E5', 'pale': 'F2F7F6',
    'lavender': 'F2EDF7', 'white': 'FFFFFF',
}

BASE_WIDTH = 9360
LANDSCAPE_WIDTH = 13968


def rgb(v): return RGBColor.from_string(v)


def shade(cell, fill):
    pr = cell._tc.get_or_add_tcPr()
    node = pr.find(qn('w:shd'))
    if node is None:
        node = OxmlElement('w:shd'); pr.append(node)
    node.set(qn('w:fill'), C.get(fill, fill))


def margins(cell, top=110, start=140, bottom=110, end=140):
    pr = cell._tc.get_or_add_tcPr()
    mar = pr.first_child_found_in('w:tcMar')
    if mar is None:
        mar = OxmlElement('w:tcMar'); pr.append(mar)
    for side, value in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        n = mar.find(qn(f'w:{side}'))
        if n is None:
            n = OxmlElement(f'w:{side}'); mar.append(n)
        n.set(qn('w:w'), str(value)); n.set(qn('w:type'), 'dxa')


def fit_widths(widths):
    if sum(widths) != BASE_WIDTH:
        return widths
    fitted = [round(v * LANDSCAPE_WIDTH / BASE_WIDTH) for v in widths]
    fitted[-1] += LANDSCAPE_WIDTH - sum(fitted)
    return fitted


def geometry(table, widths, indent=140):
    widths = fit_widths(widths)
    table.autofit = False; table.alignment = WD_TABLE_ALIGNMENT.CENTER
    pr = table._tbl.tblPr
    tw = pr.find(qn('w:tblW'))
    if tw is None: tw = OxmlElement('w:tblW'); pr.append(tw)
    tw.set(qn('w:w'), str(sum(widths))); tw.set(qn('w:type'), 'dxa')
    ti = pr.find(qn('w:tblInd'))
    if ti is None: ti = OxmlElement('w:tblInd'); pr.append(ti)
    ti.set(qn('w:w'), str(indent)); ti.set(qn('w:type'), 'dxa')
    grid = table._tbl.tblGrid
    for child in list(grid): grid.remove(child)
    for width in widths:
        col = OxmlElement('w:gridCol'); col.set(qn('w:w'), str(width)); grid.append(col)
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            prc = cell._tc.get_or_add_tcPr(); tcw = prc.find(qn('w:tcW'))
            if tcw is None: tcw = OxmlElement('w:tcW'); prc.append(tcw)
            tcw.set(qn('w:w'), str(widths[i])); tcw.set(qn('w:type'), 'dxa')
            margins(cell)


def rtl(p, align=WD_ALIGN_PARAGRAPH.RIGHT):
    p.alignment = align
    pr = p._p.get_or_add_pPr(); bidi = pr.find(qn('w:bidi'))
    if bidi is None: bidi = OxmlElement('w:bidi'); pr.append(bidi)
    bidi.set(qn('w:val'), '1')


def run_style(run, size=11, bold=False, color='ink', font='Arial'):
    run.font.name = font; run.font.size = Pt(size); run.font.bold = bold
    run.font.color.rgb = rgb(C.get(color, color))
    rpr = run._element.get_or_add_rPr()
    for key in ('ascii', 'hAnsi', 'cs'): rpr.rFonts.set(qn(f'w:{key}'), font)
    rtl_node = rpr.find(qn('w:rtl'))
    if rtl_node is None: rtl_node = OxmlElement('w:rtl'); rpr.append(rtl_node)
    rtl_node.set(qn('w:val'), '1')


def text(doc, value, size=11, bold=False, color='ink', before=0, after=6,
         align=WD_ALIGN_PARAGRAPH.RIGHT, line=1.25, keep=False):
    p = doc.add_paragraph(); rtl(p, align)
    p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line; p.paragraph_format.keep_with_next = keep
    run_style(p.add_run(value), size, bold, color)
    return p


def heading(doc, value, level=1):
    p = doc.add_paragraph(style=f'Heading {level}'); rtl(p)
    if level == 1: size, before, after, color = 19, 4, 12, 'deep'
    elif level == 2: size, before, after, color = 14, 10, 7, 'deep'
    else: size, before, after, color = 12, 8, 5, 'purple'
    p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = True
    run_style(p.add_run(value), size, True, color)
    return p


def bullet(doc, value, color='ink'):
    p = doc.add_paragraph(style='List Bullet'); rtl(p)
    p.paragraph_format.right_indent = Inches(.375)
    p.paragraph_format.first_line_indent = Inches(-.194)
    p.paragraph_format.left_indent = Inches(0)
    p.paragraph_format.space_after = Pt(4); p.paragraph_format.line_spacing = 1.208
    run_style(p.add_run(value), 10.7, False, color)
    return p


def page_title(doc, number, title, subtitle=None):
    table = doc.add_table(rows=1, cols=2); geometry(table, [1250, 8110])
    shade(table.cell(0, 0), 'purple'); shade(table.cell(0, 1), 'deep')
    p = table.cell(0, 0).paragraphs[0]; rtl(p, WD_ALIGN_PARAGRAPH.CENTER)
    run_style(p.add_run(number), 12, True, 'white')
    p = table.cell(0, 1).paragraphs[0]; rtl(p)
    run_style(p.add_run(title), 15, True, 'white')
    if subtitle: text(doc, subtitle, 10.5, False, 'muted', before=7, after=10)
    else: doc.add_paragraph().paragraph_format.space_after = Pt(2)


def callout(doc, label, value, fill='pale', accent='teal'):
    t = doc.add_table(rows=1, cols=1); geometry(t, [9360]); shade(t.cell(0, 0), fill)
    p = t.cell(0, 0).paragraphs[0]; rtl(p); p.paragraph_format.space_after = Pt(0)
    run_style(p.add_run(label + '  '), 10.7, True, accent)
    run_style(p.add_run(value), 10.7, False, 'ink')
    text(doc, '', after=1)


def table(doc, headers, rows, widths, font=9.5, header='deep', alternating=True):
    t = doc.add_table(rows=1, cols=len(headers)); geometry(t, widths)
    trpr = t.rows[0]._tr.get_or_add_trPr(); trpr.append(OxmlElement('w:tblHeader'))
    for i, h in enumerate(headers):
        cell = t.rows[0].cells[i]; shade(cell, header); cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = cell.paragraphs[0]; rtl(p, WD_ALIGN_PARAGRAPH.CENTER); p.paragraph_format.space_after = Pt(0)
        run_style(p.add_run(h), font, True, 'white')
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(row):
            if alternating and ri % 2: shade(cells[i], 'F6F9F9')
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cells[i].paragraphs[0]; rtl(p); p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.1
            run_style(p.add_run(str(v)), font, False, 'ink')
    geometry(t, widths)
    return t


def metrics(doc, items):
    widths = [9360 // len(items)] * len(items); widths[-1] += 9360 - sum(widths)
    t = doc.add_table(rows=1, cols=len(items)); geometry(t, widths)
    fills = ['deep', 'teal', 'green', 'purple', 'yellow']
    for i, (value, label) in enumerate(items):
        cell = t.cell(0, i); shade(cell, fills[i % len(fills)]); cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = cell.paragraphs[0]; rtl(p, WD_ALIGN_PARAGRAPH.CENTER); p.paragraph_format.space_after = Pt(2)
        run_style(p.add_run(value), 17, True, 'white' if fills[i % len(fills)] != 'yellow' else 'ink')
        p = cell.add_paragraph(); rtl(p, WD_ALIGN_PARAGRAPH.CENTER); p.paragraph_format.space_after = Pt(0)
        run_style(p.add_run(label), 8.5, True, 'white' if fills[i % len(fills)] != 'yellow' else 'ink')


def page_break(doc): doc.add_page_break()


def page_number(p):
    rtl(p, WD_ALIGN_PARAGRAPH.CENTER)
    r = p.add_run(); begin = OxmlElement('w:fldChar'); begin.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText'); instr.set(qn('xml:space'), 'preserve'); instr.text = 'PAGE'
    end = OxmlElement('w:fldChar'); end.set(qn('w:fldCharType'), 'end')
    r._r.extend([begin, instr, end]); run_style(r, 9, False, 'muted')


def page_background(doc):
    root = doc._element
    background = root.find(qn('w:background'))
    if background is None:
        background = OxmlElement('w:background')
        root.insert(0, background)
    background.set(qn('w:color'), 'F7FAFA')
    settings = doc.settings._element
    if settings.find(qn('w:displayBackgroundShape')) is None:
        settings.append(OxmlElement('w:displayBackgroundShape'))


def header_accent(section):
    header = section.header
    band = header.add_table(rows=1, cols=4, width=Inches(9.7))
    geometry(band, [2340, 2340, 2340, 2340])
    for cell, color in zip(band.rows[0].cells, ['deep', 'teal', 'green', 'purple']):
        shade(cell, color)
        margins(cell, 0, 0, 0, 0)
        p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        run_style(p.add_run(' '), 2, False, color)


def styles(doc):
    for name in ['Normal', 'Title', 'Subtitle', 'Heading 1', 'Heading 2', 'Heading 3', 'List Bullet']:
        s = doc.styles[name]; s.font.name = 'Arial'; s._element.rPr.rFonts.set(qn('w:ascii'), 'Arial')
        s._element.rPr.rFonts.set(qn('w:hAnsi'), 'Arial'); s._element.rPr.rFonts.set(qn('w:cs'), 'Arial')
    s = doc.styles['Normal']; s.font.size = Pt(11); s.font.color.rgb = rgb(C['ink'])
    s.paragraph_format.space_after = Pt(6); s.paragraph_format.line_spacing = 1.25


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = Document(); styles(doc); page_background(doc)
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width = Inches(11); sec.page_height = Inches(8.5)
    sec.top_margin = sec.bottom_margin = Inches(.6)
    sec.left_margin = sec.right_margin = Inches(.65)
    sec.header_distance = Inches(.24); sec.footer_distance = Inches(.3)
    hp = sec.header.paragraphs[0]; rtl(hp)
    run_style(hp.add_run('برنامج مبتكر وملهم | جمعية ديم للطفولة'), 8.5, True, 'muted')
    header_accent(sec)
    page_number(sec.footer.paragraphs[0])

    # 1 - Proposal centerpiece cover.
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(4)
    pic = p.add_run().add_picture(str(LOGO), width=Inches(.9)); pic._inline.docPr.set('descr', 'شعار جمعية ديم للطفولة')
    text(doc, 'مقترح دعم برنامج', 10.5, True, 'green', after=3, align=WD_ALIGN_PARAGRAPH.CENTER)
    text(doc, 'مبتكر وملهم', 28, True, 'deep', after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    text(doc, 'برنامج تطبيقي لتنمية الإبداع وحل المشكلات لدى الأطفال', 13, False, 'purple', after=7, align=WD_ALIGN_PARAGRAPH.CENTER)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(7)
    pic = p.add_run().add_picture(str(HERO), width=Inches(6.35)); pic._inline.docPr.set('descr', 'أطفال يشاركون في نشاط تعليمي تطبيقي')
    metrics(doc, [('80', 'طفلًا وطفلة'), ('15', 'يومًا تدريبيًا'), ('90', 'ساعة تدريبية'), ('80,000', 'ريال سعودي')])
    text(doc, 'جمعية ديم للطفولة | منطقة جازان', 10.5, True, 'deep', before=7, after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    text(doc, 'مقترح شراكة وتمويل', 9.5, False, 'muted', align=WD_ALIGN_PARAGRAPH.CENTER)

    # 2 - Executive summary.
    page_break(doc); page_title(doc, '02', 'الملخص التنفيذي', 'قرار التمويل في صفحة واحدة')
    callout(doc, 'البرنامج', 'مسار تطبيقي ينقل الطفل من اختيار مشكلة واقعية إلى بناء نموذج أولي وعرضه أمام لجنة تحكيم.')
    metrics(doc, [('80', 'مستفيدًا'), ('4', 'مجموعات'), ('15+', 'نموذجًا أوليًا'), ('85%', 'رضا مستهدف')])
    heading(doc, 'ما الذي يموله الدعم؟', 2)
    table(doc, ['المحور', 'النطاق'], [
        ('التدريب', '15 يومًا و90 ساعة تدريبية للبنين والبنات.'),
        ('التطبيق', 'أنشطة تفكير تصميمي وخامات لبناء النماذج الأولية.'),
        ('القياس', 'قياس قبلي وبعدي، تحكيم، استبانات رضا، وتقرير ختامي.'),
        ('الاحتفاء', 'معرض ابتكارات الأطفال والحفل الختامي.'),
    ], [2400, 6960], font=10)
    heading(doc, 'النتيجة المتوقعة', 2)
    text(doc, 'يتدرب 80 طفلًا وطفلة على الإبداع وحل المشكلات والعمل الجماعي والعرض، وينتجون 15 نموذجًا أوليًا على الأقل. توثق الجمعية الحضور والتحسن والرضا والمخرجات في تقرير فني ومالي.', 11.2)

    # 3 - Association.
    page_break(doc); page_title(doc, '03', 'جمعية ديم للطفولة', 'الجمعية الأولى المتخصصة في قطاع الطفولة بمنطقة جازان')
    callout(doc, 'التعريف', 'جمعية أهلية مسجلة لدى المركز الوطني لتنمية القطاع غير الربحي بترخيص رقم (1000824700)، وتأسست بتاريخ 22/11/2025م.')
    heading(doc, 'الرؤية', 2); text(doc, 'تكامل تربوي يصنع طفلًا واثقًا ومربيًا ملهمًا.', 13, True, 'purple')
    heading(doc, 'الرسالة', 2); text(doc, 'تنمية قدرات الطفل، وكشف مواهبه، وتحصين بيئته عبر تأهيل المختصين وتمكين المربين ورفع وعي المجتمع.')
    heading(doc, 'منهج التمكين', 2)
    metrics(doc, [('المختص', 'تأهيل مهني'), ('المربي', 'أدوات حديثة'), ('الطفل', 'قدرات ومواهب')])
    heading(doc, 'أهداف الجمعية', 2)
    for item in ['تعزيز قدرات الطفل المعرفية والسلوكية.', 'تقديم برامج تربوية ومهارية للأطفال.', 'تأهيل العاملين المتخصصين في مرحلة الطفولة.', 'تمكين المربين من أدوات التربية الحديثة.', 'رفع وعي المجتمع بخصائص الطفولة واحتياجاتها.']: bullet(doc, item)

    # 4 - Context and definition.
    page_break(doc); page_title(doc, '04', 'السياق وتعريف البرنامج', 'التعلم باللعب والتطبيق')
    text(doc, 'تضع رؤية المملكة 2030 تنمية القدرات البشرية ضمن أولوياتها. ويحتاج الأطفال إلى مهارات التعلم المستمر والتفكير المرن وصناعة الحلول. صممت جمعية ديم برنامج «مبتكر وملهم» ليمنح الأطفال تجربة آمنة تربط المعرفة بالتطبيق.', 11.2)
    heading(doc, 'رحلة الطفل', 2)
    table(doc, ['المرحلة', 'ما ينجزه الطفل'], [
        ('1. اختيار المشكلة', 'يختار تحديًا من المنزل أو المدرسة أو الحي.'),
        ('2. فهم المستفيد', 'يحدد الاحتياجات والأسباب والأطراف المتأثرة.'),
        ('3. توليد الحلول', 'ينتج بدائل ويختار الحل الأنسب.'),
        ('4. بناء النموذج', 'يبني نموذجًا أوليًا ويختبره ويحسنه.'),
        ('5. العرض', 'يعرض المشروع في «كأس المبدعين».'),
    ], [2500, 6860], font=10)
    callout(doc, 'جوهر التجربة', 'يحوّل الطفل فضوله إلى فكرة، والفكرة إلى نموذج، والنموذج إلى أثر يمكن قياسه.', fill='lavender', accent='purple')

    # 5 - Rationale and objectives.
    page_break(doc); page_title(doc, '05', 'المبررات والأهداف', 'الاحتياج الذي يعالجه البرنامج والمهارات التي يطورها')
    heading(doc, 'مبررات التنفيذ', 2)
    for item in ['محدودية البرامج التطبيقية المتخصصة للأطفال في الابتكار وحل المشكلات بمنطقة جازان.', 'حاجة الأطفال إلى بيئة آمنة لاختبار الأفكار والتعلم من الخطأ.', 'أهمية اكتشاف المواهب مبكرًا وربطها بنماذج محلية ملهمة.', 'ارتباط البرنامج بمستهدفات تنمية القدرات البشرية في رؤية المملكة 2030.']: bullet(doc, item)
    heading(doc, 'الهدف العام', 2)
    callout(doc, 'الهدف', 'إكساب الأطفال مهارات عملية في الإبداع والابتكار وفق منهجية التفكير التصميمي، وتأهيلهم لتطوير حلول ونماذج أولية وعرضها بثقة.')
    heading(doc, 'المهارات المستهدفة', 2)
    table(doc, ['مهارات الفهم', 'مهارات البناء', 'مهارات العرض'], [
        ('الملاحظة وطرح الأسئلة', 'توليد الأفكار واختيار الحل', 'التواصل والعمل الجماعي'),
        ('تحليل المشكلة وصياغة التحدي', 'بناء النموذج واختباره', 'القيادة والعرض بثقة'),
        ('فهم المستفيد والسياق', 'التحسين وفق الملاحظات', 'عرض قيمة الحل للمجتمع'),
    ], [3120, 3120, 3120], font=9.5)

    # 6 - Delivery model.
    page_break(doc); page_title(doc, '06', 'نموذج التنفيذ والفئات', 'أربع مجموعات منفصلة للبنين والبنات')
    metrics(doc, [('80', 'طفلًا وطفلة'), ('40', 'بنتًا'), ('40', 'ولدًا'), ('4', 'مجموعات')])
    heading(doc, 'الفئة المستهدفة', 2)
    table(doc, ['الفئة', 'العدد', 'العمر', 'التنظيم'], [
        ('البنات', '40', 'من 9 إلى 15 سنة', 'مجموعتان بحسب العمر'),
        ('الأولاد', '40', 'من 9 إلى 15 سنة', 'مجموعتان بحسب العمر'),
    ], [1900, 1300, 2600, 3560], font=10)
    heading(doc, 'المدة والساعات', 2)
    metrics(doc, [('15', 'يومًا تدريبيًا'), ('45', 'ساعة لكل مسار'), ('90', 'ساعة إجمالًا'), ('85%', 'حضور مستهدف')])
    heading(doc, 'تنظيم التجربة', 2)
    text(doc, 'يفصل البرنامج مجموعات البنين والبنات، ويراعي الفروق العمرية، ويستخدم التعلم باللعب والعمل الجماعي والتفكير التصميمي. ويستضيف نماذج طلابية من أبناء جازان لعرض تجاربهم في مسابقات الابتكار.')

    # 7 - Readiness.
    page_break(doc); page_title(doc, '07', 'جاهزية البرنامج', 'مقومات التنفيذ التي أعدتها الجمعية')
    table(doc, ['مقوّم الجاهزية', 'الحالة'], [
        ('مقر مناسب ومهيأ', 'متوفر'), ('موافقة الجهة الإشرافية', 'متوفرة'),
        ('جاهزية إدارية وتنظيمية', 'مكتملة'), ('فريق تدريبي مؤهل', 'جاهز'),
        ('محتوى وحقائب وأنشطة', 'مكتمل'), ('أدوات قياس ومتابعة', 'جاهزة'),
        ('خطة مخاطر وتوثيق وحفل', 'جاهزة'),
    ], [6660, 2700], font=10)
    callout(doc, 'الانطلاق', 'يبدأ فريق الجمعية الجدول التنفيذي بعد اعتماد التمويل وتاريخ الانطلاق مع الجهة الداعمة.', fill='lavender', accent='purple')
    heading(doc, 'ضبط الجودة', 2)
    for item in ['توزيع واضح للمهام بين الإدارة والمدربين والتوثيق.', 'أدوات قياس للحضور والمهارات والرضا وجودة النماذج.', 'خطة سلامة ومخاطر وتواصل مع أولياء الأمور.']: bullet(doc, item)

    # 8 - Preparation.
    page_break(doc); page_title(doc, '08', 'مراحل الإعداد والتجهيز', 'أعمال مكتملة وخطوات قصيرة تسبق التدريب')
    heading(doc, 'الأعمال المكتملة', 2)
    table(doc, ['المرحلة', 'الحالة', 'المخرج'], [
        ('تصميم وبناء المشروع', 'مكتملة', 'تصور متكامل للبرنامج.'),
        ('تطوير المحتوى والمواد', 'مكتملة', 'حقائب وأنشطة وأدوات جاهزة.'),
        ('مراجعة الأفكار واعتماد الخطة', 'مكتملة', 'خطة تنفيذية وتوزيع مهام.'),
        ('استكمال الموافقات والتصاريح', 'مكتملة', 'جاهزية نظامية للبدء.'),
    ], [3100, 1600, 4660], font=9.4)
    heading(doc, 'التجهيز قبل التنفيذ', 2)
    table(doc, ['الخطوة', 'المدة', 'المخرج'], [
        ('تجهيز الهوية والإعلان', 'يوم', 'مواد تعريفية جاهزة.'),
        ('الإعلان وفتح التسجيل', '3 أيام', 'قائمة أولية بالمتقدمين.'),
        ('الفرز وتقسيم المجموعات', 'يومان', 'أربع مجموعات.'),
        ('التواصل مع أولياء الأمور', 'يوم', 'موافقات وتأكيد مشاركة.'),
        ('تجهيز المقر والحقائب', 'يومان', 'مقر وأدوات جاهزة.'),
        ('الاجتماع النهائي للفريق', 'يوم', 'خطة تشغيل نهائية.'),
    ], [3600, 1500, 4260], font=9.2, header='purple')

    # 9 - Training path.
    page_break(doc); page_title(doc, '09', 'المسار التدريبي', 'خمسة عشر يومًا من الإلهام إلى العرض')
    table(doc, ['الأيام', 'المرحلة', 'المخرج'], [
        ('1 إلى 3', 'الإلهام والتهيئة', 'الإبداع والثقة والعمل الجماعي.'),
        ('4 إلى 6', 'اكتشاف المشكلة', 'فهم المشكلة والمستفيد وصياغة التحدي.'),
        ('7 إلى 9', 'توليد الحلول', 'إنتاج بدائل واختيار الحل.'),
        ('10 إلى 12', 'البناء والاختبار', 'نموذج أولي وتحسينات.'),
        ('13 إلى 15', 'العرض والاحتفاء', 'عرض المشروع أمام لجنة التحكيم.'),
    ], [1800, 2800, 4760], font=10)
    heading(doc, 'الإغلاق والتوثيق', 2)
    table(doc, ['المدة', 'النشاط'], [('يوم واحد', 'معرض ابتكارات الأطفال والحفل الختامي.'), ('3 أيام', 'القياس البعدي وتحليل النتائج وإعداد التقرير الفني والمالي.')], [2200, 7160], font=10, header='purple')
    callout(doc, 'المخرج الرئيس', '15 نموذجًا أوليًا على الأقل، يعرضها الأطفال أمام الأسر والشركاء ولجنة التحكيم.')

    # 10 - Measurement.
    page_break(doc); page_title(doc, '10', 'المخرجات وقياس الأثر', 'مؤشرات محددة وأدوات توثيق واضحة')
    table(doc, ['المحور', 'المستهدف'], [
        ('نطاق الاستفادة', '80 طفلًا وطفلة ضمن 4 مجموعات.'),
        ('الالتزام', 'حضور لا يقل عن 85%.'),
        ('الأثر المهاري', 'تحسن لا يقل عن 80%.'),
        ('جودة المخرجات', '15 نموذجًا أوليًا على الأقل.'),
        ('رضا المستفيدين', 'رضا لا يقل عن 85%.'),
        ('توثيق الأثر', 'تقرير فني ومالي ختامي.'),
    ], [3000, 6360], font=10)
    heading(doc, 'أدوات القياس', 2)
    for item in ['قياس قبلي وبعدي للمهارات.', 'بطاقات ملاحظة الأداء والحضور.', 'تقييم المدربين وبطاقة تحكيم النماذج.', 'استبانات رضا الأطفال والأسر.', 'توثيق الأنشطة والمشروعات.', 'تقرير لجنة التحكيم والتقرير الختامي.']: bullet(doc, item)

    # 11 - Donor value.
    page_break(doc); page_title(doc, '11', 'القيمة المقدمة للجهة المانحة', 'حقوق ظهور وتقارير ومشاركة تحددها اتفاقية الشراكة')
    text(doc, 'تمنح الشراكة الجهة الداعمة دورًا مباشرًا في بناء مهارات الأطفال واكتشاف مواهبهم، مع توثيق النتائج وحقوق ظهور تتفق عليها الجمعية والجهة قبل التنفيذ.', 11.2)
    heading(doc, 'حقوق الشراكة', 2)
    for item in ['إبراز شعار الجهة في المواد التعريفية والتصاميم والتقرير الختامي.', 'إظهار اسم الجهة وشعارها في المعرض والحفل وشهادات التكريم.', 'ذكر الجهة في التغطيات الإعلامية المعتمدة.', 'تزويد الجهة بمواد مختارة قابلة للنشر.', 'توثيق مشاركة ممثلي الجهة في المعرض والحفل.', 'تسليم تقرير فني ومالي بنتائج التنفيذ.']: bullet(doc, item)
    heading(doc, 'نطاق الأثر المرتبط بالدعم', 2)
    metrics(doc, [('80', 'طفلًا وطفلة'), ('15+', 'نموذجًا أوليًا'), ('85%', 'رضا مستهدف'), ('1', 'تقرير ختامي')])

    # 12 - Budget.
    page_break(doc); page_title(doc, '12', 'الموازنة التقديرية', 'إجمالي الموازنة: 80,000 ريال سعودي')
    rows = [
        ('الكوادر البشرية', '17.5%', '14,000', 'التدريب والتيسير والإشراف'),
        ('المحتوى والحقائب والأدوات', '30%', '24,000', 'الحقائب والخامات والنماذج'),
        ('الموقع والتجهيزات', '7.5%', '6,000', 'القاعات والأجهزة والمساحات'),
        ('الضيافة والإعاشة', '10%', '8,000', 'المياه والوجبات الخفيفة'),
        ('التوثيق والتقرير', '3.75%', '3,000', 'التصوير والتقرير الختامي'),
        ('مواصلات الأطفال', '3.75%', '3,000', 'النقل من نقاط التجمع'),
        ('معرض ابتكارات الأطفال', '8.75%', '7,000', 'الأركان واللوحات وطاولات العرض'),
        ('استضافة المبتكرين', '2.5%', '2,000', 'اللقاءات والضيافة والتكريم'),
        ('القياس والاحتياطي', '3.75%', '3,000', 'الأدوات والتحليل والطوارئ'),
        ('جوائز الأطفال', '5%', '4,000', 'جوائز ودروع وهدايا'),
        ('الحفل الختامي', '7.5%', '6,000', 'التنظيم والشهادات والتكريم'),
        ('الإجمالي', '100%', '80,000', 'جميع تكاليف التنفيذ المباشرة'),
    ]
    table(doc, ['البند', 'النسبة', 'القيمة', 'يشمل'], rows, [2850, 1250, 1500, 3760], font=8.4)
    callout(doc, 'تركيز الإنفاق', 'تذهب 47.5% من الموازنة إلى المحتوى والحقائب والأدوات والكوادر البشرية.', fill='lavender', accent='purple')

    # 13 - Close.
    page_break(doc); page_title(doc, '13', 'الخاتمة', 'شراكة تبدأ بفكرة طفل')
    text(doc, 'يمول دعم برنامج «مبتكر وملهم» تدريب 80 طفلًا وطفلة على التفكير الإبداعي وحل المشكلات وبناء النماذج الأولية. وتقيس الجمعية التحسن، وتوثق المشروعات، وتقدم للجهة الداعمة تقريرًا فنيًا وماليًا.', 12, False, 'ink', before=18, after=16, line=1.35)
    callout(doc, 'طلب الشراكة', 'تمويل البرنامج بقيمة 80,000 ريال سعودي لتنفيذ المسارين التدريبيين والمعرض والحفل والقياس والتوثيق.', fill='lavender', accent='purple')
    metrics(doc, [('80', 'مستفيدًا'), ('90', 'ساعة تدريبية'), ('15+', 'نموذجًا أوليًا'), ('80,000', 'ريال سعودي')])
    text(doc, 'شراكتكم تمول فرصة تعلم وتطبيق للأطفال في جازان', 16, True, 'deep', before=34, after=8, align=WD_ALIGN_PARAGRAPH.CENTER)
    text(doc, 'جمعية ديم للطفولة | منطقة جازان', 11, True, 'purple', align=WD_ALIGN_PARAGRAPH.CENTER)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(28)
    pic = p.add_run().add_picture(str(LOGO), width=Inches(1.05)); pic._inline.docPr.set('descr', 'شعار جمعية ديم للطفولة')

    doc.core_properties.title = 'برنامج مبتكر وملهم - تصميم أفقي بخلفيات'
    doc.core_properties.subject = 'برنامج تطبيقي لتنمية الإبداع وحل المشكلات لدى الأطفال'
    doc.core_properties.author = 'جمعية ديم للطفولة'
    doc.save(OUT)
    print(OUT)


if __name__ == '__main__': build()
