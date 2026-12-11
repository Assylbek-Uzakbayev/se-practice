# TSIS #01 — Vibe-Coded Personal Website

**Course:** AI-Driven Software Engineering (Fall 2026, KBTU SITE)
**TSIS #01** (Teacher-Supervised Individual Study) · **8 points**, counted in the end-term mark ·
individual · AI-use level: **D (AI-integrated, disclosure required)**
**Deadline:** Friday 11 December 2026, 23:59 (Almaty) · **Defence:** Monday 7 December or Saturday
12 December, 11:00–14:00 (§17)

> **Build and publish your own personal website through a documented vibe-coding workflow**, and
> treat it as one engineering process: requirements, design, coding, testing, review and launch,
> each traceable to the next. The website is in **Kazakh, Russian and English**, works on desktop and
> mobile, and is live on a free **InfinityFree** subdomain over **HTTPS**.
>
> **A website that exists without verifiable engineering evidence is incomplete.** Most of the
> points are for the evidence: the requirements it was built from, the tests it passed, the AI
> suggestions you accepted and refused, and your own explanation of all of it at the defence.
>
> **Your choices, frozen once made:** the vibe-coding platform (Bolt.new or any other, free tokens
> only), the stack, and the assistant (record the **exact model**: "ChatGPT" is a tool, not a model;
> write `not displayed` if the tool hides it).

> **Work individually!** You remain responsible for every requirement, design choice, claim and line
> of submitted code.
> **"Do not copy! Both authors of Identical/very similar personal websites will be failed from
> course."** (course policy, the main lecturer's brief)

---

## 1. The idea

Every lab so far asked you to verify what an AI produced. Here the product is yours, public, and
about you: the AI writes much of the code, and you own every claim on every page. The process is
the one the course has taught, end to end, on one small real system:

```text
Requirements  →  Design  →  Coding  →  Testing  →  Launch
  FR, NFR,        sitemap,    a vibe-      12+ tests,     a public
  stories, AC     wireframes, coding       a review by    HTTPS URL,
                  UML         platform     an agent       in 3 languages
```

Each step leaves evidence in your repository, in five **checkpoints** (§4) you commit in order.
You work through them independently, and help is there whenever you would like it (§4).

"Slide N" in this README points into the main lecturer's TSIS brief, so the grader can trace every
rule to it. You need only this README.

---

## 2. Boundaries — read these before you write a single page

**What the website presents** (brief, slides 10 and 34–35): your education at KBTU and your major,
your previous high school, your interests, achievements, completed subjects or a learning portfolio
with accurate descriptions, hobbies and extracurricular activities, projects or evidence of skills,
your future study or career plans, a contact method and a short privacy statement.

**Truthful, and only what you are comfortable publishing** (slide 10):

- **Never publish** a private identifier (**your student ID included**), your home address, your
  phone number, your grades or your documents (certificates as files, ID cards, transcripts).
- **No student ID in the subdomain either.** The brief's example `YourStudentID.freedev.app` would
  publish one; choose a name such as `aigerim-portfolio`. The checker refuses a student ID anywhere
  in `site/` or in the public URL.
- **Ask permission** before publishing information or a photograph of another person (slide 20).
- **Contact:** a method that exposes no unnecessary personal data: a contact form, a professional
  e-mail, a LinkedIn or GitHub link (slide 21).
- **Authentication is optional** (slide 11). If you build a login, it must give real access control
  with a defined threat model; a cosmetic login page earns nothing. Private photos or sensitive
  content go only behind real authentication, or nowhere. Test credentials, if a login exists, are
  shown at the defence, **never committed**.
- **Animations are welcome.** Any CSS framework works on InfinityFree: Bootstrap, Tailwind CSS,
  Bulma, Materialize (slide 13).

**Money: none.** Use an **InfinityFree** account and a **free InfinityFree subdomain** (slide 12).
**Do not buy any host or domain.** A custom domain you already own is optional. Use the free tokens
of your vibe-coding platform; **do not buy a subscription** (slide 46).

**Languages** (slides 7–8): complete **Kazakh, Russian and English** versions. More languages
(Japanese, Chinese, French, Turkish, Italian…) are welcome, not required. **If your native language
is neither Kazakh nor Russian, your mother tongue may replace one of them** (German, Tatar,
Karakalpak, Ukrainian, Uyghur, Uzbek…): say so in §1 of the report.

---

## 3. What you hand in

By the deadline, your branch `tsis-01` must contain:

