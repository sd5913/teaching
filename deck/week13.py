"""Thursday 3 December 2026: final quiz, AMA, project showcase and final remarks."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import week13_figures as F
from deckgen import Figure, Slide, T, INK, MUTED, WHITE, attach_reports
from deckgen.layouts import agenda, code_panel, content, question, statement, title

EYE = 'SD5913 / THURSDAY 3 DECEMBER 2026'
COMPANION_PIN = 'a8a32111d08bcc934d5ce2d95f8a985894f4a277'
COURSE = f'https://github.com/sd5913/pfad/blob/{COMPANION_PIN}'
PRACTICAL = f'{COURSE}/week13/README.md'
GUIDE = f'{COURSE}/week13/SHOWCASE.md'
SHOWCASE = 'https://github.com/sd5913/projects-2026'
GALLERY = 'https://sd5913.github.io/projects-2026/'
SHOWCASE_SOURCE = f'{SHOWCASE}/blob/9b8c1780630aea5dd8aef2c31fa8765db00e60dd/README.md'
RECAP = 'https://sd5913.github.io/teaching/week12/'
S = []


def page(label, heading, lines, notes):
    S.append(content(label, heading, lines, body_size=44, notes=notes))


def diagram(heading, figure, notes):
    svg, png = figure
    slide = Slide(bg=WHITE, title=heading, notes=notes)
    slide.chrome = False
    slide.els = [T(80, 24, 1760, 32, EYE, 'monomed', 22, MUTED),
                 T(80, 76, 1760, 80, heading, 'xbold', 60, INK),
                 Figure(80, 170, 1760, 792, svg, png)]
    return slide


S.append(title(EYE, 'The final class',
    'Canvas quiz / subject AMA / project showcase',
    notes='Welcome the class in TU103. The final class is Thursday 3 December. '
    'Use Canvas for the quiz, then take subject questions, explain the showcase '
    'contribution and leave space for final remarks. Afternoon project support '
    'takes place in V1102 and V1121. This is the final support day, not a new '
    'technical practical.'))
S.append(agenda(EYE, [
    'Canvas quiz / opens 10:30 / closes 11:05',
    'Subject AMA at 11:05',
    'Your project in the class showcase',
    'Final remarks',
    'Afternoon project support / V1102 and V1121',
], notes='Orient students to the final-day sequence. Quiz availability opens at '
    '10:30, with a 30-minute attempt timer and a hard stop at 11:05. The subject '
    'AMA follows at 11:05. The showcase briefing leads into the afternoon '
    'support session. Keep final remarks separate from procedural instructions.'))
page('FINAL QUIZ / CANVAS', 'Open the final quiz in Canvas', [
    'Canvas > SD5913 > Quizzes > Final quiz',
    '40 single-answer questions / 40 marks / 30 minutes',
    'Open book. Follow the instructor\'s permitted-assistance rules.',
    'Submit before your timer ends or 11:05, whichever comes first.',
], 'Use the actual published course quiz rather than a ClassPoint activity. '
    'The final uses 40 single-answer MCQs worth one point each and a 30-minute '
    'attempt timer. Availability opens at 10:30 and closes at 11:05, so later '
    'starts do not extend the hard stop. The quiz is open book. No graded '
    'questions, answer keys or '
    'new assistance policy belong in this public deck. Help with access before '
    'students begin; Canvas supplies the effective attempt and availability settings.')
S.append(statement('Final quiz\nOpens at 10:30\n30-minute timer\nHard stop at 11:05',
    eyebrow_text='CANVAS / TU103',
    notes='Keep the quiz pointer visible while students work. Follow the actual '
    'Canvas attempt timer: 30 minutes sharp. Submit before the timer expires '
    'or the 11:05 hard stop, whichever comes first. Availability opens at '
    '10:30; that does not make the 35-minute availability window a 35-minute '
    'attempt. Advance to the subject AMA at 11:05.'))
S.append(question('short_answer', 'Ask me anything.',
    eyebrow_text='SUBJECT AMA / 11:05', size=112,
    hint='Questions about the subject material. Ask aloud or send a question.\n'
    f'[Return to the Week 12 recap]({RECAP})',
    cp={'type': 'short_answer', 'hide_names': False, 'multiple': True},
    notes='Take questions at 11:05 after the quiz has closed. Use the delivered Week 12 recap '
    'and original course examples as references, without repeating the entire '
    'course review. Open the ClassPoint short-answer activity for students to '
    'send subject questions; multiple submissions are enabled. Spoken questions '
    'and small examples are welcome too. This is an ungraded lecture activity. Keep private '
    'code, student data and quiz responses off the public screen. Leave time for '
    'the showcase briefing and the instructor\'s final remarks.'))
page('PROJECT SHOWCASE / 2026', 'Give someone a way to try your work', [
    f'[Browse the class showcase]({GALLERY})',
    f'[Open sd5913/projects-2026]({SHOWCASE})',
    'Each team already has a card. Update your existing one.',
    'One pull request per team.',
], 'Open the actual live gallery and repository. The showcase hosts project '
    'cards, while each team hosts its own demo, recording or download. A source-only '
    'card is supported when no public demo is available yet. Follow the repository\'s '
    f'contribution contract: {SHOWCASE_SOURCE}. Each team contributes one PR, '
    'not a separate new repository or a PR per student.')
S.append(diagram('Your card, reviewed and published', F.showcase_flow(),
    notes='Follow the arrows: edit the existing team YAML and optional thumbnail '
    'on a branch; open a pull request to the class repository main; respond to '
    'validation and review; the instructor merges. Pages publishes the merged '
    'cards. A green check alone does not satisfy the instructor\'s stated '
    f'completion checkpoint. Source: {SHOWCASE_SOURCE}.'))
page('SHOWCASE / 1 / YOUR BRANCH', 'Find your team\'s existing card', [
    f'[Open the projects folder]({SHOWCASE}/tree/main/projects)',
    'Find the YAML file whose repo matches your project.',
    'Keep repo unchanged. Edit only your team\'s card.',
    'Branch from main; use a fork if you cannot create a branch here.',
], 'The repository already contains the team cards. Find the project by its repo '
    'field rather than creating a duplicate. Create a topic branch such as '
    'your-project/showcase from main. Students with Write access can branch in '
    'the repository; otherwise use Fork and work in a branch there. All steps '
    f'can be completed in GitHub\'s browser UI. Source: {SHOWCASE_SOURCE}.')
S.append(code_panel('SHOWCASE / 2 / TITLE, DESCRIPTION AND LINK',
    'Tell a visitor what they can do', [
    'repo: sd5913/No-Idea-project',
    'title: Elemental Journey',
    'description: Reshape a puzzle world using four elements.',
    'action: play',
    'link: https://sd5913.github.io/No-Idea-project/',
], lang=None, caption='Example from the showcase README. Edit your own team\'s file.',
    notes='This is the actual example in the showcase README, not a file every '
    'team should copy unchanged. Keep the team repo field and write a concise '
    'description of the interaction. action accepts play, watch or download '
    'with a public HTTPS link. Test it while signed out, and mention required '
    'accounts, devices, platforms or a second player in the description. '
    f'Source and schema: {SHOWCASE_SOURCE}.'))
S.append(code_panel('SHOWCASE / 3 / OPTIONAL THUMBNAIL',
    'Use artwork you can share', [
    'image: assets/elemental-journey.webp',
    'image_alt: A tiny explorer on a jungle pathway.',
], lang=None, caption='JPG, PNG, WebP or AVIF / under 2 MB / unique lowercase filename',
    notes='Upload the optional image to assets on the same working branch, using '
    'Add file > Upload files. Set the exact relative path and alt text. Use a '
    'unique lowercase filename based on the project. The image must be under '
    '2 MB and in an accepted format. Publish only artwork the team may share. '
    'Optional credits are public: agree them with the team and exclude student '
    f'IDs, private links and credentials. Source: {SHOWCASE_SOURCE}.'))
page('SHOWCASE / OPTIONAL MEDIA', 'Keep the card honest', [
    'No public demo yet? Omit both action and link.',
    'No thumbnail? Omit both image and image_alt.',
    'The card can link to your source with default artwork.',
    'State what is available and what a visitor needs.',
], 'The showcase supports source-only cards and default artwork. Do not invent '
    'a playable link or turn a video into a claim that the visitor can interact '
    'with the project. Missing optional media does not require another paid '
    'service or an app-store release. Keep any prerequisites in the description. '
    f'Source: {SHOWCASE_SOURCE}.')
page('SHOWCASE / 4 / PULL REQUEST', 'Propose your team\'s update', [
    'Base: sd5913/projects-2026 : main',
    'Compare: your working branch, or your fork\'s branch.',
    'Files changed: only your YAML and optional thumbnail.',
    'Include a demo link if available, plus any requirements.',
], 'Use Pull requests > New pull request. If working in a fork, choose compare '
    'across forks and select the correct head fork and branch. Check the base '
    'repository and main branch. Use a title such as Update showcase card: '
    'Elemental Journey. Review Files changed so no other team\'s card or shared '
    'site file is included. One team, one PR. '
    f'Full browser instructions: {SHOWCASE_SOURCE}.')
page('SHOWCASE / 5 / CHECKS AND REVIEW', 'Keep working in the same PR', [
    'Wait for Validate cards and build.',
    'Fix failures or review feedback on the same branch.',
    'Leave the merge to the instructor.',
    'After merge and Pages deployment, check your live card.',
    f'[Complete contribution guide]({GUIDE})',
], 'A new commit on the same branch updates the existing PR. The workflow\'s '
    'showcase-preview artifact is downloadable evidence, not a public deployment. '
    'The instructor checks the card, permitted artwork, credits and visitor '
    'link before merging. The live showcase updates after the Pages deployment. '
    'The instructor\'s merge is today\'s completion checkpoint. '
    f'Source: {SHOWCASE_SOURCE}.')
S.append(statement('V1102 + V1121', eyebrow_text='AFTERNOON TUTORIALS / PROJECT SUPPORT',
    notes='The instructor confirmed both afternoon tutorial rooms. Use V1102 '
    'and V1121 for project support. Confirm the correct room with your tutorial '
    'group or tutor; no new start time or tutor-to-room assignment is asserted here.'))
page('AFTERNOON / PROJECT SUPPORT', 'Bring the version someone else can try', [
    'Your project, current README and showcase card or open PR.',
    'If blocked: show the smallest failure and what you tried.',
    'If it works: let a visitor try it without coaching.',
    'Respond to review, fix the next issue and check again.',
    f'[Final support guide]({PRACTICAL})',
], 'Support includes teams that cannot start, teams with a broken core interaction '
    'and working teams ready for a fresh visitor. Preserve existing work and use '
    'the team\'s documented setup. No new technical practical, model download '
    'or instructor login is needed. Prioritize a working interaction and an '
    'honest showcase card, then address the next small improvement. The paired '
    'Week 13 guide gives the full separate two-hour tutorial route.')
page('FINAL PROJECT / EXISTING DEADLINE', 'Keep your final delivery accessible', [
    'Public team repository owned by sd5913.',
    'Check the repository URL submitted in Canvas.',
    'Deadline: Sunday 6 December 2026, 23:59 HKT.',
    'Project: 40% / rubric: 25% idea, 50% code, 25% execution.',
], 'Today\'s showcase-card PR and merge checkpoint do not move the existing '
    'group-project deadline or replace the Canvas project-repository submission. '
    'Keep teammate Write access, a reproducible README, credits and known limits. '
    'GitHub Projects remains recommended; an equivalent accessible progress '
    'record is valid. No new course-grade weighting or compulsory defence is '
    'introduced. Source: PFAD assignments/group-project.md.')
S.append(statement('Final remarks', eyebrow_text='SD5913 / THE FINAL CLASS',
    notes='Reserve this section for the instructor\'s own closing remarks. Pause '
    'the procedural briefing and address the class before returning to the '
    'afternoon project support and today\'s completion checkpoint.'))
S.append(statement('Your day is done\nwhen I merge your project\'s PR\ninto the showcase-repo',
    eyebrow_text='TODAY / THE INSTRUCTOR\'S MERGE', size=104,
    notes='Instructor\'s exact closing instruction: Your day is done when I '
    'merge your project\'s PR into the showcase-repo. Students should keep '
    'working with their team and tutors until the instructor has reviewed '
    'and merged their showcase contribution. This describes today\'s completion '
    'checkpoint; retain the existing final-project deadline and Canvas route.'))
attach_reports(S, HERE / 'week13-reports.json')
DECK = dict(title='SD5913 / Week 13 / Final class and project showcase',
            pdf='SD5913-week13.pdf', slides=S)
