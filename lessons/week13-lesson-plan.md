# Week 13: final quiz, subject AMA and project showcase

**Thursday 3 December 2026. Lecture: TU103. Afternoon tutorials: V1102 and V1121.**

The instructor's final-day direction supersedes the 29 October revision-heavy
plan. Use the Canvas quiz, then a subject AMA, the showcase contribution
briefing and a section for the instructor's final remarks. The separate
120-minute afternoon tutorial supports project fixes and the showcase PR.
No new technical practical or compulsory project defence is assigned.

## Confirmed quiz clock

The instructor corrected the hard stop to **11:05**. Quiz availability opens
at **10:30**, each attempt has a **30-minute timer**, and all attempts end by
**11:05 sharp**. Subject AMA begins at **11:05**. Submit before the attempt
timer expires or the hard stop, whichever comes first. The availability window
is 35 minutes; the attempt timer remains 30 minutes. Check the effective Canvas
settings against these confirmed times before class.

The quiz format is 40 single-answer MCQs, one point each, 40 total, 30 minutes,
open book. Follow the existing permitted-assistance instructions. The public
deck contains no graded questions, answer key or private package link. Canvas
is the assessment platform. The separate, ungraded subject AMA uses a
ClassPoint short-answer question with multiple submissions enabled, following
the Week 12 setup. Students may also ask aloud.

## Lecture route

Keep the final class within its 120-minute allocation. The relative budgets
include access and transitions around the 10:30 availability opening and the
11:05 hard stop; the AMA follows at 11:05:

| Part | Working budget | Slides and action |
| --- | --- | --- |
| Welcome and access | 5 minutes | 1-3: confirm Canvas access and explain the final-day sequence. |
| Final quiz | 30 minutes per attempt | 4: keep the quiz pointer visible; all attempts end by 11:05. |
| Subject AMA | 35 minutes | 5: begin at 11:05; open the ClassPoint short-answer question, answer questions from taught material and use the Week 12 recap selectively. |
| Showcase briefing | 25 minutes | 6-13: open the actual showcase and repository, show the existing card and explain the PR route. |
| Pause and afternoon handoff | 10 minutes | 14-16: rooms, support queues and unchanged project deadline. |
| Final remarks | 10 minutes | 17-18: protect space for the instructor's own closing remarks and exact completion instruction. |
| Flexible access/transition | 5 minutes | Absorb setup and transitions without extending a quiz attempt or deleting the closing section. |

The budgets total 120 minutes; opening, individual attempt duration and hard
close are separate constraints. Do not fill the session with the old diagnostic SQL,
network retry or object-aliasing sequences. Week 12 already provided the full
course recap; bring an example back only in response to a subject question.

## Showcase: authoritative source and class instruction

- Repository: https://github.com/sd5913/projects-2026
- Live gallery: https://sd5913.github.io/projects-2026/
- Reviewed contribution contract:
  https://github.com/sd5913/projects-2026/blob/9b8c1780630aea5dd8aef2c31fa8765db00e60dd/README.md
- Student steps: the paired `week13/SHOWCASE.md`, linked from its README.

Each team already has a card. The instructor's instruction is:

> Your day is done when I merge your project's PR into the showcase-repo

This is today's completion checkpoint. It does not replace the existing
Canvas repository submission, move the 6 December deadline or change the
40% project weighting and 25/50/25 idea/code/execution rubric.

### Demonstrate the actual contribution route

1. Find the existing `projects/*.yml` whose `repo` matches the team; keep `repo`
   unchanged. Start a branch from `main`; fork if repository Write is unavailable.
2. Edit title and a concise description of what a visitor can do. Add a public
   HTTPS `play`, `watch` or `download` link if available. Test it signed out and
   state any account, platform, camera or second-player requirement.
3. Optionally add a uniquely named lowercase JPG/PNG/WebP/AVIF under 2 MB to
   `assets/` on the same branch; set `image` and `image_alt`. Use permitted art.
4. Open one PR per team to `sd5913/projects-2026:main`. Check Files changed:
   only the team's YAML and optional thumbnail. Include the visitor link and
   anything needed to try it. Fork users select compare across forks.
5. Wait for **Validate cards and build**, fix feedback on the same branch and
   leave the merge to the instructor. A downloadable preview artifact is not
   the public showcase. After merge and Pages deployment, check the live card.

The README example uses Elemental Journey / `sd5913/No-Idea-project`; clearly
label it as an example. Other teams edit their own existing file. No public
demo yet: omit both `action` and `link` for a source-only card. No image: omit
both `image` and `image_alt` for default artwork. Do not require paid services,
a new engine or a particular app-store release. Credits are public; agree them
with the team and keep student IDs, credentials and private links out.

Do not change the showcase repository's permissions, protection rules, site
code or students' cards while explaining this route. The existing repository
contract and instructor review govern actual merges.

## Afternoon tutorials

The confirmed rooms are **V1102 and V1121**. Retain each group's existing
arrangements; no start time or tutor-to-room mapping has been supplied here.
The complete separate 120-minute route is in the paired PFAD README:

| Minutes | Activity |
| --- | --- |
| 0-15 | Triage and locate the existing showcase card. |
| 15-45 | Resolve startup/core blockers and prepare an honest visitor link. |
| 45-60 | Let a peer try the delivered version and check the card description. |
| 60-70 | Break; save work and release temporary resources. |
| 70-100 | Tutor support, targeted fixes and PR review responses. |
| 100-115 | README/build/access/credits and the final showcase contribution. |
| 115-120 | Check the PR status and respond to the precise remaining request. |

Help unfinished teams as well as working teams. Use their existing project and
smallest failing case; do not introduce a new installation exercise. The
instructor's merge is the stated completion checkpoint. Record subsequent
project fixes in the team's existing progress record and keep the Canvas
repository URL current.

## Final remarks

Slide 17 is a dedicated, uncluttered section for the instructor's own closing
remarks. Slide 18 carries the exact quoted completion instruction. Do not
invent a personal anecdote or a new assessment rule to fill that space.

## Verification and publication boundaries

Reuse the existing pinned Deckgen toolchain and course design. Build HTML,
PDF, plain and ClassPoint PowerPoint, preserve notes and inspect all slides
with overflow warnings enabled. Verify all existing week registrations and
navigation after merging the delivered course into this isolated draft.
The official presenter remains on the merged official checkout until the
instructor authorizes the Week 13 merge and update. Starting a local preview
must not start a remote class. No quiz import or student PR merge is performed
as part of authoring this lesson.
