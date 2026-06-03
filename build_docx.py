# -*- coding: utf-8 -*-
"""
"Qurilish kompaniyasi web saytini yaratish" mavzusidagi individual loyiha ishini
Word (.docx) formatida generatsiya qiluvchi skript.
Tashqi kutubxonasiz, faqat standart `zipfile` yordamida OOXML hujjat quriladi.
"""
import zipfile
import html as _html
import struct as _struct
import os as _os

# Hujjat tanasi (body) uchun XML bo'laklari shu ro'yxatga yig'iladi
PARTS = []
# Joylashtiriladigan rasmlar: (rid, fayl_yo'li)
IMAGES = []


def _png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    return _struct.unpack(">II", head[16:24])  # (width, height)


def image(path, width_in=6.1):
    """PNG rasmni hujjatga markazda inline tarzda joylashtiradi."""
    rid = "rImg%d" % (len(IMAGES) + 1)
    IMAGES.append((rid, path))
    w, h = _png_size(path)
    cx = int(width_in * 914400)
    cy = int(cx * h / w)
    pid = len(IMAGES) + 100
    name = _os.path.basename(path)
    drawing = (
        '<w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0" '
        'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">'
        '<wp:extent cx="%d" cy="%d"/>'
        '<wp:effectExtent l="0" t="0" r="0" b="0"/>'
        '<wp:docPr id="%d" name="%s"/>'
        '<wp:cNvGraphicFramePr><a:graphicFrameLocks '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/>'
        '</wp:cNvGraphicFramePr>'
        '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        '<pic:nvPicPr><pic:cNvPr id="%d" name="%s"/><pic:cNvPicPr/></pic:nvPicPr>'
        '<pic:blipFill><a:blip r:embed="%s"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        '<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="%d" cy="%d"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
        '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing>'
    ) % (cx, cy, pid, name, pid, name, rid, cx, cy)
    add_p(_ppr(jc="center", first_indent=0, after=60, before=120),
          "<w:r>%s</w:r>" % drawing)

# ----------------------------------------------------------------------------
# YORDAMCHI FUNKSIYALAR
# ----------------------------------------------------------------------------

def esc(s):
    return _html.escape(str(s), quote=False)


def _rpr(bold=False, italic=False, size=28, font="Times New Roman", color=None, caps=False, underline=False):
    x = "<w:rPr>"
    x += '<w:rFonts w:ascii="%s" w:hAnsi="%s" w:cs="%s"/>' % (font, font, font)
    if bold:
        x += "<w:b/>"
    if italic:
        x += "<w:i/>"
    if caps:
        x += "<w:caps/>"
    if underline:
        x += '<w:u w:val="single"/>'
    if color:
        x += '<w:color w:val="%s"/>' % color
    x += '<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (size, size)
    x += "</w:rPr>"
    return x


def run(text, **kw):
    return "<w:r>%s<w:t xml:space=\"preserve\">%s</w:t></w:r>" % (_rpr(**kw), esc(text))


def _ppr(jc="both", line=360, after=120, before=0, first_indent=567, left_indent=0,
         keepnext=False, hanging=0):
    x = "<w:pPr>"
    if keepnext:
        x += "<w:keepNext/>"
    # indentation
    ind = ""
    if first_indent:
        ind += ' w:firstLine="%d"' % first_indent
    if hanging:
        ind += ' w:hanging="%d"' % hanging
    if left_indent:
        ind += ' w:left="%d"' % left_indent
    if ind:
        x += "<w:ind%s/>" % ind
    x += '<w:spacing w:line="%d" w:lineRule="auto" w:after="%d" w:before="%d"/>' % (line, after, before)
    x += '<w:jc w:val="%s"/>' % jc
    x += "</w:pPr>"
    return x


def add_p(ppr_xml, runs_xml):
    PARTS.append("<w:p>%s%s</w:p>" % (ppr_xml, runs_xml))


# --- Yuqori darajadagi qulay funksiyalar ---

def body(text):
    """Oddiy matn abzasi: justify, birinchi qator chekinishi, 1.5 interval."""
    add_p(_ppr(jc="both", first_indent=567, after=120), run(text, size=28))


def center(text, bold=False, size=28, caps=False, italic=False, after=60, before=0):
    add_p(_ppr(jc="center", first_indent=0, after=after, before=before),
          run(text, bold=bold, size=size, caps=caps, italic=italic))


def right(text, bold=False, size=28, italic=False):
    add_p(_ppr(jc="right", first_indent=0, after=60), run(text, bold=bold, size=size, italic=italic))


