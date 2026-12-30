# The Unwritten Rules

High school Sociology · Spring 2027 · Grades 10–11 · 35 minutes daily

Start with [the teacher checklist](START_HERE.md) for Canvas, Canva, printing and grade replacement. See [CLAUDE.md](CLAUDE.md) for the development handoff. See [STATUS.md](STATUS.md) for the build and test record.

| Unit | Window | Slots | Status |
|---|---|---:|---|
| 1 · The Social Lab | Jan 5–27 | 16 | Built |
| 2 · The Culture Code | Jan 28–Feb 22 | 16 | Built |
| 3 · Becoming You | Feb 23–Mar 31 | 20 | Built |
| 4 · Unequal Ground | Apr 1–29 | 21 | Built |
| 5 · The Tipping Point | May 1–21 | 18 | Built. Compress to 15 weekdays. |

Each unit has teacher slides, a student copy, daily Canvas pages, three checks, an exam, a retake and printable PDFs. Testing in Canvas and in a student account is still to do.

## Working files

- [Semester plan](course/semester.json) contains daily prompts, selected TEKS, practice, exit questions and grade blueprints. The HTML map is a historical planning reference for teachers only.
- [Canvas page source](course/pages.json) contains the 270 native Canvas pages keyed by cartridge path. These are Canvas records with import tokens. Do not deploy a website.
- `private/canvas/Sociology_Full_Course.imscc` is the package to import. It holds all five units and 25 unpublished quizzes.
- Each `unit-N` folder has the student activity PDF and the live lesson guide with open-ended questions. Teacher PDFs with keys are in `private/teacher`.
- [Canva interaction plan](unit-1/canva-interactions.json) pairs each practice question with its exact slide, responses, reasoning and exit prompt.
- [Drag-and-drop activities](private/canva/drag-activities.md) lists every hands-on slide and its key.
- [TEKS list](course/teks.json) and the [course standards map](private/assessments/course-standards-map.md) show where each standard is taught and tested. Use the complete rebuild sequence in STATUS.md after editing any bank.
- Run `python3 tools/check.py` from the repository root. It also confirms that every quiz and test idea is on an earlier slide.

Use only one cumulative Canvas import in an empty test course. The full package and teacher files contain keyed assessments. The private/ directory is publicly readable. This package contains answer keys. Teacher Canva edit links and district Google document destinations have been omitted. No password or extraction is required.
