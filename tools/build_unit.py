"""Build one unit's Canvas pages, printables, live guide and quiz files.

Usage: python3 tools/build_unit.py 2
Reads private/lessons/unit-N.json, course/semester.json and private/assessments/unit-N*.json.
Writes pages into course/pages.json, unit-N/ (student files) and private/ (keys and teacher plan).
PDF output needs Chromium with Playwright for Node. Everything else is standard library.
"""
import html, json, re, subprocess, sys, tempfile
from math import gcd
from pathlib import Path
from build_retake import uid, quiz_files, print_html

root = Path(__file__).resolve().parents[1]
e = html.escape
COLOR = {2: "#923913", 3: "#5c377c", 4: "#842332", 5: "#09593e"}
FONT = "'DejaVu Sans',Verdana,sans-serif"

def load(name): return json.loads((root/name).read_text(encoding="utf-8"))

PROPER = ["I", "Malthus", "Lake High", "Cove", "Alder", "Jordan"]
def sentence(t):
    parts = [x[:1].upper() + x[1:] for x in re.split(r"(?<=[?.!]) ", t.lower())]
    out = " ".join(parts)
    for w in PROPER: out = re.sub(r"\b%s\b" % w.lower(), w, out)
    return out

def mix(a):
    """Same scramble as the Canva slides, so paper and screen match."""
    n = len(a); s = next((q for q in (5,7,3,4,2,1) if q < max(n,2) and gcd(q,n) == 1), 1)
    return [a[(i*s+n//2) % n] for i in range(n)]

def page_numbers(lessons):
    """Map day to first deck page. Lessons take 4 pages. Warm-ups take 1."""
    out, p = {}, 1
    for d in lessons: out[d["n"]] = p; p += 1 if d.get("wu") else 4
    return out

def key_text(d):
    if d.get("b"): return "; ".join("%s: %s" % (b, ", ".join(c)) for b, c in d["b"])
    if d.get("m"): return "; ".join("%s = %s" % (c, t) for t, c in d["m"])
    if d.get("o"): return " ".join("%d. %s" % (i, s) for i, s in enumerate(d["o"], 1))
    return d.get("key", "Answers vary.")

# ---------- Canvas pages ----------
def wrap(title, slug, body):
    return ('<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8"/>\n<title>%s</title>\n<meta name="identifier" content="%s"/>\n'
            '<meta name="editing_roles" content="teachers"/>\n<meta name="workflow_state" content="active"/>\n</head>\n<body>\n'
            '<div style="font-family:Verdana,Arial,sans-serif;line-height:1.6;color:#10263a;font-size:16px;max-width:1060px;margin:auto">%s</div>\n</body>\n</html>') % (e(title), uid("page", slug), body)

def button(slug, text, color):
    return '<a href="$WIKI_REFERENCE$/pages/%s" style="display:inline-block;background-color:%s;color:white;padding:11px 16px;border-radius:5px;margin:4px 5px 4px 0;font-weight:bold;text-decoration:none">%s</a>' % (slug, color, e(text))

def bullets(items): return "<ul>%s</ul>" % "".join('<li style="margin:6px 0">%s</li>' % e(i) for i in items)

def activity_html(d):
    if d.get("b"):
        cards = mix([c for _, cs in d["b"] for c in cs])
        return "<p>Groups: <strong>%s</strong></p>%s" % (e(" · ".join(b for b, _ in d["b"])), bullets(cards))
    if d.get("m"):
        return "<p>Terms: <strong>%s</strong></p>%s" % (e(" · ".join(mix([t for t, _ in d["m"]]))), bullets([c for _, c in d["m"]]))
    if d.get("o"):
        n = len(d["o"]); return bullets([d["o"][(i+2) % n] for i in range(n)])
    rows = "".join("<tr>%s</tr>" % "".join('<%s style="border:1px solid #aaa;padding:8px;text-align:left">%s</%s>' % ("td" if j else 'th scope="col"', e(c), "td" if j else "th") for c in r) for j, r in enumerate(d.get("g", [])))
    return ('<table style="border-collapse:collapse">%s</table>' % rows if rows else "") + bullets(d["pr"])

def canvas_pages(u, unit, lessons, pages):
    color, home = COLOR[u], "unit-%d" % u
    label = '<p><strong>%s &#160; / &#160; DAY %%02d</strong></p>' % e(unit["title"].upper())
    by_day = {d["n"]: d for d in lessons}; links = ""
    for n, plan in enumerate(unit["days"], 1):
        slug = "u%d-day-%02d" % (u, n); d = by_day.get(n)
        if plan["grade"]:
            exam = "exam" in plan["title"].lower()
            name = quiz_title(u, plan)
            body = "<h2>%s</h2><p>%d multiple-choice questions. Every idea was on a slide.</p>" % (e(name), 25 if exam else 10)
            if d: body += "<h3>Warm-up</h3><p>%s %s</p>%s<h3>Talk it out</h3><p>%s</p>" % (e(d["ah"]), "Match each term to a case.", activity_html(d), e(d["tk"]))
            body += "<p>Open the assigned quiz in Modules when your teacher gives the signal. Check each response before you submit.</p>" + button(home, "Unit %d home" % u, color)
            title = "Day %d · Prepare for %s" % (n, name); pages["wiki_content/%s.html" % slug] = wrap(title, slug, body)
            links += button(slug, "%02d · %s" % (n, name), "#10263a"); continue
        ask, a, b, right = d["v"]
        terms = "".join('<p style="margin:8px 0"><strong>%s</strong><br/>%s</p>' % (e(c[0].capitalize() if c[0].isupper() and not re.search(r"SAPIR|MEAD|COOLEY|U\.S\.|UNITED|AMERICA|MALTHUS|SES|NCVS", c[0]) else c[0]), e(c[1])) for c in d["c"])
        body = (label % n + "<h2>%s</h2>" % e(d["t"]) + "<p>Work in your own Canva copy. Use this page to catch up or review.</p>"
                "<h3>Predict</h3><p>%s</p><h3>Investigate</h3>%s<p><strong>%s</strong></p><h3>Talk it out</h3><p>%s</p><h3>Try it · %s</h3><p>%s</p>%s" % (e(d["s"]), terms, e(d["r"]), e(d["tk"]), e(d["ah"]), e(d["ai"]), activity_html(d))
                + "<h3>%s</h3><p>Choose a response for feedback. This practice is ungraded.</p>" % e(ask)
                + button(slug+"-a", "A · "+a, color) + button(slug+"-b", "B · "+b, color)
                + "<h3>Before you go</h3><p>%s</p><p>%s</p>" % (e(d["x"]), button(home, "Unit %d home" % u, color)))
        title = "Day %d · %s" % (n, d["t"]); pages["wiki_content/%s.html" % slug] = wrap(title, slug, body)
        links += button(slug, "%02d · %s" % (n, d["t"]), color)
        for letter, text in (("A", a), ("B", b)):
            ok = letter == right
            body = (label % n + "<h2>%s</h2><h3>%s</h3><p>You chose %s · %s</p>" % (e(d["t"]), "That fits the evidence" if ok else "Take another look", letter, e(text))
                    + ("<p>%s</p><h3>Push back</h3><p>%s</p>" % (e(d["w"]), e(d["pu"])) if ok else "<p>%s</p><p>Clue: %s</p>" % (e(d["mis"]), e(d["r"])))
                    + button(slug, "Back to the lesson" if ok else "Try again", "#10263a") + button(home, "Unit %d home" % u, color))
            s2 = "%s-%s" % (slug, letter.lower()); pages["wiki_content/%s.html" % s2] = wrap("Unit %d Day %d · Response %s" % (u, n, letter), s2, body)
    name = "wiki_content/%s.html" % home
    block = '<!-- daily --><h2>Daily lessons</h2><p>Choose today’s activity. Dark blue marks an assessment day.</p>%s<!-- /daily -->' % links
    old = re.sub(r"<!-- daily -->.*?<!-- /daily -->", "", pages[name], flags=re.S)
    pages[name] = re.sub(r"(</div></div>)(<h2>)", lambda m: m.group(1)+block+m.group(2), old, count=1)
    assert block in pages[name]

def quiz_title(u, plan):
    return re.sub(r"^Daily (\d)", r"Unit %d Check \1" % u, plan["title"]).split(" · 6 foundational")[0] if not plan["title"].startswith("Unit") else plan["title"].split(" · ")[0]

# ---------- Printables ----------
def lines(n): return '<div class=ln></div>'*n

def student_html(u, unit, lessons):
    out = []
    for d in lessons:
        head = '<header><b>%s / DAY %02d</b><span>Name ______________________</span></header>' % (e(unit["title"].upper()), d["n"])
        if d.get("b"):
            names = [b for b, _ in d["b"]]; cards = mix([c for _, cs in d["b"] for c in cs])
            act = "<p>%s</p><p class=bank>%s</p><div class=two>%s</div>" % ("Write the letter of the group beside each card.", " &nbsp; ".join("<b>%s</b> %s" % ("ABCDEFGH"[i], e(x)) for i, x in enumerate(names)), "".join("<p>____ %s</p>" % e(c) for c in cards))
        elif d.get("m"):
            act = "<p>Write one term beside each case. Use every term once.</p><p class=bank>%s</p>%s" % (" &nbsp;·&nbsp; ".join(e(t) for t in mix([t for t, _ in d["m"]])), "".join("<p>______________________ &nbsp;%s</p>" % e(c) for _, c in d["m"]))
        elif d.get("o"):
            n = len(d["o"]); act = "<p>Number the steps in order.</p>" + "".join("<p>____ %s</p>" % e(d["o"][(i+2) % n]) for i in range(n))
        else:
            rows = "".join("<tr>%s</tr>" % "".join("<%s>%s</%s>" % ("td" if j else "th", e(c), "td" if j else "th") for c in r) for j, r in enumerate(d.get("g", [])))
            act = ("<table>%s</table>" % rows if rows else "") + "".join("<p>%s</p>%s" % (e(p), lines(2)) for p in d["pr"])
        if d.get("wu"):
            out.append('<section>%s<h1>Warm-up · %s</h1>%s<h2>Talk it out</h2><p>%s</p>%s</section>' % (head, e(d["ah"]), act, e(d["tk"]), lines(4))); continue
        terms = "".join("<div><b>%s</b> %s<br><i>My example</i> <span class=fill></span></div>" % (e(c[0]), e(c[1])) for c in d["c"])
        ask, a, b, _ = d["v"]
        out.append('<section>%s<h1>%s</h1><h2>Predict</h2><p>%s</p><p>%s</p>%s<p>%s</p>%s<h2>Investigate · %s</h2><div class=terms>%s</div><p><b>%s</b></p><h2>Talk it out</h2><p>%s</p>%s</section>'
                   % (head, e(d["t"]), e(d["s"]), e(sentence(d["q1"])), lines(2), e(sentence(d["q2"])), lines(1), e(d["h"]), terms, e(d["r"]), e(d["tk"]), lines(3)))
        out.append('<section>%s<h1>%s</h1>%s<h2>Vote</h2><p>%s</p><p class=opt>A · %s</p><p class=opt>B · %s</p><p>Circle one. Which clue decides it?</p>%s<h2>Make your case</h2><p>%s</p>%s<p>I kept or changed my pick because…</p>%s<h2>Before you go</h2><p>%s</p>%s</section>'
                   % (head, e(d["ah"]), act, e(ask), e(a), e(b), lines(2), e(d["pat"]), lines(1), lines(2), e(d["x"]), lines(2)))
    return doc("Unit %d activities" % u, COLOR[u], "".join(out), "Unit %d / Ungraded practice" % u)

def doc(title, color, body, foot, size=12.2):
    css = ("@page{size:letter;margin:.6in .65in .65in;@bottom-left{content:'%s';font:8pt %s;color:#555}@bottom-right{content:counter(page);font:8pt %s;color:#555}}"
           "body{font:%gpt/1.36 %s;color:#1c1c1c;margin:0}section{break-after:page}section:last-child{break-after:auto}header{display:flex;justify-content:space-between;border-bottom:3px solid %s;padding-bottom:4pt;font-size:9.5pt;color:%s}"
           "header span{color:#333}h1{font-size:17pt;line-height:1.2;margin:9pt 0 5pt}h2{font-size:11.5pt;color:%s;margin:9pt 0 2pt}p{margin:0 0 4pt}.ln{border-bottom:1px solid #999;height:21pt}.ln+p{margin-top:7pt}.bank{background:#f1f1f1;padding:6pt 8pt}"
           ".two,.terms{display:grid;grid-template-columns:1fr 1fr;gap:3pt 16pt}.terms div{break-inside:avoid;margin-bottom:3pt}.terms i{font-size:8.5pt;color:#555}.fill{display:inline-block;border-bottom:1px solid #999;width:58%%}"
           "table{border-collapse:collapse;margin:4pt 0}td,th{border:1px solid #999;padding:4pt 8pt;text-align:left}.opt{margin-left:12pt}ul{margin:2pt 0 4pt;padding-left:16pt}li{margin:1.5pt 0}.key{border-left:4px solid %s;background:#f4f4f4;padding:5pt 8pt;margin:4pt 0}") % (foot, FONT, FONT, size, FONT, color, color, color, color)
    return "<!doctype html><html lang=en><meta charset=utf-8><title>%s</title><style>%s</style>%s</html>" % (e(title), css, body)

def teacher_html(u, unit, lessons, teks):
    first, out = page_numbers(lessons), []
    for d in lessons:
        p = first[d["n"]]; head = '<header><b>%s / TEACHER / DAY %02d</b><span>35 minutes</span></header>' % (e(unit["title"].upper()), d["n"])
        if d.get("wu"):
            out.append("<section>%s<h1>Warm-up and check</h1><p>Teacher deck page %d · Student copy page %d</p><h2>0–4 · Retrieve</h2><p>%s Each student matches in their own copy or on the paper sheet.</p><div class=key><b>Key</b> · %s</div>"
                       "<h2>4–14 · Model</h2><p>Work two matches aloud. Say the clue that decided each one. Ask: %s</p><h2>14–30 · Check</h2><p>Open the quiz in Canvas. 10 questions, 10 points each. Collect notes and close the Canva copies first.</p>"
                       "<h2>30–35 · Feedback</h2><p>Reteach the most missed idea with a new example. Do not show the quiz items.</p></section>" % (head, p, p, e(d["ai"]), e(key_text(d)), e(d["tk"]))); continue
        codes = [c for c in d["k"].split(" · ")]
        out.append(("<section>%s<h1>%s</h1><p>Teacher deck pages %d–%d · Student copy has the same page numbers · Activity sheet %d</p><p><b>Goal</b> · %s</p><p><b>TEKS</b> · %s</p><p><b>Prepare</b> · Open the teacher deck. Have students open their own copy to page %d. Print the sheet for anyone without a device.</p>"
            "<h2>0–4 · Predict</h2><p>%s</p><p>Give 30 seconds of silent writing, then partners. Anyone may pass.</p><p><b>If it stalls</b> · %s</p>"
            "<h2>4–16 · Explain</h2><ul>%s</ul><p><b>Say</b> · %s</p><p><b>Ask</b> · %s</p><p><b>Likely responses</b> · %s Follow up with “What makes you say that?”</p>"
            "<h2>16–30 · Apply</h2><p>%s %s</p><div class=key><b>Key</b> · %s</div><p><b>Private vote</b> · %s</p><p class=opt>A · %s</p><p class=opt>B · %s</p><div class=key><b>Answer %s</b> · %s</div><p><b>Misconception</b> · %s</p>"
            "<h2>30–35 · Debrief</h2><p><b>Push back</b> · %s</p><p><b>Exit</b> · %s</p><p><b>Sample response</b> · %s</p></section>")
            % (head, e(d["t"]), p, p+3, d["n"], e(d["ob"]), e("; ".join("%s %s" % (c, teks[c]) for c in codes)), p, e(d["s"]), e(d["st"]),
               "".join("<li><b>%s</b> · %s</li>" % (e(c[0]), e(c[1])) for c in d["c"]), e(d["r"]), e(d["tk"]), e(d["lk"]), e(d["ah"]), e(d["ai"]), e(key_text(d)), e(d["v"][0]), e(d["v"][1]), e(d["v"][2]), d["v"][3], e(d["w"]), e(d["mis"]), e(d["pu"]), e(d["x"]), e(d["sx"])))
    return doc("Unit %d teacher plan" % u, COLOR[u], "".join(out), "Unit %d / Teacher copy / Keep private" % u, 8.7)

def guide(u, unit, lessons):
    first = page_numbers(lessons)
    out = ["# Unit %d live lesson guide" % u, "", "You teach from the teacher deck. Students work in their own copy with the same page numbers. This guide gives the open-ended questions and the student task for each lesson. It holds no answer keys.", "",
           "**Every lesson runs the same way**", "", "| Time | Page | You | Students, in their own copy |", "|---|---|---|---|",
           "| 0–4 | Predict | Read the scene. 30 seconds of silence, then partners. | Type a prediction before anyone speaks |",
           "| 4–16 | Investigate | Teach the terms, then ask the talk question. | Add an example, record the best idea they heard |",
           "| 16–30 | Make a choice | Run the drag activity. Take a private vote. | Drag the cards, pick A or B, type a clue |",
           "| 30–35 | Make your case | Show the reasoning page. Ask the push-back question. | Name the pattern, keep or change the vote, exit question |", "",
           "Cards drag in the Canva editor in each student’s own copy. They do not move in presentation mode.", ""]
    for d in lessons:
        p = first[d["n"]]
        if d.get("wu"): out += ["## Day %d · Warm-up before the check" % d["n"], "Page %d" % p, "- **Student copy:** %s" % d["ai"], "- **Talk:** %s" % d["tk"], ""]; continue
        out += ["## Day %d · %s" % (d["n"], d["t"]), "TEKS %s · Pages %d–%d" % (d["k"].replace(" · ", ", "), p, p+3), "- **Open:** %s" % d["s"], "- **Talk:** %s" % d["tk"], "- **Push back:** %s" % d["pu"], "- **If it stalls:** %s" % d["st"], "- **Student copy:** %s %s" % (d["ah"], d["ai"]), "- **Exit:** %s" % d["x"], ""]
    return "\n".join(out)

def pdf(jobs):
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();for(const [h,o] of %s){await p.goto('file://'+h);await p.pdf({path:o,preferCSSPageSize:true,printBackground:true,tagged:true});}await b.close()})()"
    with tempfile.TemporaryDirectory() as t:
        pairs = []
        for i, (text, target) in enumerate(jobs):
            f = Path(t)/("%d.html" % i); f.write_text(text, encoding="utf-8"); target.parent.mkdir(parents=True, exist_ok=True); pairs.append([str(f), str(target)])
        subprocess.run(["node", "-e", js % json.dumps(pairs)], check=True)

if __name__ == "__main__":
    teks = load("course/teks.json")["expectations"]
    for u in map(int, sys.argv[1:]):
        if u == 1:   # Lessons and pages for Unit 1 are fixed files. Only the tests are rebuilt.
            jobs = []
            for source, name in (("items", "unit-1"), ("unit-1-retake", "unit-1-retake")):
                banks = load("private/assessments/%s.json" % source)
                quiz_files(banks, root/("private/assessments/%s-QTI.zip" % name)); jobs.append((print_html(banks), root/("private/assessments/%s.pdf" % name)))
            pdf(jobs); print("Built unit 1 tests"); continue
        unit, lessons, pages = load("course/semester.json")[u-1], load("private/lessons/unit-%d.json" % u), load("course/pages.json")
        for k in [k for k in pages if k.startswith("wiki_content/u%d-day-" % u)]: del pages[k]
        canvas_pages(u, unit, lessons, pages)
        (root/"course/pages.json").write_text(json.dumps(pages, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
        (root/("unit-%d" % u)).mkdir(exist_ok=True)
        (root/("unit-%d/live-lesson-guide.md" % u)).write_text(guide(u, unit, lessons), encoding="utf-8")
        jobs = [(student_html(u, unit, lessons), root/("unit-%d/Unit_%d_Activities.pdf" % (u, u))), (teacher_html(u, unit, lessons, teks), root/("private/teacher/Unit_%d_Teacher_Print.pdf" % u))]
        for name in ("unit-%d" % u, "unit-%d-retake" % u):
            banks = load("private/assessments/%s.json" % name)
            quiz_files(banks, root/("private/assessments/%s-QTI.zip" % name)); jobs.append((print_html(banks), root/("private/assessments/%s.pdf" % name)))
        pdf(jobs); print("Built unit", u, "·", len(pages), "pages")