def left(text, bold=False, size=28, italic=False, after=120, first_indent=0):
    add_p(_ppr(jc="left", first_indent=first_indent, after=after), run(text, bold=bold, size=size, italic=italic))


def h1(text):
    """Bob sarlavhasi: markazda, qalin, katta harf, oldidan bo'sh joy."""
    add_p(_ppr(jc="center", first_indent=0, after=200, before=200, keepnext=True),
          run(text, bold=True, size=30, caps=True))


def h2(text):
    """Bo'lim sarlavhasi: chapda, qalin."""
    add_p(_ppr(jc="left", first_indent=0, after=140, before=160, keepnext=True),
          run(text, bold=True, size=28))


def h3(text):
    """Kichik sarlavha: qalin."""
    add_p(_ppr(jc="left", first_indent=0, after=100, before=120, keepnext=True),
          run(text, bold=True, size=28))


def bullet(text):
    """Belgili ro'yxat elementi (• bilan)."""
    runs = run("\u2022\u00a0\u00a0", size=28) + run(text, size=28)
    add_p(_ppr(jc="both", first_indent=0, left_indent=567, hanging=283, after=60), runs)


def numbered(num, text):
    runs = run("%s\u00a0\u00a0" % num, size=28, bold=True) + run(text, size=28)
    add_p(_ppr(jc="both", first_indent=0, left_indent=567, hanging=340, after=60), runs)


def pagebreak():
    PARTS.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')


def spacer(n=1):
    for _ in range(n):
        add_p(_ppr(after=0, first_indent=0), run("", size=28))


def code_line(text):
    """Monospace kod qatori (Courier New, kichik, bir intervalli)."""
    add_p(_ppr(jc="left", first_indent=0, line=240, after=0, before=0),
          run(text, size=18, font="Courier New"))


def caption(text):
    """Rasm tagidagi izoh: markazda, kursiv, kichikroq."""
    add_p(_ppr(jc="center", first_indent=0, after=120, before=40),
          run(text, italic=True, size=24))


def img_box(label, height=2600):
    """Rasm uchun bo'sh ramka (placeholder) \u2014 talaba skrinshotni shu yerga qo'yadi.
    height \u2014 twips (taxminan; 2600 twips \u2248 4.6 sm)."""
    cell_ppr = ('<w:pPr><w:spacing w:line="240" w:lineRule="auto" w:before="0" w:after="0"/>'
                '<w:jc w:val="center"/><w:ind w:firstLine="0"/></w:pPr>')
    x = ('<w:tbl><w:tblPr><w:tblW w:w="8500" w:type="dxa"/><w:jc w:val="center"/>'
         '<w:tblBorders>'
         '<w:top w:val="single" w:sz="6" w:space="0" w:color="999999"/>'
         '<w:left w:val="single" w:sz="6" w:space="0" w:color="999999"/>'
         '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="999999"/>'
         '<w:right w:val="single" w:sz="6" w:space="0" w:color="999999"/>'
         '</w:tblBorders><w:tblLook w:val="04A0"/></w:tblPr>'
         '<w:tblGrid><w:gridCol w:w="8500"/></w:tblGrid>'
         '<w:tr><w:trPr><w:trHeight w:val="%d" w:hRule="atLeast"/></w:trPr>'
         '<w:tc><w:tcPr><w:tcW w:w="8500" w:type="dxa"/>'
         '<w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/>'
         '<w:vAlign w:val="center"/></w:tcPr>'
         '<w:p>%s%s</w:p></w:tc></w:tr></w:tbl>') % (
        height, cell_ppr, run(label, italic=True, size=22, color="808080"))
    PARTS.append(x)
    add_p(_ppr(after=40, first_indent=0), run("", size=12))


# --- Jadval ---

def table(rows, widths, header=True):
    """rows: list of list[str]; widths: list[int] (twips)."""
    total = sum(widths)
    x = '<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/>' % total
    x += '<w:jc w:val="center"/>'
    x += ('<w:tblBorders>'
          '<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
          '<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
          '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
          '<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
          '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
          '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
          '</w:tblBorders>')
    x += '<w:tblLook w:val="04A0"/></w:tblPr>'
    x += "<w:tblGrid>" + "".join('<w:gridCol w:w="%d"/>' % w for w in widths) + "</w:tblGrid>"
    for ri, row in enumerate(rows):
        x += "<w:tr>"
        for ci, cell in enumerate(row):
            is_head = header and ri == 0
            tcpr = '<w:tcPr><w:tcW w:w="%d" w:type="dxa"/><w:vAlign w:val="center"/>' % widths[ci]
            if is_head:
                tcpr += '<w:shd w:val="clear" w:color="auto" w:fill="D9E2F3"/>'
            tcpr += "</w:tcPr>"
            ppr = _ppr(jc="center" if is_head else "left", first_indent=0, line=240, after=20, before=20)
            r = run(cell, size=24, bold=is_head)
            x += "<w:tc>%s<w:p>%s%s</w:p></w:tc>" % (tcpr, ppr, r)
        x += "</w:tr>"
    x += "</w:tbl>"
    # jadvaldan keyin bo'sh abzas
    PARTS.append(x)
    add_p(_ppr(after=80, first_indent=0), run("", size=12))


