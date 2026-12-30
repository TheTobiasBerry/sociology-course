"""Rebuild the current student PDFs, teacher guides, quizzes and lesson pages.
Run python3 tools/print_course.py from the repository root.
Requires reportlab, lxml, PyMuPDF and Open Sans (set FONT_DIR if needed).
"""
import os, io, fitz
from lxml import html as markup
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
from build_unit import (root, load, COLOR, quiz_files, canvas_pages, guide,
                        teacher_html, student_html, page_numbers, json, Path)
COLOR[1]='#15576a'
for face in ('Regular','Bold'):
    pdfmetrics.registerFont(TTFont(face, str(Path(os.environ.get('FONT_DIR','/usr/share/fonts/truetype/open-sans'))/('OpenSans-'+face+'.ttf'))))
ink='#142b3f'
def pdf(path):
    return Canvas(str(path) if isinstance(path,Path) else path,pagesize=(612,792),invariant=1,pageCompression=1)

def render(c,u,banner,blocks,footer,maximum=11.5):
    accent=COLOR[u]
    def line(x,y,t,size,face='Regular',color=ink):
        c.setFont(face,size)
        c.setFillColor(HexColor(color))
        assert pdfmetrics.stringWidth(t,face,size)<590-x,(banner,t)
        c.drawString(x,y,t)
    def layout(sz,paint=False):
        y=735
        for style,s in blocks:
            if style=='chart':
                y-=91
                if paint:
                    c.setStrokeColor(HexColor('#718594'))
                    c.line(72,y+12,72,y+83)
                    c.line(72,y+12,330,y+12)
                    line(49,y+78,'400',8)
                    line(57,y+10,'0',8)
                    line(114,y,'Before',8)
                    line(245,y,'April',8)
                continue
            if style=='rule':
                y-=max(17,sz*1.9)
                if paint:
                    c.setStrokeColor(HexColor('#93a5ae'))
                    c.line(39,y,573,y)
                continue
            x=53 if style in ('o','li') else 39
            bold=style in ('h1','h2','q','key','bank')
            font='Bold' if bold else 'Regular'
            size=sz*{'h1':1.52,'h2':1.1,'li':.96,'bank':.95}.get(style,1)
            if style in ('h2','q'): y-=sz*.54
            for t in simpleSplit(s,font,size,573-x):
                y-=size*1.25
                if paint:line(x,y,t,size,font,accent if style in ('h2','bank','key') else ink)
            y-=sz*(.19 if style in ('li','o') else .33)
        return y
    size=maximum
    while layout(size)<48:size-=.1
    assert size>7.7,(banner,size)
    line(39,756,banner,9.1,'Bold',accent)
    c.setFillColor(HexColor(accent))
    c.rect(39,744,534,2,fill=1,stroke=0)
    layout(size,True)
    c.setStrokeColor(HexColor('#b5c2cc'))
    c.line(39,36,573,36)
    line(39,20,footer,8,'Bold',accent)
    line(551,20,str(c.getPageNumber()),8,'Bold',accent)
    c.showPage()

def section_blocks(section):
    for el in section:
        kind=el.get('class',el.tag)
        text=' '.join(el.text_content().split())
        if kind=='header':continue
        if kind=='ln':yield 'rule',''
        elif kind in ('ul','two'): yield from section_blocks(el)
        elif kind=='terms':
            for term in el:
                yield 'li',' '.join(term.text_content().split('My example')[0].split())+'    /    Example __________________'
        elif kind=='table':
            for r in el.xpath('.//tr'):yield 'bank' if r[0].tag=='th' else 'p','    |    '.join(t.text_content() for t in r)
        else:yield kind,text

