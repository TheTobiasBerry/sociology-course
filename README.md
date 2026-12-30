# The Unwritten Rules

High school Sociology · Spring 2027 · Grades 10–11 · 35 minutes daily

Start with [CLAUDE.md](CLAUDE.md) for the working agreement and next task. See [STATUS.md](STATUS.md) for the build and test record.

| Unit | Window | Slots | Status |
|---|---|---:|---|
| 1 · The Social Lab | Jan 5–27 | 16 | Lessons, cases, assessments and teacher notes built. All 55 questions TEKS-tagged and matched to slides. Retake test built. Five drag-and-drop slides built and awaiting a student test. |
| 2 · The Culture Code | Jan 28–Feb 22 | 16 | Hub, three practice cases and pacing |
| 3 · Becoming You | Feb 23–Mar 31 | 20 | Hub, three practice cases and pacing |
| 4 · Unequal Ground | Apr 1–29 | 21 | Hub, three practice cases and pacing |
| 5 · The Tipping Point | May 1–21 | 18 | Hub, three practice cases and pacing. Compress to 15 weekdays. |

## Working files

- [Semester plan](course/semester.json) contains daily prompts, selected TEKS, practice, exit questions and grade blueprints. The HTML map is a historical planning reference for teachers only.
- [Canvas page source](course/pages.json) contains the 77 native Canvas pages keyed by cartridge path. These are Canvas records with import tokens. Do not deploy a website.
- [Unit 1 activity sheets](unit-1/Social_Lab_Activities.pdf) cover the 12 non-assessment lessons.
- [Canva interaction plan](unit-1/canva-interactions.json) pairs each practice question with its exact slide, responses, reasoning and exit prompt.
- [Unit 1 live lesson guide](unit-1/live-lesson-guide.md) gives open-ended questions and student-copy tasks for each lesson.
- [Drag-and-drop activities](private/canva/drag-activities.md) lists the Unit 1 slides and the plan for Units 2–5.
- [TEKS list](course/teks.json) and [questions by standard](private/assessments/standards-map.md) support tagging. Run `python3 tools/tag_quizzes.py` after editing questions.
- Run `python3 tools/check.py` from the repository root. It also confirms that every quiz and test idea is on an earlier slide.

Use only one cumulative Canvas import in an empty test course. The full package and teacher files contain keyed assessments. The private/ directory is publicly readable. This package contains answer keys. Teacher Canva edit links and district Google document destinations have been omitted. No password or extraction is required.
