# TSIS #01 — AI evidence

These are the recorded Codex work-stage requests, responses and assistant evaluations. The first generated files are preserved in CP3. Student review is pending.

## Exchange 1

|  |  |
| --- | --- |
| Phase | planning |
| Tool and model | ChatGPT (Codex), model not displayed |
| Date | 2026-12-11 |
| Context | Handout and privacy boundaries |

### Prompt

```text
Turn the handout into a verifiable portfolio plan before writing code. Cover languages, privacy, accessibility, learning evidence, checkpoints and two iterations.
```

### Response

```text
Define a one-page learning portfolio with three locale routes. Require links to two verifiable course projects, a public GitHub contact and a privacy section. Record requirements, Given/When/Then criteria and a backlog before implementing the site. Keep personal identifiers and unsupported achievements out.
```

### My evaluation

The CP1 requirements and report were committed before any site source existed. Testable navigation and privacy rules made it possible to check the prototype without an account or user database.

## Exchange 2

|  |  |
| --- | --- |
| Phase | implementation |
| Tool and model | ChatGPT (Codex), model not displayed |
| Date | 2026-12-11 |
| Context | Initial prompt and editable design |

### Prompt

```text
Create a personal learning portfolio for Узакбаев Асылбек from requirements.md and the desktop and mobile wireframes. Use static semantic HTML, CSS, and a minimal JavaScript helper. Generate standalone Kazakh, Russian, and English routes with complete localized metadata and a language switch. Keep content in UTF-8 JSON, and compile it using a dependency-free Python script. Feature only the publicly verified Print Quote and Room Availability Checker work. Link to the public GitHub profile for contact; omit student ID, private contact, grades, photos, and unsupported achievements. Use a dark, editorial layout with warm amber accents and a typographic project overview, and keep the source portable to free static hosting.
```

### Response

```text
Use a single semantic template and three UTF-8 JSON dictionaries. A Python standard-library builder emits four static entry pages, and the root opens Kazakh. Shared CSS handles the layout. The browser helper changes the locale URL without losing the selected section. The generated first version is preserved in CP3.
```

### My evaluation

The complete source output is recorded in CP3. The initial version works without any client-side dependency installation, which matches the selected hosting and the baseline offline fallback.

## Exchange 3

|  |  |
| --- | --- |
| Phase | testing |
| Tool and model | ChatGPT (Codex), model not displayed |
| Date | 2026-12-11 |
| Context | Local site and six acceptance criteria |

### Prompt

```text
Exercise the portfolio in Chromium across the language routes, narrow viewports, keyboard navigation, static links, disabled JavaScript and error handling. Run axe on each language.
```

### Response

```text
The navigation, language anchors and layout passed local execution. The first axe run flagged a supplementary landmark nested within the main landmark on every language page. Keep this result in the evidence and rerun the full suite after correcting the HTML structure.
```

### My evaluation

The first failure is preserved in axe-before.json. The automated check provided a concrete place to inspect, which is more useful than relying only on whether the page looked correct.

## Exchange 4

|  |  |
| --- | --- |
| Phase | debugging |
| Tool and model | ChatGPT (Codex), model not displayed |
| Date | 2026-12-11 |
| Context | T-11 and the shared page template |

### Prompt

```text
Explain the nested complementary landmark flagged by axe and suggest the smallest change that preserves all portfolio copy and the layout.
```

### Response

```text
The main content contains an aside used only as a visually separate workflow card. That block does not need a complementary landmark. Use a normal container and keep the visible heading. Rebuild each locale and rerun the same axe rules locally.
```

### My evaluation

A div preserved the visual design and removed the landmark warning across Kazakh, Russian and English. The final axe report had zero violations for the inspected pages.

## Exchange 5

|  |  |
| --- | --- |
| Phase | refactoring |
| Tool and model | ChatGPT (Codex), model not displayed |
| Date | 2026-12-11 |
| Context | Static navigation and route feedback |

### Prompt

```text
Improve the language switch and invalid section handling without a routing framework. Preserve a static HTML fallback and never include arbitrary fragment text in the message.
```

### Response

```text
Keep native links and use a small allowlist for supported section IDs. Copy only known anchors into the locale destination. An unknown anchor displays a pretranslated recovery message and offers the main navigation. The code never interpolates the raw fragment into the displayed message.
```

### My evaluation

T-02 and T-03 confirmed supported hash preservation and T-14 confirmed localized recovery messages. T-08 confirmed that without script, native links still load complete localized pages.

## Exchange 6

|  |  |
| --- | --- |
| Phase | review |
| Tool and model | ChatGPT (Codex), model not displayed |
| Date | 2026-12-11 |
| Context | Site files, review evidence and unresolved launch |

### Prompt

```text
Review the portfolio in read-only mode against the published requirements, security, accessibility and maintainability. Inspect the shared HTML template, locale dictionaries, language helper, CSS and browser results. Report which fixes have evidence; propose a lean improvement and identify an unnecessary dependency.
```

### Response

```text
Accept native locale links, the corrected landmark and text escaping plus the restrictive policy. Correct the suggestion to redirect all unknown fragments: the visitor can remain on the page and choose a valid section using the recovery message. Reject a client-side router because the single logical page already works through relative URLs. Keep hosting and human testing marked pending.
```

### My evaluation

The fixes were checked against real local browser output, across twelve viewport and language combinations. A successful local test does not establish the behavior of the unresolved public InfinityFree deployment.