def assessment(c,keys,u,banks):
    for title,bank in banks.items():
        for start in range(0,len(bank),5):
            blocks=[('h1',title),('p','Name __________________________________    Period ______    Date __________'),
                    ('bank',f'Choose one answer per question.    /    {100//len(bank)} points each')]
            for n,q in enumerate(bank[start:start+5],start+1):
                blocks.append(('q',f'{n}.  '+q['stem']))
                blocks.extend(('o',letter+'    '+s) for letter,s in zip('ABCD',q['options']))
            render(c,u,f'Sociology    /    Unit {u}                                          Questions {start+1}–{start+5} of {len(bank)}',blocks,'Student assessment    /    Check each answer before submitting.',12.4)
        for start in range(0,len(bank),10):
            blocks=[('h1',title),('p','Letters refer to the printed form. Canvas shuffles the choices.')]
            for n,q in enumerate(bank[start:start+10],start+1):
                letter='ABCD'[q['options'].index(q['key'])]
                refs=', '.join(f"{a['deck']}.{a['page']}" for a in q['taught'])
                blocks.append(('h2',f"{n}    {letter}    /    {q['key']}"))
                blocks.append(('p',q['rationale']+'    ·    TEKS '+', '.join(q['teks'])+'    ·    Deck.page '+refs))
            render(keys,u,f'Unit {u}    /    Teacher key                                     Questions {start+1}–{min(len(bank),start+10)}',blocks,'Teacher only    /    Keep these pages with the lesson plans.',10.6)

