# Project record · December 30, 2026

## Current state

| Work | Built | Locally checked | Canvas or Canva tested | Teacher approved |
|---|---|---|---|---|
| Day 1 teacher deck, pages 1–4, with choice buttons, return buttons, open questions and notes | Yes | Slides reviewed as images | Click path not tested | No |
| Day 1 student copy, 4 pages, typing boxes and draggable markers, no answers | Yes | Slides reviewed as images | Student account not tested | No |
| TEKS tags on all 55 Unit 1 questions | Yes | Yes, tools/check.py | Not imported | No |
| TEKS-tagged cartridges and quiz ZIP | Yes | Yes, only question names differ from the originals | Not imported | No |
| Unit 1 live lesson guide, 12 lessons | Yes | TEKS codes checked | Not applicable | No |

Both Day 1 decks are new copies in the teacher's Canva account. The three original decks are unchanged. Edit links stay out of this repository.

## Backlog

1. Click-test Day 1 in presentation mode. On page 3, A should open page 2 and B should open page 4. Both return buttons should open page 3. Fix the link format first if they do not.
2. After that passes, build teacher and student copies for days 2, 3, 5, 6, 7, 8, 10, 11, 12, 13 and 15 from unit-1/live-lesson-guide.md.
3. Choose how students receive copies. The Canva assignment inside Canvas is the suggested route. Test it with one student account.
4. Import one TEKS-tagged cartridge into an empty test course. Confirm the codes show in the quiz editor and check whether students can see them.
5. Unit 1 content gaps. Immigrant assimilation in TEKS 2C, plus quantitative data, qualitative data and empirical study from the district overview. The guide adds discussion for these. Slides and questions still need them.
6. TEKS 20B, standard grammar and punctuation, is not assigned to any day in course/semester.json. Attach it to typed exit responses.
7. Units 2–5. Tag each question as it is written.
8. Mobile and student view tests, New Quizzes compatibility, grade passback and campus signoff.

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
