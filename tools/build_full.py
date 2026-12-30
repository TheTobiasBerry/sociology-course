#!/usr/bin/env python3
"""Build the full-course Canvas cartridge from saved pages and quiz ZIPs.

Pages come from course/pages.json. Quizzes come from the TEKS-tagged files in
private/assessments. Every quiz stays unpublished. Older cartridges are untouched.
"""
import hashlib, html, json, pathlib, re, zipfile

root = pathlib.Path(__file__).resolve().parents[1]
base = root/"private/canvas/Sociology_Canvas_Only_TEKS.imscc"
out = root/"private/canvas/Sociology_Full_Course.imscc"
bank = root/"private/assessments"
STAMP = (2027,1,1,0,0,0)
NAMES = ["The Social Lab","The Culture Code","Becoming You","Unequal Ground","The Tipping Point"]
DAILY, MAJOR = "g859822f85533802965b55ce81bdf77d4", "g0f8738f7c93c7bee65d2f8d5d667314b"
NS = 'xmlns="http://canvas.instructure.com/xsd/cccv1p0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://canvas.instructure.com/xsd/cccv1p0 https://canvas.instructure.com/xsd/cccv1p0.xsd"'

gid = lambda s: "g"+hashlib.md5(("full-course:"+s).encode()).hexdigest()
esc = lambda s: html.escape(s,quote=False)

pages = json.loads((root/"course/pages.json").read_text())
semester = json.loads((root/"course/semester.json").read_text())
page_id = {k:re.search(r'name="identifier" content="(\w+)"',v).group(1) for k,v in pages.items()}
page_title = {k:html.unescape(re.search(r"<title>(.*?)</title>",v,re.S).group(1)) for k,v in pages.items()}
assert len(set(page_id.values())) == len(pages)

def quizzes(name):
    """Return [(id, title, qti xml, meta xml)] in ZIP order. Unit 1 holds one ZIP per quiz."""
    found = []
    def scan(z):
        for n in z.namelist():
            if n.endswith(".zip"):
                import io; scan(zipfile.ZipFile(io.BytesIO(z.read(n))))
            elif n.endswith(".xml") and "manifest" not in n and "meta" not in n:
                x = z.read(n).decode(); m = re.search(r'<assessment ident="(\w+)" title="([^"]*)"',x)
                meta = z.read(n.rsplit("/",1)[0]+"/assessment_meta.xml").decode()
                found.append((m.group(1),html.unescape(m.group(2)),x,meta))
    with zipfile.ZipFile(bank/name) as z: scan(z)
    return found

old = zipfile.ZipFile(base)
files, order = {}, []
for n in old.namelist():
    if n.startswith(("web_resources/","course_settings/")) and not n.endswith("module_meta.xml"): files[n] = old.read(n)

def unit_quizzes(u):
    if u > 1: main = quizzes("unit-%d-QTI.zip"%u)
    else:
        main = []
        for n in old.namelist():
            if n.endswith("assessment_qti.xml"):
                x = old.read(n).decode(); m = re.search(r'<assessment ident="(\w+)" title="([^"]*)"',x)
                main.append((m.group(1),html.unescape(m.group(2)),x,old.read(n.replace("_qti","_meta")).decode()))
    main.sort(key=lambda q: ("exam" in q[1], q[1]))
    extra = quizzes("unit-%d-retake-QTI.zip"%u)
    assert len(main) == 4 and len(extra) == 1, (u,[q[1] for q in main],[q[1] for q in extra])
    return main+extra

def meta(q, major, retake):
    x = re.sub(r"<assignment_group_identifierref>.*?</assignment_group_identifierref>|<workflow_state>.*?</workflow_state>","",q[3])
    group = MAJOR if major else DAILY
    extra = ""
    if retake:   # The teacher enters this score over the exam score, so it never counts by itself.
        extra = ('<assignment identifier="%s"><title>%s</title><points_possible>100</points_possible><grading_type>points</grading_type>'
                 '<submission_types>online_quiz</submission_types><quiz_identifierref>%s</quiz_identifierref>'
                 '<assignment_group_identifierref>%s</assignment_group_identifierref><omit_from_final_grade>true</omit_from_final_grade>'
                 '<workflow_state>unpublished</workflow_state></assignment>') % (gid("assignment:"+q[0]),esc(q[1]),q[0],group)
    return x.replace("</quiz>","<assignment_group_identifierref>%s</assignment_group_identifierref><workflow_state>unpublished</workflow_state>%s</quiz>" % (group,extra))