def dotline(title, page):
    """Mundarija qatori: sarlavha .......... bet raqami (tab + leader)."""
    ppr = ('<w:pPr><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9300"/></w:tabs>'
           '<w:spacing w:line="360" w:lineRule="auto" w:after="60"/>'
           '<w:ind w:firstLine="0"/></w:pPr>')
    runs = run(title, size=28) + '<w:r><w:tab/></w:r>' + run(str(page), size=28)
    add_p_raw(ppr, runs)


def add_p_raw(ppr_xml, runs_xml):
    PARTS.append("<w:p>%s%s</w:p>" % (ppr_xml, runs_xml))


# ----------------------------------------------------------------------------
# HUJJATNI PAKETLASH (.docx = ZIP)
# ----------------------------------------------------------------------------

def build(filename):
    sectpr = (
        '<w:sectPr>'
        '<w:footerReference w:type="default" r:id="rIdFooter"/>'
        '<w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="1134" w:right="850" w:bottom="1134" w:left="1701" '
        'w:header="708" w:footer="708" w:gutter="0"/>'
        '<w:cols w:space="708"/><w:docGrid w:linePitch="360"/>'
        '</w:sectPr>'
    )
    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<w:body>' + "".join(PARTS) + sectpr + '</w:body></w:document>'
    )

    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Default Extension="png" ContentType="image/png"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
        '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
        '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
        '</Types>'
    )

    rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
        '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
        '</Relationships>'
    )

    doc_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
        '<Relationship Id="rIdFooter" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
        '<Relationship Id="rIdSettings" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>'
        + "".join(
            '<Relationship Id="%s" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/%s"/>'
            % (rid, _os.path.basename(p)) for rid, p in IMAGES)
        + '</Relationships>'
    )

    styles_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:docDefaults><w:rPrDefault><w:rPr>'
        '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
        '<w:sz w:val="28"/><w:szCs w:val="28"/><w:lang w:val="uz-Latn-UZ"/>'
        '</w:rPr></w:rPrDefault>'
        '<w:pPrDefault><w:pPr><w:spacing w:line="360" w:lineRule="auto"/></w:pPr></w:pPrDefault>'
        '</w:docDefaults>'
        '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/>'
        '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
        '<w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr></w:style>'
        '</w:styles>'
    )

    footer_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="24"/></w:rPr>'
        '<w:fldChar w:fldCharType="begin"/></w:r>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="24"/></w:rPr>'
        '<w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="24"/></w:rPr>'
        '<w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>'
    )

    settings_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:defaultTabStop w:val="708"/></w:settings>'
    )

    core_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        '<dc:title>Qurilish kompaniyasi web saytini yaratish</dc:title>'
        '<dc:creator>Talaba</dc:creator><cp:lastModifiedBy>Talaba</cp:lastModifiedBy></cp:coreProperties>'
    )

    app_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
        '<Application>Kiro DOCX Builder</Application></Properties>'
    )

    with zipfile.ZipFile(filename, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", document_xml)
        z.writestr("word/_rels/document.xml.rels", doc_rels)
        z.writestr("word/styles.xml", styles_xml)
        z.writestr("word/footer1.xml", footer_xml)
        z.writestr("word/settings.xml", settings_xml)
        z.writestr("docProps/core.xml", core_xml)
        z.writestr("docProps/app.xml", app_xml)
        for rid, p in IMAGES:
            with open(p, "rb") as imgf:
                z.writestr("word/media/" + _os.path.basename(p), imgf.read())
    print("Yaratildi:", filename, "(%d rasm bilan)" % len(IMAGES))


# ============================================================================
# HUJJAT KONTENTI build_content.py faylida (import qilinadi)
# ============================================================================
if __name__ == "__main__":
    import build_content  # noqa: F401  (PARTS ni to'ldiradi)
    build_content.fill()
    build("Juraboyev Komronbek Qurilish kompaniyasi web sayti.docx")
