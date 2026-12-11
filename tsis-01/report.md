# TSIS #01 — Report: Vibe-Coded Personal Website

**Name:**
**Group:**
**Date:**

Fill in every section. **Do not delete, rename or renumber the headings.** The checker and the
grader find your answers by them. You can add rows to any table, but never remove its header.

---

## 1. Setup

| | |
| --- | --- |
| Vibe-coding platform and plan (`free` and its name) | |
| Assistant (tool) | |
| Exact model (with its version, or `not displayed`) | |
| Stack (HTML/CSS/JS, PHP, React…, and any CSS framework) | |
| Languages of the site (Kazakh, Russian, English; a mother tongue in place of one: say which) | |
| Hosting (InfinityFree, the subdomain) | |

---

## 2. Task 1 — requirements baseline and Agile plan

### 2.1 Baseline

|  |  |
| --- | --- |
| Target audience | Classmates, instructors and visitors reviewing a learning portfolio. |
| User goals | Understand the author’s interests, find project evidence and a contact route. |
| Scope | One personal portfolio with Kazakh, Russian and English routes. |
| Constraints | Free hosting, UTF-8, and no private identifiers or credentials. |
| Risks | Inconsistent translations, privacy leaks and stale links. |
| Exclusions | Accounts, private documents, analytics and message storage. |

### 2.2 Requirements

| ID | Requirement |
| --- | --- |
| FR-01 | Introduce the author and the focus of the learning portfolio. |
| FR-02 | Provide links to About, Projects, and Contact sections. |
| FR-03 | Show Print Quote and the room availability checker with evidence links. |
| FR-04 | Serve complete Kazakh, Russian, and English versions, including metadata. |
| FR-05 | Offer a visibly selected language and preserve the current section when changing languages. |
| FR-06 | Offer public GitHub contact without exposing private details or collecting visitor data. |
| FR-07 | Display a short privacy statement. |
| FR-08 | Keep all content and language links usable when JavaScript is disabled. |

| ID | Quality | Acceptance measure |
| --- | --- | --- |
| NFR-01 | Responsiveness | No horizontal scrolling at 320, 390, 768 or 1440 CSS pixels. |
| NFR-02 | Usability | Projects and contact reachable from the header in one action. |
| NFR-03 | Accessibility | Visible focus, a skip link, valid landmarks and no serious axe findings. |
| NFR-04 | Privacy | No analytics, personal identifiers, contact forms or browser storage. |
| NFR-05 | Security | No credentials, third-party runtime dependencies or HTML from visitor input; HTTPS before release. |
| NFR-06 | Performance | Local HTML, CSS and JavaScript under 100 KB combined; no remote font requests. |
| NFR-07 | Maintainability | One template and one content file per locale; deterministic build using Python standard library. |

### 2.3 User stories and acceptance criteria

| ID | Story |
| --- | --- |
| US-01 | As a visitor I want to browse project evidence so that I can use the portfolio independently. |
| US-02 | As a visitor I want to choose a language and keep my section so that I can use the portfolio independently. |
| US-03 | As a visitor I want to read the page on a phone so that I can use the portfolio independently. |
| US-04 | As a visitor I want to navigate with a keyboard so that I can use the portfolio independently. |
| US-05 | As a visitor I want to find the public contact so that I can use the portfolio independently. |
| US-06 | As a visitor I want to use my language with scripting disabled so that I can use the portfolio independently. |

| ID | Story | Given | When | Then |
| --- | --- | --- | --- | --- |
| AC-01 | US-01 | The portfolio page is open | I select Projects | The project section opens with source links |
| AC-02 | US-02 | The Projects section is in view | I select another language | The selected language opens at Projects |
| AC-03 | US-03 | The viewport is 320 CSS pixels wide | I scroll the page | No horizontal scrolling is required |
| AC-04 | US-04 | The page has just loaded | I Tab to the skip link and press Enter | Focus moves to the main content |
| AC-05 | US-05 | The Contact section is open | I choose GitHub | The public profile is linked and no personal data is collected |
| AC-06 | US-06 | JavaScript is disabled | I follow a language link | The translated page is readable |

### 2.4 Backlog

