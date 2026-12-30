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
built = [u for u in (2,3,4,5) if (root/("private/lessons/unit-%d.json"%u)).exists()]
def lesson_days(u): return [n for n,d in enumerate(units[u-1]["days"],1) if not d["grade"]]
assert len(pages) == 77 + sum(3*len(lesson_days(u)) + 4 for u in built)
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
# Units 2 to 5 use the same rules. Deck number is unit number plus 2.
LEVELS = {10:[3,5,2],25:[6,13,6]}
for u in built:
    deck, days = u+2, units[u-1]["days"]
    lessons = read("private/lessons/unit-%d.json"%u)
    text = (root/("private/canva/teacher-deck-%d.md"%deck)).read_text(encoding="utf-8")
    slides = {int(p):(int(d)," ".join(b.split())) for p,d,b in re.findall(r"^## Page (\d+) · Day (\d+)[^\n]*\n(.*?)(?=^## |\Z)",text,re.M|re.S)}
    checks = [n for n,d in enumerate(days,1) if d["grade"]]
    assert [d["n"] for d in lessons] == list(range(1,len(days))) and [d["n"] for d in lessons if d.get("wu")] == checks[:3]
    page = 0
    for d in lessons:
        for k in range(1 if d.get("wu") else 4):
            page += 1; assert slides[page][0] == d["n"]
        if not d.get("wu"):
            assert d["t"] == days[d["n"]-1]["title"] and d["v"][3] in "AB"
            assert all(c[1] in slides[page-2][1] for c in d["c"]), "Unit %d day %d slide text changed" % (u,d["n"])
            assert all(c in teks for c in d["k"].split(" · ")) and d["ob"] and d["sx"]
    assert page == len(slides)
    main, extra = read("private/assessments/unit-%d.json"%u), read("private/assessments/unit-%d-retake.json"%u)
    assert [len(b) for b in main.values()] == [10,10,10,25] and [len(b) for b in extra.values()] == [25]
    assert [i["teks"] for i in list(main.values())[3]] == [i["teks"] for i in list(extra.values())[0]]
    every = [(n,b) for n,b in zip(checks+checks[3:],list(main.values())+list(extra.values()))]
    stems = [i["stem"] for _,b in every for i in b]; assert len(set(stems)) == len(stems)
    for limit,b in every:
        assert [sum(i["level"]==l for i in b) for l in ("foundational","application","analysis")] == LEVELS[len(b)]
        for i in b:
            assert len(set(i["options"])) == 4 and i["key"] in i["options"] and i["rationale"] and i["taught"], i["stem"]
            assert i["teks"] and all(c in teks for c in i["teks"]), i["stem"]
            for t in i["taught"]:
                day,body = slides[t["page"]]
                assert t["deck"] == deck and t["text"] in body and day < limit, i["stem"]
    tested.update(main); tested.update(extra)
    for kind,banks_ in (("",main),("-retake",extra)):
        with zipfile.ZipFile(root/("private/assessments/unit-%d%s-QTI.zip"%(u,kind))) as z:
            trees = [ET.fromstring(z.read(n)) for n in z.namelist() if n.endswith(".xml") and "meta" not in n and "manifest" not in n]
            assert {t.find(".//{*}assessment").get("title") for t in trees} == set(banks_)
            for t in trees:
                bank = banks_[t.find(".//{*}assessment").get("title")]
                for q,item in zip(bank,t.findall(".//{*}item")):
                    right = item.find(".//{*}varequal").text
                    label = next(l for l in item.findall(".//{*}response_label") if l.get("ident") == right)
                    assert label.find(".//{*}mattext").text == q["key"]
# Inspect both length extremes. Flag systematic cues across the bank, not a per-quiz quota.
pool = [i for batch in tested.values() for i in batch]
assert len(pool) == 400 and len(tested) == 25
for batch in tested.values():
    assert [sum(i["level"] == l for i in batch) for l in ("foundational","application","analysis")] == LEVELS[len(batch)]
for f in (max,min):
    def unique(i):
        lengths = list(map(len,i["options"]))
        return lengths.count(f(lengths)) == 1
    eligible = [i for i in pool if unique(i)]
    hits = sum(len(i["key"]) == f(map(len,i["options"])) for i in eligible)
    print(f.__name__, "unique length keyed", hits, "of", len(eligible))
    if abs(hits - 0.25*len(eligible)) > 4*(len(eligible)*0.1875)**0.5:
        print("REVIEW possible answer-length cue across course")
assert not any("19A" in i["teks"] for i in pool)
print("Every tested idea is on an earlier slide for",sum(map(len,tested.values())),"questions")
print("Verified 91 slots, 20 grade plans, %d page sources and units %s" % (len(pages),", ".join(map(str,[1]+built))))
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
                        if "Full_Course" in f.name:
                            q=tested[tree.find(".//{*}assessment").get("title")][items.index(item)]
                            texts={a.get("ident"):a.find(".//{*}mattext").text for a in labels}
                            assert list(texts.values()) == q["options"] and texts[key[0].text] == q["key"], q["stem"]
                            assert item.get("title") == "Question %d" % (items.index(item)+1)
                        if "TEKS" in f.name:
                            q=tested[tree.find(".//{*}assessment").get("title")][items.index(item)]
                            assert item.get("title").startswith("TEKS "+", ".join(q["teks"])+" ·")
                        assert len(labels)==4 and len(key)==1 and key[0].text in [a.get("ident") for a in labels]
            if n in pages:
                body=z.read(n).decode()
                if "Full_Course" in f.name or ("Only" in f.name and re.search(r"lab-day|unit-1",n)):
                    assert body == pages[n], n
                for path in re.findall(r'\$IMS-CC-FILEBASE\$/([^"]+)',body):
                    assert "web_resources/"+path in z.namelist()
        full = "Full_Course" in f.name
        assert sorted(count) == ([10]*15+[25]*10 if full else [10,10,10,25])
        assert {n for n in pages if full or not re.search(r"/u\d-day-",n)} <= set(z.namelist())
        print(f.name,"passed local archive and answer structure checks")
