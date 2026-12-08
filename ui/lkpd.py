"""Generator LKPD Struktur Daun dalam format teks dan Microsoft Word (.docx)."""
import io
import zipfile
from xml.sax.saxutils import escape

LKPD_TEXT = """LKPD - STRUKTUR DAUN (IPAS Kelas IV)
Nama: ..............  Kelas: ......  Tanggal: ..........

A. Amati daun aslinya
1. Bentuk daun   : ...........................
2. Tepi daun     : [ ] rata  [ ] bergerigi  [ ] berlekuk
3. Tulang daun   : [ ] menyirip  [ ] menjari  [ ] sejajar

B. Bandingkan dengan DaunCerdas
4. Apakah petunjuk komputer sama dengan pengamatanmu?  [ ] sama  [ ] beda
5. Jika beda, menurutmu siapa yang benar? Apa buktinya? ..........................

C. Bandingkan dua daun
6. Ciri apa yang membuat kedua daun berbeda? ..........................
7. Bukti mana yang mendukung pengelompokanmu? ..........................

D. Refleksi
8. Ciri yang paling mudah diamati: ..........   yang paling sulit: ..........
"""

_CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>"""

_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

_DOC_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"/>"""


def _para(text: str, bold: bool = False, size_half_pt: int = 22, space_after: int = 120, center: bool = False) -> str:
    align = '<w:jc w:val="center"/>' if center else ""
    b_xml = "<w:b/>" if bold else ""
    return (
        "<w:p>"
        f"<w:pPr>{align}<w:spacing w:after=\"{space_after}\"/></w:pPr>"
        "<w:r>"
        f"<w:rPr><w:rFonts w:ascii=\"Calibri\" w:hAnsi=\"Calibri\"/>{b_xml}<w:sz w:val=\"{size_half_pt}\"/><w:szCs w:val=\"{size_half_pt}\"/></w:rPr>"
        f"<w:t xml:space=\"preserve\">{escape(text)}</w:t>"
        "</w:r>"
        "</w:p>"
    )


def build_lkpd_docx() -> bytes:
    """Bangun berkas Microsoft Word (.docx) LKPD Struktur Daun tanpa dependensi eksternal."""
    paragraphs = [
        _para("LKPD - STRUKTUR DAUN (IPAS KELAS IV)", bold=True, size_half_pt=32, space_after=80, center=True),
        _para("Fase B · Bab: Tumbuhan Sumber Kehidupan · Media: DaunCerdas", size_half_pt=20, space_after=220, center=True),
        _para("Nama   : ............................................   Kelas : ..............   Tanggal : ....................", size_half_pt=22, space_after=240),
        _para("A. Amati daun aslinya", bold=True, size_half_pt=24, space_after=100),
        _para("1. Bentuk daun   : ........................................................................", space_after=100),
        _para("2. Tepi daun     : ☐ rata    ☐ bergerigi    ☐ berlekuk", space_after=100),
        _para("3. Tulang daun   : ☐ menyirip    ☐ menjari    ☐ sejajar", space_after=200),
        _para("B. Bandingkan dengan DaunCerdas", bold=True, size_half_pt=24, space_after=100),
        _para("4. Apakah petunjuk komputer sama dengan pengamatanmu?   ☐ sama    ☐ beda", space_after=100),
        _para("5. Jika beda, menurutmu siapa yang benar? Apa buktinya?", space_after=80),
        _para("    ....................................................................................................", space_after=200),
        _para("C. Bandingkan dua daun", bold=True, size_half_pt=24, space_after=100),
        _para("6. Ciri apa yang membuat kedua daun berbeda?", space_after=80),
        _para("    ....................................................................................................", space_after=100),
        _para("7. Bukti mana yang mendukung pengelompokanmu?", space_after=80),
        _para("    ....................................................................................................", space_after=200),
        _para("D. Refleksi", bold=True, size_half_pt=24, space_after=100),
        _para("8. Ciri yang paling mudah diamati : ......................................................", space_after=100),
        _para("    Ciri yang paling sulit diamati : ......................................................", space_after=120),
    ]

    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{''.join(paragraphs)}"
        '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/></w:sectPr>'
        "</w:body></w:document>"
    )

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", _CONTENT_TYPES)
        zf.writestr("_rels/.rels", _RELS)
        zf.writestr("word/_rels/document.xml.rels", _DOC_RELS)
        zf.writestr("word/document.xml", document_xml)
    return buf.getvalue()
