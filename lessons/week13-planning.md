# Week 13 final-day scope and reuse ledger

Updated 2 December 2026 under the instructor's final-class direction.

## User outcome

Thursday 3 December in TU103: point students to the Canvas final quiz opening
at 10:30 with a 30-minute attempt timer and an 11:05 hard stop, continue to
subject AMA at 11:05, explain the project
showcase contribution and reserve final remarks. Afternoon project support is
in V1102 and V1121. The instructor's completion instruction is:

> Your day is done when I merge your project's PR into the showcase-repo

The instructor corrected the hard stop to 11:05. The 10:30 opening is quiz
availability; each attempt lasts at most 30 minutes and must end by 11:05.
The run sheet and student materials distinguish these settings.

## Reuse before replacement

- Existing Week 13 teaching PR #16: observed head `c190702`; local production
  baseline `3882acf`. The only newer change was the optional 2 December news
  file, retained by fast-forward. It remains instructor reference, not quiz scope.
- Merge the delivered teaching main `b1b4784` into the isolated Week 13 branch,
  preserving the union of all thirteen registrations, navigation and existing
  material. The local merge is `bb31646`.
- Pair with PFAD Week 13 PR #16, baseline `7d8bb41`; merge delivered PFAD 2026
  `6f8b5f9`, preserving every companion and accepted runner fixes. The local
  merge is `5b8b1de`.
- Reuse the pinned `deckgen` v0.11.2 installation, existing title/agenda/content/
  code/statement layouts and `week13_figures.py` Canvas helpers. No renderer,
  presenter or dependency replacement is needed.
- Reuse the showcase's actual README and example from main `9b8c178`.
  Its supported source-only/default-art route, validation name and PR base are
  preserved. The contribution handout is `pfad/week13/SHOWCASE.md`.

## Content delta

The October draft's 22-slide diagnosis/revision sequence is no longer the
spine. Week 12 already supplied the delivered 53-slide course recap. Keep it
as the AMA reference, with no repeated SQL trace, networking retry puzzle or
aliasing exercise before the final assessment.

The new 18-slide sequence contains:

1. Welcome and final-day agenda.
2. Canvas access and the quiz pointer.
3. Subject AMA with a link to Week 12.
4. Live showcase/repository links and a readable three-step contribution diagram.
5. Existing card, branch/fork, YAML example, optional image/demo, PR/check/review.
6. Afternoon rooms and differentiated project support.
7. Existing Canvas/deadline/project policy reminder.
8. A final-remarks section and the instructor's exact closing line.

Showcase contribution is one PR per team. It is an explicitly requested
final-day checkpoint, not a new project weighting, technology requirement or
compulsory defence. The 6 December 2026, 23:59 HKT deadline and existing
Canvas repository submission remain in place.

## Owned files

Teaching: `deck/week13.py`, the showcase-flow addition in
`deck/week13_figures.py`, the Week 13 run sheet and this ledger, and the Week 13
registration/navigation/site card. Preserve all other accepted course material.
PFAD: `week13/README.md`, `week13/SHOWCASE.md` and the Week 13 index label.
Existing optional loop code and its two subprocess tests are retained.

## Verification

Before content edits, the integrated teaching baseline passed all 134 tests;
all thirteen registrations were present. The paired optional-loop checks passed
both tests. After authoring, run the existing Week 13 contract, full teaching
suite and exercise checks, paired tests, build all Week 13 exports, inspect
all eighteen slides and check the real contribution links. Keep privacy and
assessment boundaries intact. No live class, Canvas publication or student
showcase contribution is performed by this authoring task.