modules = []
quiz_ids = []
for u in range(1,6):
    days = semester[u-1]["days"]; items = []
    page = lambda k: items.append(("WikiPage",page_id["wiki_content/%s.html"%k],page_title["wiki_content/%s.html"%k]))
    qs = unit_quizzes(u); check = 0
    if u == 1: page("start-here")
    page("unit-%d"%u)
    for n,d in enumerate(days,1):
        if d["grade"] and check < 3: page("unit-%d-section-%d"%(u,check+1))
        page(("lab-day-%02d" if u == 1 else "u%d-day-%%02d"%u) % n)
        if d["grade"]: items.append(("Quizzes::Quiz",qs[check][0],qs[check][1])); check += 1
    assert check == 4
    items.append(("Quizzes::Quiz",qs[4][0],qs[4][1]))
    for i,q in enumerate(qs):
        files["%s/assessment_qti.xml"%q[0]] = q[2].encode()
        files["non_cc_assessments/%s.xml.qti"%q[0]] = q[2].encode()
        files["%s/assessment_meta.xml"%q[0]] = meta(q,i > 2,i == 4).encode()
        quiz_ids.append(q[0])
    modules.append(("Unit %d. %s"%(u,NAMES[u-1]),items))
assert len(set(quiz_ids)) == 25
for k,v in pages.items(): files[k] = v.encode()

org = mm = ""
for p,(title,items) in enumerate(modules,1):
    m = gid("module:"+title); org += '<item identifier="%s"><title>%s</title>'%(m,esc(title))
    mm += ('<module identifier="%s"><title>%s</title><workflow_state>active</workflow_state><position>%d</position>'
           '<require_sequential_progress>false</require_sequential_progress><locked>false</locked><items>')%(m,esc(title),p)
    for i,(kind,ref,t) in enumerate(items,1):
        x = gid("item:%s:%s"%(title,ref)); org += '<item identifier="%s" identifierref="%s"><title>%s</title></item>'%(x,ref,esc(t))
        mm += ('<item identifier="%s"><content_type>%s</content_type><workflow_state>%s</workflow_state><title>%s</title><identifierref>%s</identifierref>'
               '<position>%d</position><new_tab/><indent>0</indent><link_settings_json>null</link_settings_json></item>')%(x,kind,"active" if kind == "WikiPage" else "unpublished",esc(t),ref,i)
    org += "</item>"; mm += "</items></module>"
files["course_settings/module_meta.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<modules %s>%s</modules>'%(NS,mm)).encode()

manifest = old.read("imsmanifest.xml").decode()
one = lambda i,t,h: '<resource identifier="%s" type="%s" href="%s"><file href="%s"/></resource>'%(i,t,h,h)
LAR = "associatedcontent/imscc_xmlv1p1/learning-application-resource"
res = "".join(re.findall(r'<resource [^>]*href="(?:course_settings|web_resources)/[^>]*>.*?</resource>',manifest,re.S))
res += "".join(one(page_id[k],"webcontent",k) for k in pages)
for q in quiz_ids:
    res += ('<resource identifier="{0}" type="imsqti_xmlv1p2/imscc_xmlv1p1/assessment"><file href="{0}/assessment_qti.xml"/><dependency identifierref="{0}_meta"/></resource>'
            '<resource identifier="{0}_meta" type="{1}" href="{0}/assessment_meta.xml"><file href="{0}/assessment_meta.xml"/><file href="non_cc_assessments/{0}.xml.qti"/></resource>').format(q,LAR)
head = re.sub(r'(<manifest identifier=")\w+',r"\g<1>"+gid("manifest"),manifest[:manifest.index("<organizations>")])
files["imsmanifest.xml"] = (head+'<organizations><organization identifier="org_1" structure="rooted-hierarchy"><item identifier="LearningModules">'
    +org+"</item></organization></organizations><resources>"+res+"</resources></manifest>").encode()

with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as z:
    for n in sorted(files,key=lambda n:(n != "imsmanifest.xml",n)):
        info = zipfile.ZipInfo(n,STAMP); info.compress_type = zipfile.ZIP_DEFLATED; info.external_attr = 0o644 << 16
        z.writestr(info,files[n])
print("Built",out.name,"with",len(pages),"pages,",len(quiz_ids),"quizzes and",sum(len(i) for _,i in modules),"module items")