MAY=[
('h1','May 3–21    /    Fifteen class periods'),
('p','May 3–7    ·    Days 1, 2, 3+4, 5 (Check 1), 6'),
('p','May 10–14    ·    Days 7, 8, 9, 10, 11 (Check 2)'),
('p','May 17–21    ·    Days 12, 13, 14, 15 (Check 3), 18 (exam)'),
('p','Use Days 16 and 17 only if time allows. These are weekday slots. Confirm campus closures before setting due dates.'),
('h2','0–4    /    Predict    ·    Pages 9 and 13'),
('p','A bridge washes out just after a record harvest. Who still gets food? Give students 30 seconds to write. Listen for the difference between enough food and access to it.'),
('h2','4–14    /    Model    ·    Pages 10 and 14'),
('p','Say “Malthus asked what happens when population grows faster than food. Demographic transition tracks birth and death rates. When deaths fall first, growth speeds up. When births fall later, growth slows.” Ask which theory addresses a shortage and which describes the pace of growth.'),
('h2','14–24    /    Sort    ·    Pages 11 and 15'),
('p','Sort a crop failure, a closed road and a lost paycheck. Ask partners to defend one placement. Listen for less supply, interrupted transport and less purchasing power. A record harvest rules out a poor crop here.'),
('h2','24–31    /    Compare    ·    Page 16'),
('p','Both towns grew 4%. Bread costs $2 in one and $6 in the other. Ask “Does growth explain that difference?” Look for a delivery log, available stock and wages before choosing an explanation.'),
('h2','31–35    /    Exit'),
('p','What would distinguish transport from affordability? Sample answer · Empty shelves and missed deliveries suggest a transport problem. Full shelves and falling wages point toward affordability.')]
def build():
    units=load('course/semester.json')
    pages=load('course/pages.json')
    base=root/'private/assessments'
    for u,unit in enumerate(units,1):
        buf=io.BytesIO()
        keys=pdf(buf)
        if u>1:
            lessons=load(f'private/lessons/unit-{u}.json')
            first=page_numbers(lessons)
            canvas_pages(u,unit,lessons,pages)
            live=guide(u,unit,lessons)
            s=pdf(root/f'unit-{u}/Unit_{u}_Activities.pdf')
            for sec in markup.fromstring(student_html(u,unit,lessons)).xpath('//section'):
                head=sec.xpath('header/b')[0].text_content()
                blocks=list(section_blocks(sec))
                for j,(_,t) in enumerate(blocks):
                    if t.startswith('Sketch a two-bar chart'):
                        blocks[j+1:j+4]=[('chart','')]
                        break
                render(s,u,head+'       /       Name ___________________________',blocks,f'Unit {u}    /    Student practice',11.7)
            s.save()
            sections=markup.fromstring(teacher_html(u,unit,lessons,load('course/teks.json')['expectations'])).xpath('//section')
            assert len(sections)==len(lessons)
            for sec,d in zip(sections,lessons):
                n=d['n']
                b=list(section_blocks(sec))
                if not d.get('wu'):
                    end=first[n]+3
                    label=f'Debrief on page {end}. Protect the final five minutes.'
                    if 'core' in d:
                        label+=' Model '+', '.join(t.lower() for t in d['core'])+'. Briefly define the rest. Extra examples are optional.'
                    if 'focus' in d:label+=' '+d['focus']
                    b.insert(2,('key',label))
                    live=live.replace(f'Pages {first[n]}–{end}\n',f'Pages {first[n]}–{end}\n- **Timing** · {label}\n')
                    k=f'wiki_content/u{u}-day-{n:02}.html'
                    pages[k]=pages[k].replace('Work in your own Canva copy.',f'Open pages {first[n]}–{end} in your assigned Canva copy. Finish on page {end}.')
                    if (u,n)==(5,14):pages[k]=pages[k].replace('<h3>Before you go</h3>','<h3>Before you go</h3><p>'+d['pat']+'</p>')
                render(keys,u,f'{unit["title"]}    /    Day {n:02}    /    35 minutes',b,f'Unit {u}    /    Teacher plan and talking points',11.3)
            exam=[('h1',f'Unit {u} exam    /    {unit["title"]}'),('p','Goal    ·    Independently apply all three sections. Check accommodations, login access and the correct Canvas form before class. Keep paper pages 7–11 available as backup.'),
                  ('h2','0–3    /    Launch'),('p','Say “Close the slides and notes. You have 25 questions worth four points each. Choose one answer. If the screen stops working, signal me quietly.” Check that everyone sees the exam and that the retake stays closed.'),
                  ('h2','3–33    /    Independent work'),('p','Provide documented supports. Answer navigation questions without interpreting content. Note interruptions privately. Give a five-minute reminder to check for skipped questions.'),
                  ('h2','33–35    /    Submit'),('p','Verify submission or collect every printed sheet. Say “Write one topic you want to practice without copying a question.” Keep answers hidden. Score paper responses manually.'),
                  ('h2','After class    /    Reteach and reassess'),('p','Group common misses by topic using the teacher key. Model a different example before the retake. Keep the retake excluded from final grades and grade sync. Enter the replacement on the original exam and verify a single major grade in Skyward.')]
            render(keys,u,f'Unit {u}    /    Day {len(lessons)+1}    /    35 minutes',exam,'Teacher only    /    Exam plan',12.2)
            live+=f'\n## Day {len(lessons)+1} · Unit exam\n\nClose Canva. Allow 3 minutes for setup, 30 minutes for the exam and 2 minutes to submit.\n'
            if u==5:
                for n in [3,4,16,17]:
                    k=f'wiki_content/u5-day-{n:02}.html'
                    msg=('Combined lesson · On the shortened schedule, work through Days 3 and 4 together. Predict who gets food after a bridge closes, sort the causes of shortages, then compare two towns.' if n<5 else 'Extension · Complete only if assigned. Go to Day 18 for the exam on the shortened schedule.')
                    pages[k]=pages[k].replace('<h3>Predict</h3>','<p>'+msg+'</p><h3>Predict</h3>')
                render(keys,u,'Unit 5    /    Combined Days 3 and 4    /    35 minutes',MAY,'Teacher only    /    May pacing option',11.5)
                live+='\n## Combined Days 3 and 4\n\n'+'\n\n'.join(x for _,x in MAY)+'\n'
            (root/f'unit-{u}/live-lesson-guide.md').write_text(live)
        for suffix in ('','-retake'):
            name=f'unit-{u}{suffix}'
            banks=load('private/assessments/'+('items' if name=='unit-1' else name)+'.json')
            quiz_files(banks,base/(name+'-QTI.zip'))
            c=pdf(base/(name+'.pdf'))
            assessment(c,keys,u,banks)
            c.save()
        keys.save()
        out=fitz.open()
        if u==1:
            with fitz.open(root/'private/archive/unit-1-first-wording/Social_Lab_Teacher_Print.pdf') as original:
                out.insert_pdf(original,from_page=0,to_page=15)
        with fitz.open(stream=buf.getvalue(),filetype='pdf') as parts:
            out.insert_pdf(parts)
        out.save(root/f'private/teacher/Unit_{u}_Teacher_Print.pdf',garbage=4,deflate=True)
        out.close()
    (root/'course/pages.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
