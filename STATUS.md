# Project record · Spring 2027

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

## Audit revisions

- Revised stems or choices on 111 of 400 questions. The longest choice is correct on 80 of 346 questions with one longest option. The shortest is correct on 61 of 348 with one shortest option. Review both extremes in context.
- All 25 banks now have level labels. Checks use 3 foundational, 5 application and 2 analysis items. Exams and retakes use 6, 13 and 6. These are author labels. Actual difficulty needs student data.
- Unit 3 Check 3 separates legitimacy (14B) from changes in voting participation (14C). Unit 4 exam and retake Q23 both compare health coverage. Unit 5 exam Q24 distinguishes a sales change from an unknown posting trend.
- 64 of 73 standards carry item tags. Unit 5 Day 14 uses a chart, written limitation and spoken defense as ungraded practice for 19A and 20D. Count tags as coverage evidence only.
- Student tests are key-free. Teacher guides contain the keys, exam plans and talking points. Use the current PDFs. Earlier packages remain for recovery.
- Teacher notes for 55 debriefs and the revised slides for Unit 4 page 23 and Unit 5 page 48 were checked in Canva draft content. Verify the saved originals before distribution. The repository snapshots contain the target wording.
- The full cartridge uses neutral numbered titles and keeps TEKS in item metadata, teacher keys and JSON. All 25 assessments are marked unpublished. The five retakes request exclusion. No district integration has been tested.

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