```
tsis-01/
├── README.md                  # this file (read-only)
├── report.md                  # THE report (his 01_Report): fill in all 10 sections
├── ai-evidence.md             # his 03_AI_Evidence: 6+ exchanges, exact prompts, complete responses
├── AI_USAGE.md                # AI disclosure
├── submission.yml             # his 04_Demo.txt, as facts: URL, final commit, tag, counts
├── site/                      # his 02_Source: the released source of the website
│   ├── README.md              #   what it is, how to run and deploy it, licences of reused parts
│   ├── AGENTS.md              #   or CLAUDE.md / .cursorrules / an equivalent instruction file
│   └── <the source>           #   index.html / index.php, or the project with its package.json
├── design/                    # Task 3
│   ├── wireframe-desktop.png  #   low-fidelity wireframes (or .jpg, .svg, a PlantUML salt .puml)
│   ├── wireframe-mobile.png
│   └── <diagrams>.puml / .mmd #   a use-case or sequence diagram, a component or class diagram
├── evidence/                  # screenshots of the DEPLOYED site (Tasks 5, 8)
│   ├── launch-desktop.png     #   the public URL in a desktop window
│   ├── launch-mobile.png      #   the public URL at phone width
│   └── lang-kk.png, lang-ru.png, lang-en.png   # one per language (lang-<code> for a mother tongue)
└── tests/
    ├── check_tsis.py          # provided checker: do not edit
    └── validate_submission.py # provided validator: do not edit
```

**Where you build is your choice; what you release goes in `site/`.** The brief allows a GitHub
repository or the vibe-coding platform's own (slide 25). Develop in Bolt.new, in another platform or
in your own repository, but **copy the source into `tsis-01/site/` at every checkpoint** and commit
it: that branch is the repository the grader reads. Download the project as a zip from the platform
if it has no git, unzip it into `site/`.

**Never commit** `node_modules/`, a `.env` file, a nested `.git` folder, any key, password or token,
or a hosting or e-mail account's credentials (slide 44). `site/` stays under 25 MB: compress your
photographs.

---

## 4. The plan: five checkpoints, then the defence

The five checkpoints come **in this order**, with no dates of their own: commit and push each one as
soon as it is ready. Only CP5 has a date, the deadline.

| Checkpoint | What must be in your PR (brief, slide 48) |
| --- | --- |
| **CP1 Requirements** | §2 (scope, FR, NFR, stories, criteria, backlog), §3 (content inventory, public / private / omitted) |
| **CP2 Design** | §4: sitemap, wireframes, UML, architecture, the multilingual plan |
| **CP3 Prototype** | a first deployed or local version in `site/`, §5 (the first prompt and output), the risks you see |
| **CP4 Quality** | §6–§8: translations, traceability, executed tests, defects, the agentic review, corrections |
| **CP5 Launch** | §9–§10: the public URL, final evidence, the reflection. **Due Friday 11 December, 23:59: the deadline.** |

**At CP1, open the pull request** `tsis-01 → main` (a draft PR is fine), and push each checkpoint as
one or more commits whose message starts `tsis-01: CP<n>`. In §2.5 record, for each checkpoint, what
you changed since the previous one. **You work through the checkpoints independently.** If you would
like advice on any step, or on how to do it better, send me a direct message in Teams with your PR
link; I will be glad to help. A checkpoint is not marked on its own, but the work it asks for is in
the criteria.

**The defence** (slides 48 and 50): about five minutes, in my office hours, **11:00–14:00**.

- **Monday 7 December** — for everyone who is **already done**: launched, all ten sections filled,
  turned in by **Sunday 6 December, 23:59**. If you defend on 7 December, what you defend is what is
  graded: do not push to `tsis-01` after it.
- **Saturday 12 December** — for everyone else.

You open the public URL, switch all three languages, show the phone-width layout, and answer
questions about your code, architecture, AI-assisted decisions, security choices and remaining
limitations. **A task you cannot explain scores zero.** A TSIS not defended is not graded.

---

## 5. Task 1 — requirements baseline and Agile plan → `report.md` §2

**Before you generate any code** (slide 18):

1. **The baseline** (§2.1): target audience, user goals, scope, constraints, risks, exclusions.
2. **At least 8 functional requirements** FR-01… and **at least 6 non-functional requirements**
   NFR-01… (§2.2). Give each NFR a quality, and cover all seven between them: **responsiveness,
   usability, accessibility, privacy, security, performance, maintainability** (one NFR may name two).
3. **At least 6 user stories** US-01… with **Given / When / Then** acceptance criteria AC-01… (§2.3).
   IDs are stable: never renumber after CP1.
