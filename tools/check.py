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
# Every tested idea must sit on a teacher slide from a day before the assessment.
slides = {}
for deck in (1,2,3):
    text = (root/("private/canva/teacher-deck-%d.md"%deck)).read_text(encoding="utf-8")
    for page,day,body in re.findall(r"^## Page (\d+) · Day (\d+)[^\n]*\n(.*?)(?=^## |\Z)",text,re.M|re.S):
        slides[deck,int(page)] = int(day)," ".join(body.split())
assert [sum(k[0]==d for k in slides) for d in (1,2,3)] == [12,18,21]
test_day = {"Check 1":4,"Check 2":9,"Check 3":14,"Unit 1 exam":16,"Unit 1 retake":16}
retake = root/"private/assessments/unit-1-retake.json"
tested = dict(banks)
if retake.exists():
    extra = json.loads(retake.read_text(encoding="utf-8")); tested.update(extra)
    (items,) = extra.values()
    assert [i["teks"] for i in items] == [i["teks"] for i in banks["Unit 1 exam · The Social Lab"]]
    old = {i["stem"] for bank in banks.values() for i in bank}
    assert all(len(set(i["options"])) == 4 and i["key"] in i["options"] and i["stem"] not in old for i in items)
for name,items in tested.items():
    for n,i in enumerate(items,1):
        assert i.get("taught"), "%s question %d has no slide reference" % (name,n)
        for t in i["taught"]:
            day,body = slides[t["deck"],t["page"]]
            assert t["text"] in body, "%s question %d: text is not on deck %d page %d" % (name,n,t["deck"],t["page"])
            assert day < test_day[name.split(" · ")[0]], "%s question %d is taught too late" % (name,n)
print("Every tested idea is on an earlier slide for",sum(map(len,tested.values())),"questions")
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
