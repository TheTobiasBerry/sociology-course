# Claude Code handoff

Continue the teacher’s Sociology course, The Unwritten Rules. Read README.md and STATUS.md first. Inspect the local files and git status before changing anything. Use one backlog in STATUS.md. Mark built, locally checked, Canvas-tested and teacher-approved work separately. Avoid recreating existing materials.

## First task

All five units are built. STATUS.md lists what still needs testing. The Unit 1 instructions below remain the standard for any Canva change.

Verify the Unit 1 pilot buttons in presentation mode before extending that interaction. Use unit-1/canva-interactions.json and the saved deck texts under private/canva when available. Inspect the current Canva originals. Preserve the 4-page sequence for each teaching day so teacher page references stay accurate. First demonstrate one complete choice slide. Show both answers, give students an opportunity to decide, then use Canva’s internal slide destinations. For slide N route the answer needing revision to N−1 for a clue and the strongest answer to N+1 for reasoning. Include a clear retry or return control and a manual page number fallback. Avoid clues from color or button emphasis. Use presentation mode to verify both routes, return navigation, legibility and view-only account access. Do not assume a URL fragment opens a specific slide. Canva may omit interactive features requested in prompts. Never claim verification based on extracted text alone.

If Canva editing is unavailable, prepare precise changes from the JSON and record what remains. Keep Canvas-native choice feedback working. Do not produce standalone HTML sites or PowerPoint. The teacher explicitly allows Canva accounts for BOTH student and teacher use. Keep edit URLs out of student materials. The History course America in Motion is a reference for polish, module navigation and private assessment separation. No History content or STAAR prep belongs here.

## Instruction

- Daily 35 minutes, confirmed by the teacher. This class is not on a block schedule. Typical lesson includes 4 minutes predicting, 12 teaching, 14 applying and 5 debriefing. Checks use 4 retrieval, 10 modeling, 16 testing, 5 feedback. Exams use 3 setup, 30 testing, 2 submission. Adapt for accommodations.
- Make it enjoyable and challenging. Use fictional dilemmas, data, anonymous polls, sports, social media, current events, ethical simulations, debates and criminal justice cases. No movie or documentary clips, projects or separate absence tracks. Keep discussions voluntary and avoid collecting sensitive personal data.
- Include objectives, preparation, timed plan, concise talking points, explanations, examples, likely responses, misconceptions and exit prompts together in each private teacher lesson. Provide printable backups. Use large high-contrast Verdana or Open Sans, left alignment and strong headings.
- Maintain distinct visual themes. Unit 1 uses teal investigation scenes. Unit 2 uses terracotta street culture. Unit 3 uses violet layered portraits. Unit 4 uses burgundy institutional imagery. Unit 5 uses green crowds and networks.
- Give every unit hands-on slides where students drag, match, sort or order cards in their own Canva copy. Matching founders to their ideas is the model. Follow private/canva/drag-activities.md.
- Every idea a quiz or test needs must be written on a teacher slide from an earlier day. Give each question a "taught" list with the deck, page and exact slide text. Save new slide text under private/canva/teacher-deck-N.md after each deck edit. tools/check.py fails when a question is not covered.
- Every unit has two tests, a regular exam and a retake for students who need it. Both use 25 new questions, the same blueprint and the same TEKS mix. Build current exports with tools/print_course.py. A retake score replaces the exam score. It never adds an extra grade. Keep retake files in private/assessments. The teacher approved storing them in this repository.
- Three grades on recent learning per unit. Each includes 3 foundational, 5 application and 2 analysis questions. One unit-wide exam has 6 foundational, 13 application and 6 analysis. Single-answer multiple choice only. Checks are 10 × 10 points and exams 25 × 4. Across five units this means 20 grades and 275 items, plus 125 retake items. Other practice stays ungraded. No assumed category weights or due dates.
- Tag the standards on every quiz and item bank question. Put the codes in the item's teks list, primary first, using course/teks.json. Use neutral Canvas question names and retain codes in metadata. Review both length extremes and plausible distractors across the bank. tools/check.py fails on a missing or invalid tag.
- Content may change freely as long as it stays aligned to the TEKS.
- Teach from the teacher deck. Give students their own editable copy with matching page numbers and no answers, links or teacher notes. Ask open-ended questions throughout. See unit-1/live-lesson-guide.md.
- Use Canvas to deliver assessments and support Skyward grade passback. School settings control category mapping and sync. Verify with a sandbox and one authorized test before claiming success. Do not publish, contact students or transfer live grades during development.

## Source priority and next milestones

Use the teacher’s latest decisions over earlier notes. Follow the district screenshot for windows, the five DOCX overviews for content, then the semester map. Unit 3 and 5 overview lengths differ from the guide. Keep 20 and 18 planned slots. In May combine day 4 with 3 and treat days 16 and 17 as optional. Keep day 18 as exam. Protect checks around March 10 and April 13/20 disruptions. Confirm actual campus dates before setting deadlines.

Verify §113.46(c) for 2026–27 before final alignment. The overviews reuse codes inconsistently. Unit 1 perspectives are applied through education 15A, while 2A concerns society types. 3A/B covers culture. Preserve research methods and ethics as district content and use appropriate supporting skills. Do not treat preliminary links as a full standards audit.

Units 2 through 5 are built. Each has daily Canvas activities, interactive Canva, printable student and teacher PDFs, three checks, an exam, a replacement retake and cumulative package checks. Then audit coverage, item quality, accessibility, broken links, scoring and visibility. Finish with a sandbox import and handoff instructions. This checkout is already unlocked. The private/ directory is publicly readable. Keep previous releases recoverable. Never commit tokens, credentials or student data.
