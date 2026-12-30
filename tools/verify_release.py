"""Check paper and Canvas exports against the source banks. No network or student records."""
import json, re, zipfile, fitz, html
import xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def norm(s):
    return re.sub('[^a-z0-9]','',s.lower())
def read(p):
    return json.loads((root/p).read_text())
banks={}
for u in range(1,6):
    with fitz.open(root/f'private/teacher/Unit_{u}_Teacher_Print.pdf') as pdf:
        sheets=[page.get_text() for page in pdf]
    days=len(read('course/semester.json')[u-1]['days'])
    assert len(sheets)==days+9+(u==5)
    assert 'exam' in sheets[days-1].lower()
    answers=iter(sheets[-9:])
    for suffix in ('','-retake'):
        fn=f'private/assessments/unit-{u}{suffix}'
        tests=read(('private/assessments/items' if u==1 and not suffix else fn)+'.json')
        banks.update(tests)
        with fitz.open(root/(fn+'.pdf')) as pdf:
            assert len(pdf)==(5 if suffix else 11)
            pp=[page.get_text() for page in pdf]
            assert all('Teacher key' not in page and 'TEKS' not in page for page in pp)
        idx=0
        for title,items in tests.items():
            for j,q in enumerate(items):
                if j%10==0:
                    sheet=norm(next(answers))
                    assert norm(title) in sheet
                if j%5==0:
                    paper=norm(pp[idx])
                    idx+=1
                label='ABCD'[q['options'].index(q['key'])]
                assert norm(str(j+1)+label+q['key']+q['rationale']) in sheet,(title,j+1)
                assert norm(q['stem']+''.join(l+s for l,s in zip('ABCD',q['options']))) in paper,(title,j+1)
        assert idx==len(pp)
print('400 printed stems, option sets, answer letters, key text and rationales match the banks.')
with zipfile.ZipFile(root/'private/canvas/Sociology_Full_Course.imscc') as z:
    mods=ET.fromstring(z.read('course_settings/module_meta.xml'))
    assert len(mods)==5
    for mod in mods:
        qs=[x for x in mod.findall('.//{*}item') if x.findtext('{*}content_type')=='Quizzes::Quiz']
        assert len(qs)==5 and all(x.findtext('{*}workflow_state')=='unpublished' for x in qs)
    titles=set()
    for path in z.namelist():
        if not path.endswith('/assessment_qti.xml'): continue
        folder=path.split('/')[0]
        assert z.read(path)==z.read('non_cc_assessments/'+folder+'.xml.qti')
        tree=ET.fromstring(z.read(path))
        meta=ET.fromstring(z.read(folder+'/assessment_meta.xml'))
        name=tree.find('.//{*}assessment').get('title')
        titles.add(name)
        for k,v in [('workflow_state','unpublished'),('show_correct_answers','false'),('shuffle_answers','true'),('points_possible','100'),('hide_results','always')]:
            assert meta.findtext('{*}'+k)==v,(name,k)
        assert (meta.findtext('.//{*}omit_from_final_grade')=='true')==('retake' in name.lower())
        items=tree.findall('.//{*}item')
        assert len(items)==len(banks[name])
        for xml,q in zip(items,banks[name]):
            fields={f.findtext('{*}fieldlabel'):f.findtext('{*}fieldentry') for f in xml.findall('.//{*}qtimetadatafield')}
            assert fields['teks']==', '.join(q['teks'])
            assert int(fields['points_possible'])*len(items)==100
            for tag,field in [('presentation','stem'),('itemfeedback','rationale')]:
                t=xml.findtext('.//{*}'+tag+'//{*}mattext')
                assert html.unescape(t[3:-4])==q[field],(name,field,t)
    assert titles==set(banks)
print('Five modules, 25 hidden assessments, five replacement flags, 100 points each. All stems and feedback match.')
