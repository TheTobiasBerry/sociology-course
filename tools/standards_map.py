#!/usr/bin/env python3
"""List where each of the 73 standards is taught and how many questions use it."""
import json, pathlib, collections
root = pathlib.Path(__file__).resolve().parents[1]
read = lambda p: json.loads((root/p).read_text())
teks = read("course/teks.json")["expectations"]
days = collections.defaultdict(list)
for x in read("unit-1/canva-interactions.json"):
    for c in x["teks"]: days[c].append("U1 D%d"%x["day"])
for u in range(2,6):
    d = read("private/lessons/unit-%d.json"%u)
    for x in d if isinstance(d,list) else d.get("days") or d.get("lessons"):
        for c in filter(None,(x.get("k") or "").split(" · ")): days[c].append("U%d D%d"%(u,x["n"]))
banks = dict(read("private/assessments/items.json"))
for u in range(1,6):
    if u > 1: banks.update(read("private/assessments/unit-%d.json"%u))
    banks.update(read("private/assessments/unit-%d-retake.json"%u))
use = collections.defaultdict(collections.Counter)
for name,items in banks.items():
    kind = "Retakes" if "retake" in name.lower() else "Exams" if "exam" in name.lower() else "Checks"
    for i in items:
        for c in i["teks"]: use[c][kind] += 1
NOTE = {"20B":"Every typed exit response","20A":"Every lesson","2B":"U1 D3","20C":None}
total = sum(map(len,banks.values()))
tested = sum(bool(use[c]) for c in teks)
out = ["# Standards across the course","",
 "Source: 19 TAC §113.46(c). %d questions. A question can carry more than one code. No answers appear here."%total,"",
 "%d of %d standards have at least one question. The others are taught or practiced but not tested. Most of them ask students to write, present, debate or negotiate, which multiple choice cannot measure."%(tested,len(teks)),"",
 "Unit 1 research ethics and survey questions use the closest available code. The state list has no exact expectation for them.","",
 "| TEKS | Expectation | Lessons | Checks | Exams | Retakes |","|---|---|---|---:|---:|---:|"]
for c,t in teks.items():
    where = ", ".join(days[c]) or NOTE.get(c) or ""
    if c in ("20A","20B"): where = NOTE[c]
    assert where, c
    out.append("| %s | %s | %s | %d | %d | %d |"%(c,t,where,use[c]["Checks"],use[c]["Exams"],use[c]["Retakes"]))
(root/"private/assessments/course-standards-map.md").write_text("\n".join(out)+"\n")
print(tested,"of",len(teks),"standards have questions. Untested:",", ".join(c for c in teks if not use[c]))
