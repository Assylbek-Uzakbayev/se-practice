# TSIS #01 — Report: Vibe-Coded Personal Website

**Name:** Узакбаев Асылбек

**Group:** MON 16-00

**Date:** 2026-12-11

## 1. Setup

|  |  |
| --- | --- |
| Vibe-coding platform and plan | ChatGPT Codex using the available assignment workspace; no add-on or hosting was purchased. Free static hosting planned. |
| Assistant | ChatGPT (Codex) |
| Exact model | not displayed |
| Stack | HTML, CSS, browser JavaScript and Python 3 static generator. |
| Languages | Kazakh (kk), Russian (ru), English (en). |
| Hosting | InfinityFree free hosting at <https://asylbek-portfolio.infinityfreeapp.com/>. |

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
| InfinityFree HTTPS launch | NFR-05 | must | 2 | Published and verified over HTTPS |

### 2.5 Checkpoints

| Checkpoint | Date | Commit | Questions asked | What changed |
| --- | --- | --- | --- | --- |
| CP1 Requirements | 2026-12-11 | 2178d32 |  | Requirements, stories, two iterations and privacy decisions. |
| CP2 Design | 2026-12-11 | 625f5fe |  | Desktop and mobile wireframes and two editable UML diagrams. |
| CP3 Prototype | 2026-12-11 | 49301f8 |  | First generated portfolio committed unchanged. |
| CP4 Quality | 2026-12-11 | b4090ea |  | Local browser tests, accessibility correction, privacy checks and previews. |
| CP5 Launch | 2026-12-11 | ca69b36 |  | Deployed the archive on InfinityFree and preserved real live evidence. |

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
/ → Kazakh home
/kk/ → About, Projects, Contact, Privacy
/ru/ → Same sections in Russian
/en/ → Same sections in English
```

| Wireframe | File |
| --- | --- |
| Desktop | design/wireframe-desktop.puml |
| Mobile | design/wireframe-mobile.puml |

### 4.2 Diagrams

| Diagram | Kind | File |
| --- | --- | --- |
| Behaviour | sequence | design/navigation-sequence.mmd |
| Structure | component | design/site-components.puml |

### 4.3 Architecture

|  |  |
| --- | --- |
| Page or component structure | An HTML template renders localized content and navigation. |
| Navigation | Native links jump to stable section anchors. |
| Language switching | Relative locale links use a validated section fragment. |
| Storage | UTF-8 JSON dictionaries at build time. No visitor storage. |

### 4.4 Design decisions

| # | Decision | Alternative considered | Trade-off |
| --- | --- | --- | --- |
| 1 | Prebuild standalone translations | Client-side dictionary fetching | Reliable native navigation and localized metadata, with small duplicated generated pages. |
| 2 | GitHub profile is the contact route | Server-side email form | No visitor input or backend; a visitor needs GitHub to interact there. |
| 3 | Use original project screenshots | Sourced illustrations or portraits | Makes claims traceable and keeps permissions simple; screenshots add file weight. |

### 4.5 Reused components

| Component | Where it is used | Licence or permission |
| --- | --- | --- |
| System fonts | Visual presentation | Native platform fonts; no font file distributed. |
| Print Quote screenshot | First project card | Author’s own SIS 06 project browser result, public coursework. |
| Room checker screenshot | Second project card | Author’s own Week 13 project browser result, public coursework. |

## 5. Task 4 — vibe-coded implementation

### 5.1 The first version

First output committed unchanged: `49301f8`.

```text
Create a personal learning portfolio for Узакбаев Асылбек from requirements.md and the desktop and mobile wireframes. Use static semantic HTML, CSS, and a minimal JavaScript helper. Generate standalone Kazakh, Russian, and English routes with complete localized metadata and a language switch. Keep content in UTF-8 JSON, and compile it using a dependency-free Python script. Feature only the publicly verified Print Quote and Room Availability Checker work. Link to the public GitHub profile for contact; omit student ID, private contact, grades, photos, and unsupported achievements. Use a dark, editorial layout with warm amber accents and a typographic project overview, and keep the source portable to free static hosting.
```

### 5.2 Clean-up of the generated code

| Looked for | Result |
| --- | --- |
| Unused code | Kept the script limited to locale anchors and graceful fragment handling. Removed the unnecessary complementary landmark. |
| Placeholder text | Reviewed locale dictionaries and generated pages. All headings and descriptions are project-specific. |
| Fabricated claims | Used linked coursework instead of invented achievements or education details. |
| Exposed secrets | Reviewed committed source for credentials and identifiers. The application does not need either. |
| Unnecessary packages | No production packages, loaders or framework. Axe and Playwright are verification tools only. |

## 6. Task 5 — the three-language experience

### 6.1 Essential elements in every language

| Element | Kind | Kazakh | Russian | English |
| --- | --- | --- | --- | --- |
| About | navigation | Мен туралы | Обо мне | About |
| Projects | navigation | Жобалар | Проекты | Projects |
| Contact | navigation | Байланыс | Контакты | Contact |
| Hero action | button | Жобаларды көру | Посмотреть проекты | Explore projects |
| GitHub action | button | GitHub профилім | Мой профиль GitHub | My GitHub profile |
| Invalid section | validation | Бұл бөлім табылмады. Мәзірден бөлімді таңда. | Раздел не найден. Выберите нужный раздел в меню. | Section not found. Choose a section from the menu. |
| Document title | metadata | Узакбаев Асылбек — оқу портфолиосы | Узакбаев Асылбек — учебное портфолио | Asylbek Uzakbayev — learning portfolio |
| Meta description | metadata | Узакбаев Асылбектің бағдарламалық инженерия бойынша оқу жобалары және GitHub-тағы байланысы. | Учебные проекты Узакбаева Асылбека по программной инженерии и контакт в GitHub. | Asylbek Uzakbayev’s software engineering coursework and public GitHub contact. |
| Privacy | content | Бұл сайтта форма, тіркелу және сайттың өзіне тиесілі талдау құралдары жоқ. GitHub сілтемесін ашқанда оның құпиялылық саясаты қолданылады. | У сайта нет форм, регистрации и собственных средств аналитики. При переходе на GitHub применяется его политика конфиденциальности. | This site has no forms, registration, or site-operated analytics. GitHub’s privacy policy applies when you follow its link. |
| Screenshot alternative | content | Стикер бағасын есептейтін бетте 750 теңге нәтижесі көрсетілген. | На экране калькулятора показана стоимость 750 тенге. | The sticker calculator shows a 750 KZT result. |

### 6.2 Review and encoding

|  |  |
| --- | --- |
| How I reviewed the translations | Codex checked equivalent claims, localized metadata, menu text, messages and alt text. The student’s independent language review is pending. |
| How the switch keeps the visitor on the same page | The browser helper carries a supported section anchor across native locale links. T-02 and T-03 passed. |
| lang attribute per language | Each static route sets its corresponding HTML language attribute. |
| UTF-8 and Kazakh letters checked on the deployed site | Local Chromium checked UTF-8. The deployed Kazakh homepage displayed қазақша text, its title and labels correctly. |

## 7. Task 6 — testing, security and quality

### 7.1 Traceability

| Criterion | Requirements | Tests | Result |
| --- | --- | --- | --- |
| AC-01 | FR-02, FR-03 | T-01, T-05 | PASS |
| AC-02 | FR-04, FR-05 | T-02, T-03, T-10 | PASS |
| AC-03 | NFR-01 | T-04 | PASS |
| AC-04 | NFR-03 | T-07, T-11 | PASS |
| AC-05 | FR-06, NFR-04 | T-05, T-06, T-13 | PASS |
| AC-06 | FR-08 | T-08 | PASS |

### 7.2 Executed tests

| ID | Category | Steps | Expected | Observed | Verdict | Environment |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | Navigation | Open root and follow Projects | Hash changes to #projects and evidence links are visible | Root returns 200; project anchor and two evidence links confirmed. | PASS | Local Chromium 158.0.8127.0 |
| T-02 | Language switching | From Kazakh Projects select English | English route retains #projects | English loaded with Projects anchor. | PASS | Local Chromium 158.0.8127.0 |
| T-03 | Language switching | Select Russian and then Kazakh | Both localized routes keep Projects | Russian and Kazakh retained Projects. | PASS | Local Chromium 158.0.8127.0 |
| T-04 | Responsive layout | Open three languages at phone, tablet and desktop sizes | No horizontal overflow at 320, 390, 768 and 1440 CSS px | All 12 language and viewport combinations fit. | PASS | Local Chromium 158.0.8127.0 |
| T-05 | Links | Inspect contact and evidence hrefs | Public GitHub profile, SIS 06 source and Week 13 PR are linked | Contact and two evidence destinations matched. | PASS | Local Chromium 158.0.8127.0 |
| T-06 | Forms and privacy | Inspect all localized pages for fields and forms | No form or input is exposed | No form or visitor-data field on any route. | PASS | Local Chromium 158.0.8127.0 |
| T-07 | Accessibility | Tab on a fresh page and activate the skip link | Keyboard focus moves to MAIN | Skip link was first and moved real DOM focus to main. | PASS | Local Chromium 158.0.8127.0 |
| T-08 | Browser compatibility | Open Russian with JS disabled and follow English link | Native link renders the full English page | Full localized text and projects rendered without script. | PASS | Local Chromium 158.0.8127.0 |
| T-09 | Error handling | Request a missing route from the development server | HTTP 404 instead of a success page | The local server returned HTTP 404. | PASS | Local Chromium 158.0.8127.0 |
| T-10 | Language switching | Inspect data encoding, titles and descriptions | Three localized titles and UTF-8 language metadata | Distinct titles and UTF-8, including Kazakh characters. | PASS | Local Chromium 158.0.8127.0 |
| T-11 | Accessibility | Run axe against each locale | Zero axe violations across three routes | kk: 38 rule passes, 0 violations; ru: 38 rule passes, 0 violations; en: 38 rule passes, 0 violations | PASS | Local Chromium 158.0.8127.0 |
| T-12 | Links and assets | Load all site assets over the local server | The two project images and CSS/JS return 200 | All four asset routes returned 200. | PASS | Local Chromium 158.0.8127.0 |
| T-13 | Navigation and privacy | Open Contact and inspect storage plus page policy | Contact hash changes; no local storage; Content Security Policy present | Contact anchor, empty browser storage and strict policy verified. | PASS | Local Chromium 158.0.8127.0 |
| T-14 | Error handling | Open an invalid section fragment in each locale | Localized recovery status appears without reflecting the fragment | Kazakh, Russian and English all show the proper recovery message. | PASS | Local Chromium 158.0.8127.0 |

| T-15 | Deployed site / language switching | Open HTTPS and switch KK to RU to EN to KK from Projects | Localized page appears and preserves the Projects anchor | Russian and English title and language confirmed. Kazakh reloaded at Projects. | PASS | Public InfinityFree in Chrome |
| T-16 | Deployed site / navigation | Select About, Projects and Contact in kk, ru and en | Every anchor corresponds to one existing section | All nine anchor and section checks matched. | PASS | Public InfinityFree in Chrome |
| T-17 | Deployed site / assets and privacy | Inspect live English Projects and form count | Two loaded images with alt text, stylesheet present and zero forms | Both images loaded with alt text, stylesheet present, zero forms. | PASS | Public InfinityFree in Chrome |

| T-18 | Navigation and education | Switch all three locales at Education | Education remains active and has two entries | Both entries and the three coursework examples rendered in each language. | PASS | Local Chromium |
| T-19 | Project case studies | Open both case studies and switch each through all three languages | Six localized pages work | All six routes show screenshots and findings without overflow at 320 px. | PASS | Local Chromium |
| T-20 | Personal sections | Navigate to Interests and Plans | Both sections have visible headings and stable anchors | Both anchors changed as expected. | PASS | Local Chromium |

T-15 through T-17 exercised the public HTTPS site. T-08 is a JavaScript-disabled fallback test in Chromium. A second engine and a public phone-width check remain pending.

### 7.3 Automated checks

| Tool | Coverage | Result |
| --- | --- | --- |
| Playwright / Chromium | Navigation, layout and accessibility assertions | 17/17 local tests passed on the revised site. |
| axe-core 4.11.1 | Accessibility in three language routes | No axe violations after correcting the supplementary landmark. |

```text
T-01 PASS Root returns 200; project anchor and two evidence links confirmed.
T-02 PASS English loaded with Projects anchor.
T-03 PASS Russian and Kazakh retained Projects.
T-04 PASS All 12 language and viewport combinations fit.
T-05 PASS Contact and two evidence destinations matched.
T-06 PASS No form or visitor-data field on any route.
T-07 PASS Skip link was first and moved real DOM focus to main.
T-08 PASS Full localized text and projects rendered without script.
T-09 PASS The local server returned HTTP 404.
T-10 PASS Distinct titles and UTF-8, including Kazakh characters.
T-11 PASS kk: 38 rule passes, 0 violations; ru: 38 rule passes, 0 violations; en: 38 rule passes, 0 violations
T-12 PASS All four asset routes returned 200.
T-13 PASS Contact anchor, empty browser storage and strict policy verified.
T-14 PASS Kazakh, Russian and English all show the proper recovery message.
```

### 7.4 Manual user test

Pending a test with a separate person. Ask a classmate to change language on Projects, open the project source, and find GitHub contact on a phone. Record what actually happened and any follow-up fix.

### 7.5 Security and dependability

| Area | Status | Evidence |
| --- | --- | --- |
| HTTPS | Verified | The actual portfolio rendered over <https://asylbek-portfolio.infinityfreeapp.com/>. |
| Input validation | Checked locally | Known section IDs are allowlisted and unsupported fragments use static localized feedback. No visitor form. |
| Secret handling | Checked | Runtime uses no credentials or private data. |
| Authentication | none | All content is intended for public reading; no sign-in endpoint. |
| Graceful failure | Checked locally | A missing route returns 404; an unknown section shows localized recovery. |
| Backup of source files | Versioned | GitHub checkpoint commits and a static deployment ZIP. |

## 8. Task 7 — AI workflow and agentic review

### 8.1 Context engineering

| Context | How given |
| --- | --- |
| Requirements | Baseline and Given/When/Then acceptance criteria in §2. |
| Repository map | Static site source, design diagrams, and evidence directories. |
| Constraints | Free plan, three languages, personal data exclusions and no server-side data collection. |
| Relevant files | Shared template, dictionaries, CSS, language helper and browser logs. |

### 8.2 The agentic review

```text
Review the portfolio in read-only mode against the published requirements, security, accessibility and maintainability. Inspect the shared HTML template, locale dictionaries, language helper, CSS and browser results. Report which fixes have evidence; propose a lean improvement and identify an unnecessary dependency.
```

The six stages and evaluations appear in [AI evidence](ai-evidence.md). Browser output and the changed source support the verified findings.

### 8.3 Suggestions and decisions

| # | Suggestion | Decision | Reason | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Use native language links | accepted | Retains complete pages if JS is disabled. | T-08 |
| 2 | Remove the unnecessary complementary landmark | accepted | Keeps the overview in main content without a misleading landmark. | axe-before.json and axe-results.json |
| 3 | Use escaped content and a restrictive policy | accepted | The website has no visitor HTML input or third-party scripts. | site/build.py and T-13 |
| 4 | Redirect on all unknown fragments | corrected | Show a localized recovery message and leave the visitor on the same page. | T-14 |
| 5 | Add a client-side router | rejected | The portfolio needs a small anchor helper and native routes only. | T-02, T-03 and T-08 |

## 9. Task 8 — deployment and launch

### 9.1 Launch record

|  |  |
| --- | --- |
| Public URL | <https://asylbek-portfolio.infinityfreeapp.com/> |
| Original launch commit | aca9f56 (tagged CP5 snapshot). |
| Final commit | aca9f56 (record for the initial launch). The later published design refresh is documented below. |
| Release tag | tsis-01-release |
| Launch date | 2026-12-11 (Asia/Qyzylorda). |
| Hosting limitations | Free InfinityFree hosting. The host may challenge a first browser visit. The actual portfolio rendered successfully afterward. |
| Known limitations | Single portfolio page. Contact is via GitHub. Live phone-width and independent user tests remain pending. |

### 9.2 Checks on the deployed site

| Check | Result | Note |
| --- | --- | --- |
| Every language | PASS | Kazakh root plus kk, ru and en live locale routes rendered. Locale switching preserved Projects. |
| Every navigation path | PASS | About, Projects and Contact each changed to the expected anchor and had a corresponding section in all three locales. |
| Every asset | PASS | Both live project images loaded with alt text and the shared stylesheet was applied. Preserved language anchors exercised the JavaScript helper. System fonts require no download. |
| Every form | PASS | No form appears on the live page. The interface offers a GitHub contact link. |
| Mobile layout | NOT RUN | Narrow-width tests passed locally on the same build files. A separate live phone-width check is pending. |

[Live browser evidence](evidence/infinityfree-launch.md) · [Desktop screenshot](evidence/launch-desktop.jpg).

### Design and content refresh

The follow-up revision kept the three-language structure and public URL. It added a generated abstract hero artwork, user-supplied education, coursework experience, interests and plans. The two projects now have separate case-study pages in each language, with the documented problem, approach and test outcome. No unverified employers or job titles were added. The original release tag remains on the initial launch.

[Updated live desktop screenshot](evidence/live-redesign.jpg). The 17 local browser checks passed, including T-18 through T-20 for education navigation, the six case-study routes, and the new personal sections. The updated CSS, hero image and translated study pages were confirmed on the public website.

### 9.3 Checks I am keeping as FAIL or ERROR

| Check | Why it stays |
| --- | --- |
| E1 | Live desktop capture is included. The phone-width capture is local, and a live phone-width screenshot is still needed. |
| L11 | Automated Chromium and axe checks ran. A separate person has not completed the manual user test. |
| L14 | The HTTPS URL, date, tag and real public checks are recorded. A public phone-width verification is still pending. |
| L15 | The brief requires a personal student-authored 400–600 word reflection. This section is pending. |

## 10. Reflection

<!-- Write your reflection below this line -->

The student’s own 400–600 word reflection is pending. Consider what changed after CP3, how T-11 and T-14 were checked, where localization still needs independent review and what to improve after deployment.