| Item | Stories / requirements | Priority | Iteration | Status |
| --- | --- | --- | --- | --- |
| Plan and content inventory | FR-01, FR-02, FR-06, FR-07 | must | 1 | Baselined |
| Implementation and localized routes | FR-03, FR-04, FR-05, FR-08 | must | 1 | Planned |
| Accessibility and viewport review | NFR-01 through NFR-07 | must | 2 | Planned |
| InfinityFree HTTPS launch | NFR-05 | must | 2 | Access pending |

### 2.5 Checkpoints

The commit you pushed for each checkpoint, and what changed since the previous one. *Questions asked*
is optional: a question you asked me, and the answer, if any.

| Checkpoint | Date | Commit | Questions asked | What changed |
| --- | --- | --- | --- | --- |
| CP1 Requirements | | | | |
| CP2 Design | | | | |
| CP3 Prototype | | | | |
| CP4 Quality | | | | |
| CP5 Launch | | | | |

---

## 3. Task 2 — content, privacy and ethics

### 3.1 Content inventory

| Item | kk | ru | en | Source and owner | Licence or permission |
| --- | --- | --- | --- | --- | --- |
| Introduction | yes | yes | yes | Public display name approved by the owner | Original text or authorized public reference |
| About and interests | yes | yes | yes | Author’s software engineering coursework and linked work | Original text or authorized public reference |
| Print Quote | yes | yes | yes | Author’s SIS 06 project, GitHub PR #16 | Original text or authorized public reference |
| Room availability | yes | yes | yes | Author’s Practice 13 project, GitHub PR #14 | Original text or authorized public reference |
| Contact and privacy | yes | yes | yes | Public GitHub profile approved for this portfolio | Original text or authorized public reference |

### 3.2 Personal details

| Detail | Decision | Why |
| --- | --- | --- |
| Display name | public | Approved for this site. |
| GitHub profile | public | Public contact and supporting evidence. |
| Learning projects | public | Existing public coursework. |
| Student ID | omitted | Private academic identifier. |
| Phone and address | omitted | Unnecessary for professional contact. |
| Grades, school name and documents | omitted | Private or unverified for public publication. |
| Photos of others | omitted | No third-party permissions requested. |

### 3.3 Privacy and ethical risks

| Risk | What could go wrong on my site | What I did about it |
| --- | --- | --- |
| Oversharing | Academic and home details could identify the author. | Omit private identifiers, address, phone and records. |
| Copyright | A copied template or photo could lack permission. | Use original layout and system fonts. |
| False claims | Generated copy may invent qualifications. | Link only existing portfolio artifacts. |
| Bias in generated text | Translations may imply different claims. | Use equivalent modest claims in all three languages. |
| Account security | Secrets could leak through the repository. | Use no login, no tokens and no credential files. |

### 3.4 Contact method

The website links to the public GitHub profile as the contact route. It does not collect a visitor’s email, name, or message.

## 4. Task 3 — software design and UML

### 4.1 Sitemap and wireframes

```text
(paste here)
```

| Wireframe | File in `design/` |
| --- | --- |
| Desktop | |
| Mobile | |

### 4.2 Diagrams

| Diagram | Kind | File in `design/` |
| --- | --- | --- |
| Behaviour | use-case or sequence | |
| Structure | component or class | |

### 4.3 Architecture

| | |
| --- | --- |
| Page or component structure | |
| Navigation | |
| Language switching | |
| Storage | |

### 4.4 Design decisions

At least two.

| # | Decision | Alternative considered | Trade-off |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |

### 4.5 Reused components

A template, a CSS framework, an icon set, a font, a library. Write `none` in the first cell if there
is none.

| Component | Where it is used | Licence |
| --- | --- | --- |
| | | |

---

## 5. Task 4 — vibe-coded implementation

### 5.1 The first version

**First usable output, committed unchanged:** (the commit hash)

The exact initial prompt:

```text
(paste here)
```

### 5.2 Clean-up of the generated code

What you looked for, and what you found and removed. `none found` is a result when you say how you
looked.

| Looked for | What I found and removed |
| --- | --- |
| Unused code | |
| Placeholder text | |
| Fabricated claims | |
| Exposed secrets | |
| Unnecessary packages | |

---

## 6. Task 5 — the three-language experience

