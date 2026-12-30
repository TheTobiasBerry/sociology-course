# Project record · December 30, 2026

## Current state

| Work | Built | Locally checked | Canvas or Canva tested | Teacher approved |
|---|---|---|---|---|
| Day 1 teacher deck, pages 1–4, with choice buttons, return buttons, open questions and notes | Yes | Slides reviewed as images | Click path not tested | No |
| Days 1–3 student copy, 12 pages numbered like teacher deck 1, typing boxes and draggable pieces, no answers or notes. It replaces the separate Day 1 and Day 3 student files | Yes | All 12 slides reviewed as images, saved text and notes read back | Student account not tested | No |
| TEKS tags on all 55 Unit 1 questions | Yes | Yes, tools/check.py | Not imported | No |
| TEKS-tagged cartridges and quiz ZIP | Yes | Yes, only question names differ from the originals | Not imported | No |
| Unit 1 teacher decks 1–3, taught ideas added for every test question | Yes | Yes, saved text read back and matched to 80 questions | Not presented in class | No |
| Five drag-and-drop slides, days 3, 9, 10, 13 and 14 | Yes | Slides reviewed as images | Dragging not tested | No |
| Student copies of the Day 9, 10, 13 and 14 drag slides, no keys or notes | Yes | Notes confirmed empty | Student account not tested | No |
| Unit 1 retake, 25 questions, Canvas quiz ZIP and printable PDF in private/assessments | Yes | Keys, format, TEKS and slide coverage checked | Not imported | No |
| Unit 1 live lesson guide, 12 lessons | Yes | TEKS codes checked | Not applicable | No |

All edited decks are new copies in the teacher's Canva account. The three original decks are unchanged. Edit links stay out of this repository.

## Backlog

1. Set five Day 1 button links by hand in the teacher deck. An exported PDF showed they may not be real page links. Page 2 goes to 3. On page 3, A goes to 2 and B to 4. On page 4, Back goes to 3 and Day 2 goes to 5. Then click-test in presentation mode. On page 3, A should open page 2 and B should open page 4. Both return buttons should open page 3. Fix the link format first if they do not.
2. After that passes, build student copies for days 5, 6, 7, 8, 10, 11, 12, 13 and 15, and add teacher notes on deck 1 pages 5, 7, 8 and 9, from unit-1/live-lesson-guide.md.
3. Choose how students receive copies. The Canva assignment inside Canvas is the suggested route. Test it with one student account.
4. Import one TEKS-tagged cartridge into an empty test course. Confirm the codes show in the quiz editor and check whether students can see them.
5. Quantitative data, qualitative data and empirical study appear in Day 12 notes only. Put them on a slide before writing any question about them.
6. TEKS 20B, standard grammar and punctuation, is not assigned to any day in course/semester.json. Attach it to typed exit responses.
7. Units 2–5. Build the drag-and-drop slides in private/canva/drag-activities.md. Tag each question and give it a slide reference. Build an exam and a retake for each unit.
8. Test dragging in one student account and lock the fixed pieces by hand in the student originals.
9. The teacher chose that a retake replaces the exam score. In Canvas, set the retake not to count toward the final grade, then enter its score over the exam score. Test this in the sandbox before using it with Skyward.
   The teacher approved adding the retake files on December 30. GitHub still reported the repository as public at that time. The teacher wants it private and must change that in GitHub settings.
10. Mobile and student view tests, New Quizzes compatibility, grade passback and campus signoff.

## Standards tagging

course/teks.json holds the 73 student expectations of 19 TAC §113.46(c) from the TEA December 2026 update. The handoff's codes match it. District overview labels that use 2A, 3A or 3B for perspectives or research methods do not. In private/assessments/items.json the first code is primary. Questions marked supporting cover topics with no exact expectation, mainly survey methods and perspectives outside a school setting. Run tools/tag_quizzes.py after any edit to rebuild the tagged files and private/assessments/standards-map.md.

## Earlier record · December 29, 2026

1. Semester plan built for 91 slots, 88 planned meetings after May compression. Five units and 20 grade targets.
2. Homepage, orientation, 5 hubs and 15 practice cases with reasoning built. Phase 2 had 37 pages.
3. Unit 1 adds 16 lesson pages and 24 response pages. The two Phase 3 variants have 77 pages and 4 graded quizzes with 55 items. Other units have introductory cases only.
4. Canva has 48 saved slides. Deck 1 covers days 1–3, deck 2 covers 5–8, deck 3 covers 10–13 and 15. Checks fall on 4, 9, 14 and the exam on 16. Automated generation dropped choices. One draft answer link was tested on deck 1 page 3. That experiment is unsaved. Do not assume draft transactions persist. All 12 choice slides need review.
5. Pending work is listed in the backlog above.

## Release choices

When the private folder is present, use private/canvas/Sociology_Phase_3.imscc as the Canva-enabled baseline. Sociology_Canvas_Only.imscc is the fallback with external links removed. The two files ending in _TEKS are the same releases with standards in the question names. Prefer Sociology_Phase_3_TEKS.imscc for the sandbox test. Never import both. The private QTI ZIP contains four separate ZIPs for individual imports if needed. Do not duplicate quizzes already imported. Verify release settings, attempts, result visibility, accommodations and grade categories.

The latest user correction allows interactive Canva. Disregard the earlier teacher-only Canva restriction. Archived HTML previews are historical. No student needs to open one. Teacher PDFs include keys. Keep the original district documents, all assessment data and all teacher links private.
