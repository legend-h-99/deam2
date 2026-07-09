from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path('/Users/hossam/Documents/موقع ديم مشابه أجيال')
OUT = ROOT / 'output' / 'docs' / 'دليل تصميم وصياغة المستندات.docx'
LOGO = ROOT / 'public' / 'deem-logo.png'

COLORS = {
    'deep': '0F6072',
    'teal': '71C2D0',
    'green': '86C440',
    'purple': '9D8CC7',
    'yellow': 'F2D64B',
    'ink': '263238',
    'muted': '66777D',
    'line': 'D9E4E5',
    'pale': 'F2F7F6',
    'white': 'FFFFFF',
}


def rgb(hex_value):
    return RGBColor.from_string(hex_value)


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tc_pr.append(shd)
    shd.set(qn('w:fill'), fill)


def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in('w:tcMar')
    if tc_mar is None:
        tc_mar = OxmlElement('w:tcMar')
        tc_pr.append(tc_mar)
    for side, value in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tc_mar.find(qn(f'w:{side}'))
        if node is None:
            node = OxmlElement(f'w:{side}')
            tc_mar.append(node)
        node.set(qn('w:w'), str(value))
        node.set(qn('w:type'), 'dxa')


def set_table_geometry(table, widths_dxa, indent=120):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn('w:tblW'))
    if tbl_w is None:
        tbl_w = OxmlElement('w:tblW')
        tbl_pr.append(tbl_w)
    tbl_w.set(qn('w:w'), str(sum(widths_dxa)))
    tbl_w.set(qn('w:type'), 'dxa')
    tbl_ind = tbl_pr.find(qn('w:tblInd'))
    if tbl_ind is None:
        tbl_ind = OxmlElement('w:tblInd')
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn('w:w'), str(indent))
    tbl_ind.set(qn('w:type'), 'dxa')
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths_dxa:
        col = OxmlElement('w:gridCol')
        col.set(qn('w:w'), str(width))
        grid.append(col)
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            tc_w = cell._tc.get_or_add_tcPr().find(qn('w:tcW'))
            if tc_w is None:
                tc_w = OxmlElement('w:tcW')
                cell._tc.get_or_add_tcPr().append(tc_w)
            tc_w.set(qn('w:w'), str(widths_dxa[i]))
            tc_w.set(qn('w:type'), 'dxa')
            set_cell_margins(cell)


def set_run(run, size=11, bold=False, color='ink', font='Arial'):
    run.font.name = font
    run._element.get_or_add_rPr().rFonts.set(qn('w:ascii'), font)
    run._element.get_or_add_rPr().rFonts.set(qn('w:hAnsi'), font)
    run._element.get_or_add_rPr().rFonts.set(qn('w:cs'), font)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = rgb(COLORS.get(color, color))
    run._element.get_or_add_rPr().set(qn('w:rtl'), '1')


def set_para_rtl(p, align=WD_ALIGN_PARAGRAPH.RIGHT):
    p.alignment = align
    p_pr = p._p.get_or_add_pPr()
    bidi = p_pr.find(qn('w:bidi'))
    if bidi is None:
        bidi = OxmlElement('w:bidi')
        p_pr.append(bidi)
    bidi.set(qn('w:val'), '1')


def style_para(p, before=0, after=6, line=1.25, keep=False):
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    p.paragraph_format.keep_with_next = keep
    set_para_rtl(p)


def add_text(doc, text, size=11, bold=False, color='ink', before=0, after=6,
             align=WD_ALIGN_PARAGRAPH.RIGHT, keep=False):
    p = doc.add_paragraph()
    style_para(p, before, after, 1.25, keep)
    set_para_rtl(p, align)
    set_run(p.add_run(text), size, bold, color)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph(style=f'Heading {level}')
    set_para_rtl(p)
    if level == 1:
        size, color, before, after = 16, 'deep', 18, 10
    elif level == 2:
        size, color, before, after = 13, 'deep', 14, 7
    else:
        size, color, before, after = 12, 'ink', 10, 5
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = True
    set_run(p.add_run(text), size, True, color)
    return p


