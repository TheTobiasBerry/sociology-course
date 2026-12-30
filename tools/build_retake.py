"""Build an importable Canvas quiz ZIP and printable pages from a retake JSON file.

Usage: python3 tools/build_retake.py private/assessments/unit-1-retake.json
Retake files contain keys and stay out of Git while the repository is public.
Standard library only.
"""
import hashlib, html, json, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import escape

def uid(*parts):
    return "g" + hashlib.md5("|".join(map(str, parts)).encode()).hexdigest()

def field(label, entry):
    return "<qtimetadatafield><fieldlabel>%s</fieldlabel><fieldentry>%s</fieldentry></qtimetadatafield>" % (label, entry)

def item_xml(title, n, q, points):
    ids = [str(5000 + n * 10 + k) for k in range(4)]
    para = lambda t: escape("<p>%s</p>" % escape(t))
    labels = "".join('<response_label ident="%s"><material><mattext texttype="text/plain">%s</mattext></material></response_label>' % (i, escape(o)) for i, o in zip(ids, q["options"]))
    return ('<item ident="%s" title="TEKS %s · Question %d"><itemmetadata><qtimetadata>' % (uid(title, n, "item"), ", ".join(q["teks"]), n)
        + field("question_type", "multiple_choice_question") + field("points_possible", points) + field("original_answer_ids", ",".join(ids))
        + field("assessment_question_identifierref", uid(title, n, "ref"))
        + '</qtimetadata></itemmetadata><presentation><material><mattext texttype="text/html">%s</mattext></material>' % para(q["stem"])
        + '<response_lid ident="response1" rcardinality="Single"><render_choice>%s</render_choice></response_lid></presentation>' % labels
        + '<resprocessing><outcomes><decvar maxvalue="100" minvalue="0" varname="SCORE" vartype="Decimal"/></outcomes>'
        + '<respcondition continue="Yes"><conditionvar><other/></conditionvar><displayfeedback feedbacktype="Response" linkrefid="general_fb"/></respcondition>'
        + '<respcondition continue="No"><conditionvar><varequal respident="response1">%s</varequal></conditionvar><setvar action="Set" varname="SCORE">100</setvar></respcondition></resprocessing>' % ids[q["options"].index(q["key"])]
        + '<itemfeedback ident="general_fb"><flow_mat><material><mattext texttype="text/html">%s</mattext></material></flow_mat></itemfeedback></item>' % para(q["rationale"]))

def build(source):
    source = Path(source)
    (title, items), = json.loads(source.read_text(encoding="utf-8")).items()
    points = 100 // len(items)
    assert points * len(items) == 100
    quiz, manifest = uid(title, "quiz"), uid(title, "manifest")
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xsi = 'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
    qti = (head + '<questestinterop xmlns="http://www.imsglobal.org/xsd/ims_qtiasiv1p2" %s xsi:schemaLocation="http://www.imsglobal.org/xsd/ims_qtiasiv1p2 http://www.imsglobal.org/xsd/ims_qtiasiv1p2p1.xsd">' % xsi
        + '<assessment ident="%s" title="%s"><qtimetadata>%s</qtimetadata><section ident="root_section">' % (quiz, escape(title), field("cc_maxattempts", 1))
        + "".join(item_xml(title, n, q, points) for n, q in enumerate(items, 1)) + "</section></assessment></questestinterop>")
    meta = (head + '<quiz identifier="%s" xmlns="http://canvas.instructure.com/xsd/cccv1p0" %s xsi:schemaLocation="http://canvas.instructure.com/xsd/cccv1p0 https://canvas.instructure.com/xsd/cccv1p0.xsd">' % (quiz, xsi)
        + "<title>%s</title><description>Choose the best answer to each question. Review your responses before submitting.</description>" % escape(title)
        + "<shuffle_answers>true</shuffle_answers><scoring_policy>keep_highest</scoring_policy><hide_results>always</hide_results><quiz_type>assignment</quiz_type>"
        + "<points_possible>100</points_possible><show_correct_answers>false</show_correct_answers><allowed_attempts>1</allowed_attempts>"
        + "<one_question_at_a_time>false</one_question_at_a_time><could_be_locked>false</could_be_locked><available>false</available></quiz>")
    man = (head + '<manifest identifier="%s" xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1"><metadata><schema>IMS Content</schema><schemaversion>1.1.3</schemaversion></metadata><organizations/><resources>' % manifest
        + '<resource identifier="{0}" type="imsqti_xmlv1p2"><file href="{0}/{0}.xml"/><dependency identifierref="{0}_m"/></resource>'.format(quiz)
        + '<resource identifier="{0}_m" type="associatedcontent/imscc_xmlv1p1/learning-application-resource" href="{0}/assessment_meta.xml"><file href="{0}/assessment_meta.xml"/></resource></resources></manifest>'.format(quiz))
    target = source.with_name(source.stem + "-QTI.zip")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("imsmanifest.xml", man)
        z.writestr("%s/%s.xml" % (quiz, quiz), qti)
        z.writestr("%s/assessment_meta.xml" % quiz, meta)
    e = html.escape
    body = "".join('<section><p class="q"><b>%d.</b> %s</p>%s</section>' % (n, e(q["stem"]), "".join("<p class=o>%s. %s</p>" % (l, e(o)) for l, o in zip("ABCD", q["options"]))) for n, q in enumerate(items, 1))
    rows = "".join("<tr><td>%d<td>%s<td>%s<td>%s<td>%s</tr>" % (n, "ABCD"[q["options"].index(q["key"])], ", ".join(q["teks"]), e(q["rationale"]), "; ".join(dict.fromkeys("Deck %d, page %d" % (t["deck"], t["page"]) for t in q["taught"]))) for n, q in enumerate(items, 1))
    style = "@page{size:letter;margin:.7in}body{font:12.5pt/1.4 'DejaVu Sans',Verdana,sans-serif;color:#102d35}h1{font-size:20pt;margin:0 0 6pt}section{break-inside:avoid;margin:0 0 15pt}p{margin:0 0 4pt}.o{margin-left:22pt}.key{break-before:page}table{border-collapse:collapse;font-size:9.5pt}td,th{border-bottom:1px solid #aaa;padding:4pt 6pt;text-align:left;vertical-align:top}tr{break-inside:avoid}"
    page = "<!doctype html><html lang=en><meta charset=utf-8><title>%s</title><style>%s</style><h1>%s</h1><p>Name ______________________________ &nbsp; Period ______</p><p>Choose the best answer to each question. 4 points each.</p><br>%s<div class=key><h1>Teacher key</h1><p>Remove these pages before copying.</p><table><tr><th>#<th>Key<th>TEKS<th>Why<th>Taught on</tr>%s</table></div></html>" % (e(title), style, e(title), body, rows)
    source.with_name(source.stem + "-print.html").write_text(page, encoding="utf-8")
    return target

if __name__ == "__main__":
    for name in sys.argv[1:]:
        print("Built", build(name))
