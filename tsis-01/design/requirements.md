# Requirements baseline

Audience: visitors reviewing Асылбек’s learning portfolio. Goals: introduce the author, locate project evidence, choose a language and find a public contact. Scope: one public portfolio page with three standalone language routes. Constraints: free hosting, UTF-8, no credentials or personal identifiers. Risks: inconsistent translations, accidental disclosures, and stale links. Exclusions: private archive, visitor accounts, analytics, and message storage.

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

| Story | Story and criterion |
| --- | --- |
| US-01 / AC-01 | As a reviewer I want project evidence. Given the home page, when I choose Projects, then the project section opens with source links. |
| US-02 / AC-02 | As a Kazakh, Russian or English reader I want my language. Given the project section, when I choose another language, then the language route changes and Projects stays in view. |
| US-03 / AC-03 | As a phone visitor I want a readable page. Given a narrow viewport, when I scroll, then no content requires horizontal scrolling. |
| US-04 / AC-04 | As a keyboard visitor I want accessible navigation. Given a fresh page, when I press Tab and Enter on the skip link, then focus moves to the main content. |
| US-05 / AC-05 | As a visitor I want a contact method. Given Contact, when I choose GitHub, then it links to the public profile without collecting information. |
| US-06 / AC-06 | As a visitor without scripting I want all translations. Given JavaScript is disabled, when I follow a language link, then that translated page still loads. |

| Item | Requirements | Priority | Iteration |
| --- | --- | --- | --- |
| Confirm public content and design | FR-01, FR-02, FR-06, FR-07 | must | 1 |
| Implement portfolio, content routes and evidence links | FR-03, FR-04, FR-05, FR-08 | must | 1 |
| Verify devices, accessibility and privacy | NFR-01–NFR-07 | must | 2 |
| Deploy to InfinityFree and test the public URL | NFR-05 | must | 2 |

Public content planned: authorized display name, public GitHub profile, learning project descriptions and links, general learning goals. Student ID, address, phone, grades, school name, documents, images of people and unsupported achievements are omitted. The code uses no external images or licensed templates.