def add_bullet(doc, text, color='ink'):
    p = doc.add_paragraph(style='List Bullet')
    set_para_rtl(p)
    p.paragraph_format.left_indent = Inches(0)
    p.paragraph_format.right_indent = Inches(0.375)
    p.paragraph_format.first_line_indent = Inches(-0.188)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.25
    set_run(p.add_run(text), 10.5, False, color)
    return p


def add_check(doc, text):
    p = doc.add_paragraph()
    set_para_rtl(p)
    p.paragraph_format.right_indent = Inches(0.18)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.25
    set_run(p.add_run('□  ' + text), 10.5, False, 'ink')
    return p


def add_callout(doc, label, text, fill='pale', accent='teal'):
    table = doc.add_table(rows=1, cols=1)
    set_table_geometry(table, [9360])
    cell = table.cell(0, 0)
    set_cell_shading(cell, COLORS[fill])
    p = cell.paragraphs[0]
    set_para_rtl(p)
    p.paragraph_format.space_after = Pt(0)
    set_run(p.add_run(label + '  '), 10.5, True, accent)
    set_run(p.add_run(text), 10.5, False, 'ink')
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_page_break(doc):
    doc.add_page_break()


def add_table(doc, headers, rows, widths, header_fill='deep'):
    table = doc.add_table(rows=1, cols=len(headers))
    set_table_geometry(table, widths)
    table.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        set_cell_shading(cell, COLORS[header_fill])
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = cell.paragraphs[0]
        set_para_rtl(p, WD_ALIGN_PARAGRAPH.CENTER)
        set_run(p.add_run(header), 9.5, True, 'white')
    for row_index, row in enumerate(rows):
        cells = table.add_row().cells
        for i, value in enumerate(row):
            if row_index % 2:
                set_cell_shading(cells[i], 'F7FAFA')
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cells[i].paragraphs[0]
            set_para_rtl(p)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            set_run(p.add_run(value), 9.2, False, 'ink')
    set_table_geometry(table, widths)
    return table


def add_color_strip(doc):
    table = doc.add_table(rows=1, cols=5)
    set_table_geometry(table, [1872] * 5, indent=120)
    labels = ['بترولي', 'سماوي', 'أخضر', 'بنفسجي', 'أصفر']
    for cell, key, label in zip(table.rows[0].cells, ['deep', 'teal', 'green', 'purple', 'yellow'], labels):
        set_cell_shading(cell, COLORS[key])
        p = cell.paragraphs[0]
        set_para_rtl(p, WD_ALIGN_PARAGRAPH.CENTER)
        p.paragraph_format.space_after = Pt(0)
        set_run(p.add_run(label), 8.5, True, 'white' if key != 'yellow' else 'ink')


def configure_styles(doc):
    styles = doc.styles
    normal = styles['Normal']
    normal.font.name = 'Arial'
    normal.font.size = Pt(11)
    normal.font.color.rgb = rgb(COLORS['ink'])
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.25
    for name in ['Title', 'Subtitle', 'Heading 1', 'Heading 2', 'Heading 3', 'List Bullet']:
        st = styles[name]
        st.font.name = 'Arial'
        st._element.rPr.rFonts.set(qn('w:ascii'), 'Arial')
        st._element.rPr.rFonts.set(qn('w:hAnsi'), 'Arial')
        st._element.rPr.rFonts.set(qn('w:cs'), 'Arial')


