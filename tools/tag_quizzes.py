"""Build TEKS-tagged Canvas files from private/assessments/items.json.

Each question must carry a "teks" list, primary standard first. The codes are
written into the Canvas question name, so they appear in the quiz editor.
Original release files are read and never changed. Standard library only.
"""
import io, json, re, zipfile
from pathlib import Path
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parents[1]
banks = json.loads((root/"private/assessments/items.json").read_text(encoding="utf-8"))
teks = json.loads((root/"course/teks.json").read_text(encoding="utf-8"))["expectations"]
FILES = [
    ("private/canvas/Sociology_Phase_3.imscc", "private/canvas/Sociology_Phase_3_TEKS.imscc"),
    ("private/canvas/Sociology_Canvas_Only.imscc", "private/canvas/Sociology_Canvas_Only_TEKS.imscc"),
    ("private/assessments/Social_Lab_QTI.zip", "private/assessments/Social_Lab_QTI_TEKS.zip"),
]

def question_name(item, number):
    return "TEKS %s · Question %d" % (", ".join(item["teks"]), number)

def tag(xml):
    """Return the quiz XML with a standards tag on every question name."""
    items = banks[re.search(r'<assessment [^>]*title="([^"]+)"', xml).group(1)]
    blocks = re.split(r'(?=<item )', xml)
    assert len(blocks) == len(items) + 1
    for n, item in enumerate(items, 1):
        assert item.get("teks") and all(c in teks for c in item["teks"]), item["stem"]
        assert escape(escape(item["stem"])) in blocks[n] or escape(item["stem"]) in blocks[n], item["stem"]
        blocks[n], hits = re.subn(r'(<item ident="[^"]+" title=")[^"]*', lambda m: m.group(1)+question_name(item, n), blocks[n], count=1)
        assert hits == 1
    return "".join(blocks)

def rebuild(data):
    out, tagged = io.BytesIO(), 0
    with zipfile.ZipFile(io.BytesIO(data)) as src, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
        for info in src.infolist():
            body = src.read(info)
            if info.filename.endswith("_QTI.zip"):
                body, n = rebuild(body); tagged += n
            elif info.filename.endswith((".xml", ".qti")) and b"<questestinterop" in body and b"<item " in body:
                body = tag(body.decode("utf-8")).encode("utf-8"); tagged += 1
            dst.writestr(info, body)
    return out.getvalue(), tagged

if __name__ == "__main__":
    for source, target in FILES:
        data, n = rebuild((root/source).read_bytes())
        (root/target).write_bytes(data)
        print(target, "·", n, "quiz files tagged")
    lines = ["# Unit 1 questions by standard", "",
             "Source: 19 TAC §113.46(c). The first code is the primary standard. No answers appear here.",
             "*Supporting* means the TEKS has no exact expectation for the topic, such as survey methods, so the closest skill is tagged.", ""]
    use = {}
    for name, items in banks.items():
        lines += ["## " + name, "", "| # | TEKS | Fit | Question |", "|---|---|---|---|"]
        for n, item in enumerate(items, 1):
            lines.append("| %d | %s | %s | %s |" % (n, ", ".join(item["teks"]), item["teks_fit"], item["stem"].replace("|", "/")))
            use[item["teks"][0]] = use.get(item["teks"][0], 0) + 1
        lines.append("")
    lines += ["## Questions per primary standard", "", "| TEKS | Questions | Expectation |", "|---|---|---|"]
    for code in teks:
        if code in use:
            lines.append("| %s | %d | %s |" % (code, use[code], teks[code]))
    (root/"private/assessments/standards-map.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
