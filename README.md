# Design Skills

Two installable agent skills for designing and reviewing websites with Uli's [Food & Drink and Portfolio & Photography reference library](https://food-reference-library-uli.uligolub.chatgpt.site).

| Skill | When to use it |
| --- | --- |
| [library-design](.agents/skills/library-design/SKILL.md) | Find examples in the live catalog, inspect a preview, turn a visual observation into a design decision, then build or critique the requested screen. |
| [impeccable](.agents/skills/impeccable/SKILL.md) | Run a focused design pass on layout, typography, motion, accessibility or polish. The packaged version routes library-led work to the companion workflow and retains the upstream playbooks and engine launcher. |

## Install for a project

From the project in which the agent will work, run

```sh
npx skills add uli-golub/Design-Skills --agent codex --skill library-design impeccable
```

To choose another supported agent interactively, omit `--agent codex`. You can also copy both directories from this repository's `.agents/skills/` into the consuming project's `.agents/skills/` for Codex. If you already use Impeccable, the bundled version has the same skill name. To keep your existing installation, install only `--skill library-design`.

## Give the agent a brief

> Use library-design to find two Food & Drink references for a hot sauce shop. Inspect their previews, recommend one approach to product hierarchy, and apply it to our product page. Verify that the purchase action still works at phone width.

> Use the photography collection to critique the project index. Find a reference that groups commissions clearly, show me the evidence, and give me the smallest layout change that would help.

## Library access

Open **Agent catalog** in the signed-in gallery. The catalog provides each entry's name, live URL, preview URL, curator source, style tags and collection. An agent can read it directly, or search an authorized JSON export locally using Python 3. The helper also accepts a short-lived Sites credential supplied through the process environment, as described in the skill.

```sh
python3 .agents/skills/library-design/scripts/catalog.py --file /path/to/references.json --inventory
python3 .agents/skills/library-design/scripts/catalog.py --file /path/to/references.json --category food --style Colourful --limit 3
```

The repository distributes the skills. Catalog records and preview images stay with the library. Its access settings still apply after installation. The Python helper uses the standard library. Impeccable's advanced commands use its bundled launcher, which can download a version-pinned engine on first use.

## Source and verification

Adapted from [Impeccable 4.13.16](https://github.com/pbakaus/impeccable/tree/1139187a15c7177f082f1f9ab3f0ca08affa8773). Its Codex distribution contains the command playbooks, platform guidance, and launcher that the entry point expects. This package keeps those files together. The changes add library-aware routing to the Impeccable entry point and new-work playbook. The companion skill, catalog helper and examples were written for this library.

Run the catalog checks with `python3 -m unittest discover -s tests`. The tests use synthetic entries. See the [Apache 2.0 license](LICENSE), [upstream notices](UPSTREAM-NOTICE.md), [platform reference license](.agents/skills/impeccable/PLATFORM-LICENSE), and [screenshot library license](.agents/skills/impeccable/MODERN-SCREENSHOT-LICENSE).