def add_page_number(paragraph):
    set_para_rtl(paragraph, WD_ALIGN_PARAGRAPH.CENTER)
    run = paragraph.add_run()
    fld_begin = OxmlElement('w:fldChar')
    fld_begin.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = 'PAGE'
    fld_end = OxmlElement('w:fldChar')
    fld_end.set(qn('w:fldCharType'), 'end')
    run._r.extend([fld_begin, instr, fld_end])
    set_run(run, 9, False, 'muted')


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    configure_styles(doc)
    sec = doc.sections[0]
    sec.page_width = Inches(8.5)
    sec.page_height = Inches(11)
    sec.top_margin = Inches(1)
    sec.bottom_margin = Inches(1)
    sec.left_margin = Inches(1)
    sec.right_margin = Inches(1)
    sec.header_distance = Inches(0.492)
    sec.footer_distance = Inches(0.492)

    hp = sec.header.paragraphs[0]
    set_para_rtl(hp)
    set_run(hp.add_run('دليل تصميم وصياغة المستندات'), 8.5, True, 'muted')
    add_page_number(sec.footer.paragraphs[0])

    # Cover: editorial_cover pattern.
    if LOGO.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(55)
        picture = p.add_run().add_picture(str(LOGO), width=Inches(1.15))
        doc_pr = picture._inline.docPr
        doc_pr.set('title', 'شعار جمعية ديم للطفولة')
        doc_pr.set('descr', 'شعار جمعية ديم للطفولة')
    add_text(doc, 'دليل مرجعي', 11, True, 'green', after=15, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_text(doc, 'تصميم وصياغة المستندات', 29, True, 'deep', after=8, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_text(doc, 'نظام موحد للعروض، المقترحات، التقارير والملفات التعريفية', 14, False, 'muted', after=26, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_color_strip(doc)
    add_text(doc, 'مبني على تحليل «مبتكر وملهم» و«المكتشف الرحال»', 10, False, 'muted', before=26, after=90, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_text(doc, 'جمعية ديم للطفولة | يونيو 2026', 10, True, 'deep', align=WD_ALIGN_PARAGRAPH.CENTER)

    add_page_break(doc)
    add_heading(doc, '1. الخلاصة التنفيذية', 1)
    add_callout(doc, 'التوجه المقترح', 'هوية هادئة تجمع المساحات البيضاء والتدرجات المرنة في «مبتكر وملهم» مع الانضباط الهيكلي والألوان المؤسسية في «المكتشف الرحال».')
    add_text(doc, 'يناسب الأسلوب الجديد ملفات الطفولة والبرامج المجتمعية؛ فهو يقدّم المعلومة بسرعة ويحافظ على الطابع المهني. يقتصر كل قسم على رسالة رئيسية، ويستخدم الجداول للمقارنة فقط، ويحوّل الخطوات والأرقام إلى عناصر بصرية قصيرة.', after=10)
    add_heading(doc, 'قراءة سريعة للمصدرين', 2)
    add_table(doc, ['المصدر', 'ما يستحق الاحتفاظ به', 'ما يحتاج معالجة'], [
        ('مبتكر وملهم', 'المساحات البيضاء، الأشكال المنحنية، الصور، الأيقونات، التدرج اللوني.', 'ضعف التباين في بعض الصفحات، تفاوت كثافة النص، وعدم اتساق بعض الأيقونات.'),
        ('المكتشف الرحال', 'تقسيم الفصول، أرقام الأقسام، الجداول، الأزرق البترولي والأخضر.', 'طول الملف، صغر النص، تكرار الجداول، وازدحام الرسوم المركبة.'),
    ], [1650, 3855, 3855])
    add_heading(doc, 'قرار التصميم', 2)
    add_bullet(doc, 'استخدم الأبيض أو الرمادي الدافئ خلفية أساسية، والأزرق البترولي للعناوين والفواصل.')
    add_bullet(doc, 'خصص الأخضر للنتائج والحالة الإيجابية، والسماوي للمعلومات، والبنفسجي للأفكار، والأصفر للتنبيه المحدود.')
    add_bullet(doc, 'افصل بين ملفات العرض السريع وملفات التشغيل التفصيلية؛ لا تحشر الوظيفتين في ملف واحد.')

    add_page_break(doc)
    add_heading(doc, '2. النظام البصري', 1)
    add_heading(doc, 'لوحة الألوان', 2)
    add_color_strip(doc)
    add_table(doc, ['اللون', 'القيمة', 'الاستخدام'], [
        ('أزرق بترولي', '#0F6072', 'العناوين، الفواصل، الأرقام المحورية.'),
        ('سماوي', '#71C2D0', 'المعلومات والروابط البصرية.'),
        ('أخضر', '#86C440', 'الأثر، الإنجاز، مؤشرات النجاح.'),
        ('بنفسجي', '#9D8CC7', 'الابتكار، الأفكار، المحاور المساندة.'),
        ('أصفر', '#F2D64B', 'التنبيه أو نقطة التركيز الواحدة.'),
    ], [1900, 1800, 5660])
    add_heading(doc, 'نسب الاستخدام', 2)
    add_bullet(doc, '70% خلفيات بيضاء أو فاتحة، 20% أزرق بترولي وسماوي، 10% ألوان إبراز.')
    add_bullet(doc, 'استخدم التدرج في الغلاف وفواصل الأقسام فقط. داخل الصفحات، اعتمد ألواناً مسطحة لرفع الوضوح.')
    add_heading(doc, 'الخطوط والتسلسل', 2)
    add_table(doc, ['العنصر', 'الحجم المقترح', 'المعالجة'], [
        ('عنوان الغلاف', 'نحو 30 نقطة', 'عريض، أزرق بترولي، سطران كحد أقصى.'),
        ('عنوان القسم', 'نحو 18 نقطة', 'عريض مع مساحة بيضاء واضحة.'),
        ('العنوان الفرعي', 'نحو 14 نقطة', 'عريض، لون واحد.'),
        ('النص', 'نحو 11 نقطة', 'Arial أو خط عربي واضح، تباعد 1.25.'),
        ('التعليقات والمصادر', 'نحو 9 نقاط', 'رمادي داكن، دون تزاحم.'),
    ], [2400, 2100, 4860])
    add_callout(doc, 'قاعدة التباين', 'لا تضع نصاً أبيض فوق السماوي أو الأصفر. استخدم النص الداكن فوق الألوان الفاتحة.')

    add_page_break(doc)
    add_heading(doc, '3. أسلوب الكتابة', 1)
    add_text(doc, 'اكتب للقارئ الذي يقرر أو ينفذ. قدّم النتيجة أولاً، ثم أضف ما يحتاجه لفهمها أو اعتمادها. احذف المقدمات العامة والتكرار والعبارات التي لا تغيّر القرار.', after=10)
    add_heading(doc, 'قواعد الصياغة', 2)
    add_bullet(doc, 'استخدم لغة عربية فصيحة مباشرة، بنبرة مهنية دافئة.')
    add_bullet(doc, 'اجعل كل فقرة بين أربعين وثمانين كلمة، وكل شريحة حول فكرة واحدة.')
    add_bullet(doc, 'ابدأ العناوين باسم واضح أو فعل عملي: «الفئة المستهدفة»، «قِس الأثر»، «اعتمد الخطة».')
    add_bullet(doc, 'وحّد المصطلحات والأرقام؛ اختر «طفل وطفلة» أو «مشارك ومشاركة» والتزم بهما.')
    add_bullet(doc, 'استخدم الأرقام والمؤشرات عند توفر مصدر. لا تستبدل الدليل بعبارات مثل «أثر كبير» أو «نتائج مميزة».')
    add_heading(doc, 'نموذج الاختصار', 2)
    add_table(doc, ['قبل', 'بعد'], [
        ('يهدف البرنامج إلى العمل على تنمية مجموعة من المهارات المختلفة لدى الأطفال من خلال عدد من الأنشطة المتنوعة.', 'ينمّي البرنامج مهارات الإبداع وحل المشكلات عبر أنشطة تطبيقية.'),
        ('سيتم تنفيذ البرنامج على مدار خمسة عشر يوماً تدريبياً، حيث يتلقى المشاركون مجموعة من الجلسات.', 'يتدرب المشاركون 15 يوماً ضمن مسار تطبيقي من خمس مراحل.'),
        ('تسعى الجمعية من خلال هذا المشروع إلى الإسهام في تحقيق أثر إيجابي ومستدام.', 'تقيس الجمعية التحسن قبل التدريب وبعده، وتوثق النماذج والرضا في تقرير ختامي.'),
    ], [4680, 4680])
    add_callout(doc, 'اختبار الحذف', 'إذا حذفت جملة ولم يتغير المعنى أو القرار، اتركها محذوفة.', fill='pale', accent='green')

    add_page_break(doc)
    add_heading(doc, '4. الهيكل المرن للمستندات', 1)
    add_heading(doc, 'مقترح أو ملف دعم', 2)
    add_table(doc, ['القسم', 'وظيفته'], [
        ('الغلاف والملخص', 'اسم المشروع، الجهة، المبلغ، وأهم أربعة أرقام.'),
        ('الاحتياج والحل', 'فجوة محددة، الفئة، وطريقة المعالجة.'),
        ('نموذج التنفيذ', 'المراحل، المدة، الفريق، ومكان التنفيذ.'),
        ('الأثر والقياس', 'المخرجات، المؤشرات، وأدوات التحقق.'),
        ('الشراكة والموازنة', 'قيمة الدعم، حقوق الجهة، وتوزيع التكلفة.'),
        ('الخاتمة', 'طلب واضح وبيانات التواصل.'),
    ], [2600, 6760])
    add_heading(doc, 'تقرير تنفيذي', 2)
    add_bullet(doc, 'ملخص النتائج، نطاق التنفيذ، مؤشرات الأداء، أبرز القصص، التحديات، التوصيات، الملحق المالي.')
    add_heading(doc, 'عرض تقديمي مختصر', 2)
    add_bullet(doc, '10 شرائح: الغلاف، القرار، الاحتياج، الحل، الرحلة، الفئة، القياس، الجاهزية، الموازنة، طلب الشراكة.')
    add_heading(doc, 'قاعدة توزيع المعلومات', 2)
    add_table(doc, ['نوع المعلومة', 'القالب الأنسب'], [
        ('شرح أو خلفية', 'فقرة قصيرة تحت عنوان مباشر.'),
        ('تسلسل زمني', 'خط زمني من 3 إلى 5 مراحل.'),
        ('مقارنة خيارات', 'جدول محدود الأعمدة.'),
        ('رقم أو مؤشر', 'بطاقة رقمية مع وصف ومصدر.'),
        ('مخاطر أو متطلبات', 'قائمة تحقق أو مصفوفة مختصرة.'),
    ], [3100, 6260])

    add_page_break(doc)
    add_heading(doc, '5. الإنفوجرافيك والرسوم', 1)
    add_text(doc, 'استخدم الرسم عندما يختصر علاقة أو تسلسلاً أو مقارنة. إذا احتاج القارئ إلى فقرة ليفهم الرسم، بسّط الرسم أو استبدله بنص.', after=10)
    add_heading(doc, 'قواعد البناء', 2)
    add_bullet(doc, 'رسالة واحدة لكل رسم، مع عنوان يذكر النتيجة لا اسم الشكل.')
    add_bullet(doc, 'استخدم ثلاثاً إلى خمس مراحل، وأيقونة واحدة لكل مرحلة، وتسميات مباشرة بجانب العناصر.')
    add_bullet(doc, 'اعتمد نمط أيقونات واحداً: خطي أو ممتلئ. تجنب الرموز التعبيرية والصور مختلفة الأسلوب.')
    add_bullet(doc, 'رتب المسار العربي من اليمين إلى اليسار، وثبت نقطة البداية والنهاية بصرياً.')
    add_bullet(doc, 'اكتب القيمة ووحدتها ومصدرها. لا تستخدم رسماً ثلاثي الأبعاد أو زخرفة لا تحمل معلومة.')
    add_heading(doc, 'اختيار الرسم', 2)
    add_table(doc, ['الهدف', 'الرسم المناسب', 'تجنّب'], [
        ('عرض مراحل', 'خط زمني أو أسهم متتابعة.', 'دوائر كثيرة وروابط متقاطعة.'),
        ('عرض نسب', 'شريط أفقي أو دونات واحدة.', 'عدة دوائر صغيرة بلا مقارنة.'),
        ('عرض بنود مالية', 'أشرطة مرتبة تنازلياً.', 'مخطط دائري بأكثر من خمس فئات.'),
        ('عرض أثر', 'رقم رئيسي مع خط أساس ومستهدف.', 'رقم منفصل بلا سياق.'),
    ], [2400, 3480, 3480])
    add_callout(doc, 'الحد البصري', 'لا تجمع جدولاً ورسمًا وكتلة نصية طويلة في الصفحة نفسها. اختر العنصر الذي يخدم قرار القارئ.')

    add_page_break(doc)
    add_heading(doc, '6. تطبيق الدليل على الملفات الأخرى', 1)
    add_heading(doc, 'خطوات التحديث', 2)
    add_table(doc, ['الخطوة', 'الإجراء', 'مخرج المراجعة'], [
        ('1', 'حدّد القارئ والقرار المطلوب.', 'هدف واضح في جملة واحدة.'),
        ('2', 'استخرج الرسائل والأرقام الموثقة.', 'قائمة حقائق قصيرة.'),
        ('3', 'احذف التكرار والمقدمات العامة.', 'نص أقصر بثلث إلى نصف الحجم.'),
        ('4', 'اختر قالباً لكل معلومة.', 'فقرات، خطوات، أرقام أو جدول.'),
        ('5', 'طبّق الألوان والخطوط والهوامش.', 'اتساق بصري كامل.'),
        ('6', 'راجع العرض والطباعة والهاتف.', 'لا قصّ، لا تداخل، ولا نص صغير.'),
    ], [1000, 4480, 3880])
    add_heading(doc, 'ملاحظات على ملفات «مبتكر وملهم» الحالية', 2)
    add_bullet(doc, 'احتفظ بمسار الخمس مراحل والأرقام الأساسية؛ فهي أسرع عناصر الملف فهماً.')
    add_bullet(doc, 'ادمج الصفحات المتشابهة حول الاحتياج والهدف، واختصر الشرح إلى نتائج ومؤشرات.')
    add_bullet(doc, 'وحّد المصطلحات: «برنامج» في كامل الملف، و«نموذج أولي» للمخرج التطبيقي.')
    add_bullet(doc, 'استخدم الموازنة في جدول داخل المقترح، وفي العرض أظهر أكبر البنود والمبلغ الكلي فقط.')
    add_heading(doc, 'قائمة الفحص النهائية', 2)
    checks = [
        'يظهر هدف الملف خلال أول صفحة أو شريحتين.',
        'يحمل كل قسم رسالة واحدة وعنواناً مباشراً.',
        'تتطابق الأرقام بين النص والجداول والرسوم.',
        'تستخدم الألوان وفق وظائف ثابتة.',
        'تستخدم الأيقونات من عائلة بصرية واحدة.',
        'لا توجد فقرة طويلة أو جدول يستخدم لتغليف نص عادي.',
        'تظهر المصادر والوحدات بجوار الأرقام.',
        'يُقرأ الملف بوضوح عند عرضه وطباعته.',
    ]
    for item in checks:
        add_check(doc, item)

    add_page_break(doc)
    add_heading(doc, '7. مرجع سريع', 1)
    add_callout(doc, 'القاعدة الأساسية', 'اجعل التصميم يخدم المعلومة، واجعل المعلومة تخدم قرار القارئ.', fill='pale', accent='green')
    add_table(doc, ['العنصر', 'المعيار المختصر'], [
        ('الخلفية', 'بيضاء أو فاتحة في معظم الصفحات.'),
        ('العنوان', 'مباشر، قصير، ومستوى واحد من المعنى.'),
        ('الفقرة', 'أربعون إلى ثمانين كلمة، فكرة واحدة.'),
        ('الشريحة', 'فكرة واحدة ونحو 40 كلمة كحد إرشادي.'),
        ('الإنفوجرافيك', 'ثلاثة إلى خمسة عناصر، تسميات مباشرة، نمط أيقونات واحد.'),
        ('الجدول', 'للمقارنة فقط، مع عناوين قصيرة وأعمدة محدودة.'),
        ('الرقم', 'قيمة + وحدة + سياق + مصدر.'),
        ('الخاتمة', 'طلب أو قرار أو خطوة تالية واضحة.'),
    ], [2700, 6660])
    add_text(doc, 'المصادر البصرية التي جرى تحليلها', 10, True, 'deep', before=18, after=6)
    add_bullet(doc, 'عرض مبادرة مبتكر وملهم - جمعية أجيال الوطن، 22 صفحة.')
    add_bullet(doc, 'مشروع المكتشف الرحال، 56 صفحة، يوليو 2025.')
    add_text(doc, 'انتهى الدليل', 11, True, 'muted', before=30, align=WD_ALIGN_PARAGRAPH.CENTER)

    doc.core_properties.title = 'دليل تصميم وصياغة المستندات'
    doc.core_properties.subject = 'دليل مرجعي للهوية البصرية والصياغة والإنفوجرافيك'
    doc.core_properties.author = 'جمعية ديم للطفولة'
    doc.save(OUT)
    print(OUT)


if __name__ == '__main__':
    build()
