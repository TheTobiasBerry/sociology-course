# Project record · December 30, 2026

All five units are built. Nothing has been imported into Canvas, tested in a student account or used in class yet.

## Current state

| Work | Built | Locally checked | Canvas or Canva tested | Teacher approved |
|---|---|---|---|---|
| Teacher decks for Units 1–5 with teacher notes | Yes | Saved text read back, slides reviewed as images | Click path and presentation mode not tested | No |
| Student copies for Units 1–5, page numbers match, no answers, links or notes | Yes | Notes confirmed empty. Nearly all slides reviewed as images | Dragging and student access not tested | No |
| Drag, sort, match and order activities in every unit | Yes | Cards sit above the drop boxes | Not tested in a student account | No |
| 20 graded quizzes and exams, 275 questions | Yes | Keys, scoring, TEKS and slide coverage checked | Not imported | No |
| 5 retakes, 125 questions | Yes | Keys, scoring, TEKS and slide coverage checked | Not imported | No |
| Full-course Canvas package, 5 modules, 270 pages, 25 unpublished quizzes | Yes | Structure, links, image descriptions and headings checked | Not imported | No |
| Live lesson guides, student activity PDFs and teacher PDFs | Yes | Yes | Not applicable | No |

All decks are new copies in the teacher's Canva account. The three original Unit 1 decks are unchanged. Edit links stay out of this repository.

## Backlog

1. Teacher: change the repository to private in GitHub settings. It was still public at the last check.
2. Teacher: import private/canvas/Sociology_Full_Course.imscc into an empty test course. Confirm 5 modules, 25 unpublished quizzes and the TEKS codes in the quiz editor. Check whether students can see the codes. If they can, build a version without them.
3. Teacher: confirm in the test course that each retake does not count toward the final grade. The package asks Canvas for this, but the setting has not been tested. A retake score is typed over the exam score by hand. Test this before Skyward passback.
4. Teacher: set five Unit 1 Day 1 button links by hand in teacher deck 1. Page 2 goes to 3. On page 3, A goes to 2 and B to 4. On page 4, Back goes to 3 and Day 2 goes to 5. Then click-test in presentation mode.
5. Teacher: open one student copy in a student account and move a card. Lock the fixed pieces in each student original before sharing it.
6. Choose how students receive copies. A Canva assignment inside Canvas is the suggested route.
7. Confirm campus dates. Protect Unit 3 checks near March 10 and Unit 4 checks near April 13 and 20. In May, combine Unit 5 Day 4 with Day 3, treat Days 16 and 17 as optional and keep the exam on Day 18.
8. Quantitative data, qualitative data and empirical study are not tested. Put them on a slide before writing any question about them.
9. Mobile and student view tests, New Quizzes compatibility, grade passback and campus signoff.

## Audit · December 30, 2026

- 400 questions. Every tested idea is on an earlier teacher slide. No repeated question wording. Every quiz totals 100 points.
- Every one of the 73 standards is taught or practiced, and 65 have at least one question. private/assessments/course-standards-map.md lists the lessons and question counts. TEKS 20B, grammar and punctuation, is practiced in typed exit responses.
- The correct answer was the longest option in 120 of 400 questions. All 120 were reworded, and 74 more edits kept the correct answer from standing out as second longest. One remains, a list of four last names. No stem, answer letter or TEKS tag changed. tools/check.py now fails if the longest option is correct in more than one fifth of a quiz.
- One Unit 3 question was tagged 8B but covers late adulthood. It is now tagged 8C.
- All links between Canvas pages work inside the package. Every image has a description. No student page carries a Canva link, an answer key or a TEKS code.

## Rebuilding

Run in this order after an edit: tools/build_unit.py with the unit number, tools/standards_map.py, tools/build_full.py, then tools/check.py. For Unit 1 edit private/assessments/items.json, then run tools/build_unit.py 1.

## Standards tagging

course/teks.json holds the 73 student expectations of 19 TAC §113.46(c) from the TEA December 2026 update. The handoff's codes match it. District overview labels that use 2A, 3A or 3B for perspectives or research methods do not. In private/assessments/items.json the first code is primary. Questions marked supporting cover topics with no exact expectation, mainly survey methods and perspectives outside a school setting. Run tools/tag_quizzes.py after any edit to rebuild the tagged files and private/assessments/standards-map.md.

## Earlier record · December 29, 2026

1. Semester plan built for 91 slots, 88 planned meetings after May compression. Five units and 20 grade targets.
2. Homepage, orientation, 5 hubs and 15 practice cases with reasoning built. Phase 2 had 37 pages.
3. Unit 1 adds 16 lesson pages and 24 response pages. The two Phase 3 variants have 77 pages and 4 graded quizzes with 55 items. Other units have introductory cases only.
4. Canva has 48 saved slides. Deck 1 covers days 1–3, deck 2 covers 5–8, deck 3 covers 10–13 and 15. Checks fall on 4, 9, 14 and the exam on 16. Automated generation dropped choices. One draft answer link was tested on deck 1 page 3. That experiment is unsaved. Do not assume draft transactions persist. All 12 choice slides need review.
5. Later work replaced much of this. See the current state above.

## Release choices

Import private/canvas/Sociology_Full_Course.imscc. It is the only package with all five units and the retakes. The four older packages cover Unit 1 with its first question wording and stay for recovery. So do the Social_Lab_QTI ZIPs. Import only one package into a course. The unit QTI ZIPs in private/assessments are for adding single quizzes. Do not add a quiz that the package already holds. Check release settings, attempts, result visibility, accommodations and grade categories before publishing.

The full package has no Canva links. The older Phase 3 packages link to the original Canva decks.

Interactive Canva is allowed for students. Archived HTML previews are historical and no student needs one. Teacher PDFs include keys. Keep the district documents, assessment data and teacher links private.