4. **A small prioritized backlog** (§2.4) worked in **at least two iterations**.
5. **The checkpoint record** (§2.5): for CP1–CP5, the date, the commit, and what changed since the
   previous checkpoint (and after any answer you got from me).

## 6. Task 2 — content, privacy and ethics → `report.md` §3

1. **A content inventory for all three languages** (§3.1, slide 20): every page section, photograph,
   icon, certificate or external item, with its **source and owner** and its licence or permission.
2. **Classify each personal detail** (§3.2): `public`, `private` or `omitted`. At least one is
   `omitted`: there is always something you decided not to publish. Permission noted for anything
   about another person.
3. **A privacy and ethical risk assessment** (§3.3, slide 21), five rows: oversharing, copyright,
   false claims, bias in generated text, account security.
4. **The contact method** (§3.4), and why it exposes nothing unnecessary.

## 7. Task 3 — software design and UML → `report.md` §4, `design/`

1. **A sitemap** (§4.1) and **low-fidelity wireframes for desktop and mobile** (`design/wireframe-desktop.*`,
   `design/wireframe-mobile.*`): a photo of a paper sketch, a drawing tool export, or PlantUML salt.
2. **Two diagrams in editable PlantUML or Mermaid source** in `design/` (slide 22): **one use-case or
   sequence diagram** and **one component or class diagram** (`.puml`, `.mmd`, or a `.md` with a
   ` ```mermaid ` block). A picture alone is not editable source.
3. **The architecture** (§4.3): the page or component structure, the navigation, the
   **language-switching mechanism**, the storage approach.
4. **At least two design decisions with their trade-offs** (§4.4).
5. **Every reused component identified and licensed** (§4.5): a template, a CSS framework, an icon
   set, a font, a library. "None" only if true.

## 8. Task 4 — vibe-coded implementation → `report.md` §5, `site/`

1. **Generate the first version from your requirements and design** (slide 24), with the assistant of
   your vibe-coding platform. **Save the exact initial prompt** (§5.1) and **commit the first usable
   output unchanged** into `site/`: `tsis-01: first AI output, unchanged`. Its hash goes in §5.1.
2. Build **semantic HTML, maintainable CSS and appropriate JavaScript or PHP**. Keep content separate
   from presentation where practical: the texts of the three languages in their own files or
   objects, not repeated in three copies of every page.
3. **`site/README.md`** and **`site/AGENTS.md`** (or an equivalent instruction file: `CLAUDE.md`,
   `.cursorrules`, `.github/copilot-instructions.md`) describing the **scope, commands, conventions
   and acceptance criteria** (slide 25).
4. **Clean up** (§5.2, slide 25): inspect the generated files and dependencies; remove unused code,
   placeholder text ("Lorem ipsum", "John Doe"), fabricated claims (an award you did not win, a
   project you did not do), exposed secrets and unnecessary packages. Say what you found and removed.

## 9. Task 5 — the three-language experience → `report.md` §6

1. **Complete Kazakh, Russian and English versions** of all essential content, navigation labels,
   buttons, validation messages and page metadata (slide 26). §6.1 lists each essential element in
   all three.
2. **A language switch on every main page**, and the visitor never gets lost: switching keeps them on
   the same page. Consistent structure and terminology across translations.
3. **Declare the page language** (`<html lang="kk">`, `lang="ru"`, `lang="en"`) and **UTF-8**, and check
   the Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) and Cyrillic **on the deployed site** (slide 27).
4. **Review the translations yourself** (§6.2). Automated translation may assist; untranslated or
   misleading text counts as an incomplete requirement.

## 10. Task 6 — testing, security and quality → `report.md` §7

1. **A traceability table** (§7.1, slide 28): **every** acceptance criterion of §2.3 → the test(s) →
   the result.
2. **Execute at least 12 tests** (§7.2), covering all nine: **navigation, language switching,
   responsive layout, links, forms, accessibility, browser compatibility, error handling,
   deployed-site checks**. PASS or FAIL, as observed.
3. **Automated checks where suitable** (§7.3): Lighthouse, the W3C validator, axe, a link checker.
   Paste what they reported.
4. **Manual user testing with at least one other person** (§7.4, slide 29): what they tried, what
   they found, what you corrected. Name their role ("a classmate"), not their name.
5. **Security and dependability** (§7.5): HTTPS, input validation, secret handling, authentication
   (or `none`), graceful failure (a broken image, a failed form), backup of the source files.

## 11. Task 7 — repository, AI workflow and agentic code review → `report.md` §8, `ai-evidence.md`

1. **At least 6 meaningful AI exchanges** in `ai-evidence.md` (slide 30), one or more for each of
   **planning, implementation, testing, debugging, refactoring and review**: the tool and the model
   (when visible), the date, the **exact prompt**, the **complete response**, and your evaluation
   (slide 44).
2. **Context engineering** (§8.1): give the assistant your requirements, a repository map, the
   constraints and the relevant files, not a vague prompt. Say what each prompt received.
3. **Ask an agent to review the code** (§8.2, slide 31) against your **requirements, security,
   accessibility and maintainability**. Verify every important finding yourself.
4. **Document at least 3 accepted suggestions, 1 corrected suggestion and 1 rejected suggestion**
   (§8.3), each with your reason and the evidence.

## 12. Task 8 — deployment, launch and reflection → `report.md` §9–§10

1. **Create an InfinityFree account and a free subdomain**, upload the release through the File
   Manager or FTP, and **use the HTTPS version** (slide 32). Issue the free SSL certificate in the
   control panel; it can take a while, so do it before CP3.
2. **Test the public URL after deployment** (§9.2): every language, every navigation path, every
   asset, every form, the mobile layout, **in the hosted environment**.
3. **Tag the release** (`git tag tsis-01-release && git push origin tsis-01-release`) and record
   the **public URL, the final commit, the tag, the launch date, screenshots and any hosting
   limitations** (§9.1, slide 33). Screenshots in `evidence/` (§3 above).
4. **The reflection** (§10): **400–600 words, in your own words, without the assistant**: what changed
   from the first prompt to launch, what you verified, the remaining limitations, the next
   improvement.

---

## 13. Check your work

From inside `tsis-01/`:

```text
python tests/check_tsis.py
python tests/validate_submission.py
```

The checker runs 26 checks. **It never runs your website, never opens your URL and never judges its
quality.** It reads files:

| Checks | What they look at |
| --- | --- |
| **W1–W6** | `site/`: an entry page and a README (W1); clean: no `.env`, `node_modules`, nested `.git` or key-like string, under 25 MB (W2); no student ID or phone number in `site/` or the public URL (W3); `AGENTS.md` or an equivalent covering scope, commands, conventions, acceptance criteria (W4); English and two more languages declared, Kazakh and Russian unless §1 names a mother tongue (W5); UTF-8, a page title, an `alt` on every image (W6). |
| **D1–D2** | `design/`: a use-case or sequence diagram and a component or class diagram as PlantUML or Mermaid source (D1); desktop and mobile wireframes (D2). |
| **E1–E2** | `evidence/`: launch screenshots, desktop and mobile (E1); one per language (E2). |
| **A1** | `ai-evidence.md`: 6+ complete exchanges covering the six phases. |
| **L1–L15** | The report: setup (L1), baseline, FR and NFR (L2), stories and criteria (L3), backlog and checkpoints (L4), content and privacy (L5), design (L6), the first prompt and the clean-up (L7), translations (L8), traceability (L9), twelve tests in nine categories (L10), automated and user testing (L11), security and dependability (L12), context, review and the 3 / 1 / 1 suggestions (L13), the launch record and deployed checks (L14), the reflection, 400–600 words (L15). |

The first run on the untouched folder gives `0 PASS · 18 FAIL · 8 ERROR`. That is the intended start.

**A FAIL you report and explain costs you nothing extra. One you hide costs the whole criterion.** List
every FAIL or ERROR you keep in `submission.yml` `known_fails` and explain it in §9.3.

## 14. The declaration — `submission.yml`

Facts only: the public URL, the final commit, the tag and the counts, as his `04_Demo.txt` asks.
**No credentials of any kind.** `checker.commit` is the commit you ran the checker at; the numbers
are re-run at the last commit of your pull request, and numbers that do not match cost the
*Repository, AI workflow & review* criterion.

## 15. Submit

1. Push the branch: `git push -u origin tsis-01`, and the tag: `git push origin tsis-01-release`.
2. The Pull Request `tsis-01 → main` in your own repository (open since CP1). Title: `TSIS 01 —
   Personal Website`. Write the description in the fixed shape from `SETUP.md` §4, with the public
   URL in its first line.
3. **Leave the PR open. Do not merge it.**
4. In the Teams assignment *TSIS 01*: **+ Add work → Link → paste the pull request URL**, and Turn in.

The brief asks for an e-mail with four files. **That does not apply to our groups.** The PR holds the
report, the source, the AI evidence and the demo facts.

**Deadline:** Friday 11 December 2026, 23:59 (Almaty). Late submissions follow the course policy.

---

## 16. Grading — 8 points, 8 criteria × 1 point

Each criterion is one of the brief's eight tasks (slide 17). **Every level is subject to the defence:
a task you cannot explain scores zero.**

| # | Criterion | Full 1 | Half 0.5 | Zero |
| --- | --- | --- | --- | --- |
| 1 | **Requirements & Agile plan** | Baseline written before code; 8+ FR and 6+ NFR covering the seven qualities; 6+ stories with Given/When/Then criteria and stable IDs; a prioritized backlog in 2+ iterations; checkpoints recorded with what changed | A quality missing, criteria not testable, or one iteration | Written after the code, or missing |
| 2 | **Content, privacy & ethics** | A full inventory with sources and owners; every personal detail classified; permissions; the five risks assessed; a safe contact; nothing private published | One risk unassessed, or a source missing | A private identifier, phone, address, grades or documents published, or someone else's photo without permission |
| 3 | **Design & UML** | Sitemap; desktop and mobile wireframes; both diagrams in editable source; architecture including language switching; 2+ decisions with trade-offs; reuse licensed | A diagram as a picture only, or a trade-off missing | Missing, or drawn after the fact to match the code |
| 4 | **Vibe-coded implementation** | The initial prompt and first output preserved; semantic HTML, maintainable CSS, content apart from presentation; README and AGENTS.md; clean-up documented | Placeholder or unused code left, or the instruction file thin | No preserved first output, or code you cannot explain |
| 5 | **Three-language experience** | Kazakh, Russian and English complete, including navigation, buttons, validation messages and metadata; a switch on every page that keeps the page; `lang` and UTF-8 correct on the deployed site; translations reviewed | A page, a message or metadata untranslated | One language missing, or machine text left unreviewed |
| 6 | **Testing, security & quality** | Every criterion traced to a test; 12+ executed tests in the nine categories; automated checks; a user test with another person; defects corrected; HTTPS, validation, secrets, failure and backup reviewed | A category missing, or results not shown | Tests not executed, or results invented |
| 7 | **Repository, AI workflow & review** | 6+ complete exchanges across the six phases with exact prompts and full responses; context engineering; an agentic review verified; 3 accepted, 1 corrected, 1 rejected with reasons; `tsis-01` branch with meaningful commits and checkpoints; open PR; `submission.yml` validating | An exchange incomplete, or a suggestion without evidence | Committed to `main`, PR merged, fabricated exchanges, **or declared checker numbers that don't match the re-run** |
| 8 | **Deployment, launch & reflection** | Live on an InfinityFree subdomain over HTTPS; every language and path checked there; release tagged; URL, commit, date, screenshots and limitations recorded; a 400–600-word reflection in your own words | A deployed check missing, or a generic reflection | Not deployed, not HTTPS, or a reflection written by the assistant |

**A FAIL you report and explain costs you nothing extra. One you hide costs the whole criterion.**
Your platform, your stack and your assistant never affect the mark; a paid plan used against the
brief does.

**Parts you write yourself.** The requirements, the privacy classification, the design decisions,
the test verdicts, the review decisions and the reflection are your judgement. A part handed to the
assistant scores Not met, disclosed or not; a fabricated exchange, test or claim scores Not met.

**Not accepted (0 for the TSIS):** a file upload or an e-mail instead of a pull-request link · a
report that is not in `tsis-01/report.md` · a merged PR, a repository link or a branch with no PR ·
no defence · fabricated prompts, responses, tests or claims · credentials committed anywhere.

---

## 17. FAQ

**Bolt.new runs out of free tokens.** Download the project, continue in another free platform or by
hand in your editor, and say so in §5 and `ai-evidence.md`. Do not buy tokens.

**My stack is React / Vite.** InfinityFree serves static files and PHP: run the build, upload the
built `dist/` folder, and keep the **source** (not `dist/`, not `node_modules/`) in `site/`. Say so in
`site/README.md`.

**InfinityFree's SSL is still pending.** Issue it early (before CP3). If it is still pending at CP5,
say so in §9.1 with a screenshot of the panel; an HTTP-only site is a deployed check that fails.

**Can a classmate test my site?** Yes, that is §7.4. Can a classmate's site look like mine? No: see
the box at the top.

**Can I use a template?** Yes, if its licence allows it and §4.5 names it with the licence. The
content, the structure decisions and the three languages are still yours.

**I do not want to publish a photo of myself.** Then do not. Nothing in the brief requires one.

**Where does the grader run my site?** At your public URL, during the defence. The checker reads files
and runs nothing.
