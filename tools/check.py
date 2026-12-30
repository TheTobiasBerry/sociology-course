"""Run from the project root with Python 3. Standard library only."""
import json, zipfile, re
from pathlib import Path
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((root / name).read_text(encoding="utf-8"))

units = read("course/semester.json")
assert [len(u["days"]) for u in units] == [16,16,20,21,18]
assert all(sum(d["grade"] for d in u["days"]) == 4 for u in units)
pages = read("course/pages.json")
assert len(pages) == 77
for body in pages.values():
    assert not re.search(r'<(?:iframe|script)|(?:src|href)="https?://',body,re.I)
    for slug in re.findall(r'\$WIKI_REFERENCE\$/pages/([^"]+)',body):
        assert "wiki_content/"+slug+".html" in pages
cases = read("unit-1/canva-interactions.json")
assert [c["day"] for c in cases] == [1,2,3,5,6,7,8,10,11,12,13,15]
for case in cases:
    assert len(case["choices"]) == 2 and case["correct"] in ("A","B")
    assert case["question"] in pages["wiki_content/lab-day-%02d.html" % case["day"]]
teks = read("course/teks.json")["expectations"]
banks = read("private/assessments/items.json")
assert len(teks) == 73 and sum(map(len,banks.values())) == 55
for tagged in cases + [i for bank in banks.values() for i in bank]:
    assert tagged.get("teks") and all(c in teks for c in tagged["teks"]), "Missing or invalid TEKS tag"
print("Verified 91 slots, 20 grade plans, 77 page sources and 12 Canva prompts")
for f in sorted((root/"private/canvas").glob("*.imscc")):
    with zipfile.ZipFile(f) as z:
        assert not z.testzip()
        manifest=ET.fromstring(z.read("imsmanifest.xml"))
        assert {a.get("href") for a in manifest.findall(".//{*}file")} == set(z.namelist())-{"imsmanifest.xml"}
        count=[]
        for n in z.namelist():
            if n.endswith((".xml",".qti")):
                tree=ET.fromstring(z.read(n))
                if n.endswith("assessment_qti.xml"):
                    items=tree.findall(".//{*}item")
                    count.append(len(items))
                    for item in items:
                        labels=item.findall(".//{*}response_label")
                        key=item.findall(".//{*}varequal")
                        if "TEKS" in f.name:
                            q=banks[tree.find(".//{*}assessment").get("title")][items.index(item)]
                            assert item.get("title").startswith("TEKS "+", ".join(q["teks"])+" ·")
                        assert len(labels)==4 and len(key)==1 and key[0].text in [a.get("ident") for a in labels]
            if n in pages:
                body=z.read(n).decode()
                if "Only" in f.name:
                    assert body == pages[n]
                for path in re.findall(r'\$IMS-CC-FILEBASE\$/([^"]+)',body):
                    assert "web_resources/"+path in z.namelist()
        assert sorted(count)==[10,10,10,25] and set(pages)<=set(z.namelist())
        print(f.name,"passed local archive and answer structure checks")