### 6.1 Essential elements in every language

At least eight rows. **Kind:** `navigation`, `button`, `validation`, `metadata` or `content`: the
first four each at least once. Use the columns of your three languages.

| Element | Kind | Kazakh | Russian | English |
| --- | --- | --- | --- | --- |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |

### 6.2 Review and encoding

| | |
| --- | --- |
| How I reviewed the translations (and which tools assisted) | |
| How the switch keeps the visitor on the same page | |
| `lang` attribute per language | |
| UTF-8 and Kazakh letters checked on the deployed site | |

---

## 7. Task 6 — testing, security and quality

### 7.1 Traceability

Every acceptance criterion from §2.3. **Result:** `PASS` or `FAIL`.

| Criterion | Requirement(s) | Test(s) | Result |
| --- | --- | --- | --- |
| AC-01 | | | |
| AC-02 | | | |
| AC-03 | | | |
| AC-04 | | | |
| AC-05 | | | |
| AC-06 | | | |

### 7.2 Executed tests

At least 12. **Category:** navigation, language switching, responsive layout, links, forms,
accessibility, browser compatibility, error handling, deployed-site: all nine at least once.
**Result:** `PASS` or `FAIL`, as observed.

| ID | Category | Steps | Expected | Observed | Result | Environment |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | | | | | | |
| T-02 | | | | | | |
| T-03 | | | | | | |
| T-04 | | | | | | |
| T-05 | | | | | | |
| T-06 | | | | | | |
| T-07 | | | | | | |
| T-08 | | | | | | |
| T-09 | | | | | | |
| T-10 | | | | | | |
| T-11 | | | | | | |
| T-12 | | | | | | |

### 7.3 Automated checks

The tool, what it checked, and its real output or score.

| Tool | What it checked | Result |
| --- | --- | --- |
| | | |

```text
(paste here)
```

### 7.4 Manual user test

With at least one other person. Their role, not their name.

| Tester (role) | What they tried | What they found | What I corrected |
| --- | --- | --- | --- |
| | | | |

### 7.5 Security and dependability

| Area | Status | Evidence |
| --- | --- | --- |
| HTTPS | | |
| Input validation | | |
| Secret handling | | |
| Authentication (`none`, or the threat model) | | |
| Graceful failure | | |
| Backup of source files | | |

---

## 8. Task 7 — AI workflow and agentic review

### 8.1 Context engineering

What the assistant received, instead of a vague prompt.

| Context | How I gave it |
| --- | --- |
| Requirements | |
| Repository map | |
| Constraints | |
| Relevant files | |

### 8.2 The agentic review

The prompt you sent the reviewing agent, exactly. It reviews the code against your requirements,
security, accessibility and maintainability.

```text
(paste here)
```

### 8.3 Suggestions and decisions

At least 3 `accepted`, 1 `corrected` (accepted after you fixed it) and 1 `rejected`.

| # | Suggestion | Decision | Reason | Evidence |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

---

## 9. Task 8 — deployment and launch

### 9.1 Launch record

| | |
| --- | --- |
| Public URL (https://…) | |
| Final commit | |
| Release tag | |
| Launch date | |
| Hosting limitations | |
| Known limitations | |

### 9.2 Checks on the deployed site

**Result:** `PASS` or `FAIL`, on the public URL.

| Check | Result | Note |
| --- | --- | --- |
| Every language | | |
| Every navigation path | | |
| Every asset (images, fonts, styles) | | |
| Every form | | |
| Mobile layout | | |

### 9.3 Checks I am keeping as FAIL or ERROR

Use the same IDs as `known_fails` in `submission.yml`. Write `none` if the run is clean.

| Check | Why it stays |
| --- | --- |
| | |

---

## 10. Reflection

<!-- 400-600 words, in your own words, without the assistant: what changed from the first prompt to
     launch, what you verified, the remaining limitations, and the next improvement.
     Worthless: "Vibe coding was fun and the AI built my website quickly."
     Worth everything: "The first output had one HTML file per language, three copies of every
     section; T-04 failed when I changed my major in one of them. Moving the texts into
     lang/kk.json, ru.json and en.json made ..." -->

<!-- Write your reflection below this line -->
