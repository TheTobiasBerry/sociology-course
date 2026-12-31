# Project record · Spring 2027

All five units are built. Nothing has been imported into Canvas, tested in a student account or used in class yet.

## Current state

| Work | Built | Locally checked | Canvas or Canva tested | Teacher approved |
|---|---|---|---|---|
| Teacher decks for Units 1–5 with teacher notes | Yes | All pages read and viewed on December 30. Approved corrections saved December 30 | Click path and presentation mode not tested | No |
| Student copies for Units 1–5, page numbers match, no answers, links or notes | Yes | All pages read and viewed on December 30. Notes confirmed empty. Approved corrections saved December 30 | Dragging and student access not tested | No |
| Drag, sort, match and order activities in every unit | Yes | Cards sit above the drop boxes | Not tested in a student account | No |
| 20 graded quizzes and exams, 275 questions | Yes | Keys, scoring, TEKS and slide coverage checked | Not imported | No |
| 5 retakes, 125 questions | Yes | Keys, scoring, TEKS and slide coverage checked | Not imported | No |
| Full-course Canvas package, 5 modules, 270 pages, 25 unpublished quizzes | Yes | Structure, links, image descriptions and headings checked | Not imported | No |
| Live lesson guides, student activity PDFs and teacher PDFs | Yes | Yes | Not applicable | No |

All decks are new copies in the teacher's Canva account. The three original Unit 1 decks are unchanged. Edit links stay out of this repository.

## Audit revisions

- Revised stems or choices on 111 of 400 questions. The longest choice is correct on 80 of 346 questions with one longest option. The shortest is correct on 61 of 348 with one shortest option. Review both extremes in context.
- All 25 banks now have level labels. Checks use 3 foundational, 5 application and 2 analysis items. Exams and retakes use 6, 13 and 6. These are author labels. Actual difficulty needs student data.
- Unit 3 Check 3 separates legitimacy (14B) from changes in voting participation (14C). Unit 4 exam and retake Q23 both compare health coverage. Unit 5 exam Q24 distinguishes a sales change from an unknown posting trend.
- 64 of 73 standards carry item tags. Unit 5 Day 14 uses a chart, written limitation and spoken defense as ungraded practice for 19A and 20D. Count tags as coverage evidence only.
- Student tests are key-free. Teacher guides contain the keys, exam plans and talking points. Use the current PDFs. Earlier packages remain for recovery.
- The teacher approved the Canva corrections and they were saved to 12 of the 14 presentations on December 30, 2026. They cover the 55 debrief page numbers, 66 other teacher-note changes, the Unit 4 and Unit 5 slide corrections and Unit 1 readability. The Unit 2 and 3 student copies needed no changes. The saved versions were read again. All 115 note pages match the approved wording and page counts are unchanged. See private/canva/canva-review.md. The deck snapshots, Unit 4 Day 19 Canvas page, Unit 4 PDFs and full package now match the live slides.
- The full cartridge uses neutral numbered titles and keeps TEKS in item metadata, teacher keys and JSON. All 25 assessments are marked unpublished. The five retakes request exclusion. No district integration has been tested.

## Remaining tasks

1. Teacher tests the five Unit 1 Day 1 buttons in presentation mode. Page 2 to 3, page 3 A to 2 and B to 4, page 4 Back to 3 and Day 2 to 5.
2. Lock background art and fixed labels in Canva. Then test dragging, typing and separate copies with two student accounts and check text size on the smallest device.
3. Keep page 18 of Unit 1 teacher deck 2 off the projector. It is the founders key.
4. Set the GitHub repository to private. It was still public on December 30, 2026 and holds the tests and keys.
5. Import the full package into an empty Canvas sandbox. Test one retake and Skyward transfer with an authorized test record.
6. Confirm campus dates before setting deadlines.

## Remaining verification

Follow START_HERE.md for the Canva presentation routes, copy isolation, student preview, campus dates and authorized Skyward test. The Canva presentation requires a signed-in browser. Import only the full package in a blank sandbox. Do not duplicate the quizzes. Do not assume default weights or automatic replacement.

## Rebuild and check

Use Python 3, PyMuPDF, lxml, ReportLab and Open Sans Regular and Bold. Set FONT_DIR to the directory containing OpenSans-Regular.ttf and OpenSans-Bold.ttf if needed. Run from the repository root.

```sh
python3 tools/print_course.py
python3 tools/standards_map.py
python3 tools/build_full.py
python3 tools/check.py
python3 tools/verify_release.py
```

The first step also rebuilds the quiz ZIPs, current lesson pages and teaching guides. The Unit 1 original lesson pages come from the first 16 pages of the archived teacher PDF. The archive keys are excluded. Keep the older cartridges unchanged. Confirm each slide citation against the live deck after any Canva change.
