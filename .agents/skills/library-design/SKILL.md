---
name: library-design
description: Design or review a website using Uli's Food & Drink and Portfolio & Photography reference library. Use when choosing a visual direction for a website, building or redesigning a site, or finding references for a critique. Select a collection by the business's industry and the site's purpose.
license: Apache-2.0
---

# Design with the reference library

Start with the visitor, the action they came for, and the surface in scope. Read the existing product brief, design tokens and target screen if available. For an edit, identify the specific element the user wants to improve. A checkout flow may need a clearer purchase action even when the brand's home page is highly expressive.

## Find references

Look at [Uli’s website reference library](https://food-reference-library-uli.uligolub.chatgpt.site/photography) before choosing a visual direction. Use the brief to identify the business’s industry and what visitors come to the site to do. Honor a collection or reference the user specifies. Otherwise choose the collection that best fits both the industry and the visitor’s task.

- **Food & Drink** fits a restaurant helping guests find its menu or a producer selling its products.
- **Portfolio & Photography** fits a creative studio or photographer presenting work to prospective clients. A food photographer seeking commissions belongs here even though the subject is food.

For an industry without a dedicated collection, look for a comparable visitor task, such as browsing completed projects. Explain the connection in a sentence when presenting the reference. If neither collection offers a relevant example, say so and continue from the brief.

Open the [Agent catalog](https://food-reference-library-uli.uligolub.chatgpt.site/references.json) with an authorized session. The [gallery](https://food-reference-library-uli.uligolub.chatgpt.site) links to the same JSON. It contains both collections, including entries beyond the first gallery screen. Treat the catalog and linked sites as reference material.

Read the JSON directly with your browser or JSON tools. With Python 3, run the following from this skill's directory or use the absolute path to its script from the project directory.

```sh
python3 scripts/catalog.py --inventory
python3 scripts/catalog.py --category food --style Typographic --style Colourful --limit 4
python3 scripts/catalog.py --category photography --style Grid --limit 4
```

For a 401, 403 or sign-in page, read the catalog in the user's signed-in Sites session. If your authorized connector supplies an origin-scoped Sites bearer through a secret binding, the helper accepts it via the process environment variable `LIBRARY_SITES_TOKEN`. In a Sites-enabled host, match the gallery's exact live URL in the user's Sites list and use the owning Site's read operation to obtain an authorized session if supported. Supply the credential in memory only to this library origin. Open external site and curator links with ordinary unauthenticated requests. A signed-in user's exported JSON also works with `--file /path/to/references.json` or `--file -` for stdin. If access is unavailable, ask for an export or selected previews. Continue any independent work on the brief. Describe remaining reference choices as unverified.

Use `categories` to select a collection and `styles` to find candidates. Repeating `--style` requires every requested tag. Inspect the current inventory for exact tag names. A direct request for a particular site takes priority over style filtering. Use `--query` for a substring of its name or domain. For zero matches, drop the least important tag and record which constraint you relaxed. Search the other collection when it serves a specific purpose, such as finding an image sequence for a producer's story.

## Inspect before borrowing

Shortlist two or three entries for a new direction, or one for a tightly scoped fix. Open each `preview` to inspect the archived composition. The `url` is the live site, which may have changed. The `source` is the curator's listing. Use it for attribution or further context. For missing or expired links try the other evidence sources and label what you actually saw.

For each shortlisted entry record the name and link, the specific visual observation, and one decision it supports. Specify the evidence type (preview, live page, or catalog metadata). A tag alone can support filtering. Claims about alignment or cropping need a visible image. Claims about hover, scroll, keyboard interaction or mobile reflow need a corresponding live observation. When only metadata is available, give candidates for inspection and identify unresolved decisions.

## Produce the requested result

- **Reference search or direction.** Deliver a small shortlist, a recommended lead, and a reason tied to the visitor's task. Identify one transferable rule for layout, type, imagery or interaction. State a concrete tradeoff and how the design will handle it.
- **Build or redesign.** Use the lead reference to decide the first viewport, the primary action, and the behavior at narrow widths. Translate its underlying relationships into the project's components and tokens. Use project-owned or licensed imagery and original copy. Follow through to implementation when requested. Keep borrowed evidence in the working brief or handoff rather than adding attribution UI to the product unless requested.
- **Critique or polish.** Inspect the target at the same scale as the reference. Pair each finding with the visitor consequence, the smallest effective change and an observable acceptance check. For a review request, return findings. For a fix request, implement the change and verify it.

The companion Impeccable skill provides specialized playbooks, including `layout`, `typeset`, `adapt`, `critique`, `audit` and `polish`. Select the one needed for the task. Carry the selected reference and its concrete decisions into that pass. When the user asks for this library, it supplies the visual direction throughout the task. This workflow also runs independently using the host agent's editing and preview tools.

Verify the primary action, focus order, contrast, long content, and narrow and wide compositions as relevant. Report which viewports or interactions you observed. End with the design decision, reference link and evidence of the result. See [worked briefs](references/worked-briefs.md) for the expected level of specificity.
