# Vault formatting conventions

When formatting notes, use these semantic classes (defined in
.obsidian/snippets/colors.css) instead of raw inline styles:

- <span class="hl-red">...</span>    — warnings, common mistakes
- <span class="hl-blue">...</span>   — definitions / key terms
- <span class="hl-green">...</span>  — worked examples
- <span class="hl-yellow">...</span> — exam-relevant / high priority
- <span class="hl-purple">...</span> — my own commentary/questions

For whole paragraphs or sections, prefer native callouts
(> [!note], > [!warning], > [!tip], > [!question]) over color spans.

Use color sparingly — only where it adds retrieval value, not on
every sentence.

# Collapsible callouts

Use collapsed callouts (`> [!type]-`, e.g. `[!info]-`, `[!example]-`)
for supplementary detail that isn't needed on a first read — worked
examples, bit-level/step-by-step walkthroughs, deep "why" explanations.
Keep primary explanations, and short pitfalls (`[!tip]`, `[!warning]`),
expanded by default.

Use with care: collapse only content that's genuinely secondary to
the main flow, not every callout in a note.

# Completeness — trick questions and special cases

Notes should be a complete resource on their topic, not a summary.
Actively include "trick question" examples and special/edge cases —
the non-obvious ones, not just the textbook-straightforward ones.
The bar: if he has to search elsewhere for something that should
reasonably belong in a given note's topic, that note has failed.

When writing or expanding a note, deliberately look for the edge
cases, gotchas, and "looks obvious but isn't" scenarios within its
topic, and include them rather than sticking to the safe/common path.

# Drawings

Always include Excalidraw drawings in new notes (typically 2–4 per note)
for the ideas that are easiest to grasp visually: memory/pointer
pictures, step-by-step state changes, and "looks the same but isn't"
comparisons. They add to the text and never replace it.
- Store them in a `99 - Drawings` folder inside the note's topic folder,
  named `<Chapter> - <Topic>`, and embed them right after the passage they
  illustrate with `![[<name>.excalidraw|800]]`.
- Generate them with the scripts in `.claude/scratch/exdraw/` (one
  script per drawing, helpers in `lib.js`), run with
  `bash .claude/scratch/exdraw/go.sh "<folder>/99 - Drawings" <script> …`,
  then check the PNG preview in `.claude/scratch/exdraw/png/` for overlaps
  and clipped text before embedding.
- Drawings are exported for dark mode: captions shouldn't name fill colours.
- Notes under `Public/` (published to the site) embed the drawing's PNG
  export instead: `![[<name>.png|800]]`. After generating drawings there,
  run `bash .claude/scripts/export-drawings.sh` to write `<name>.png` next
  to each `<name>.excalidraw.md`. It only re-exports drawings newer than
  their PNG; `--force` re-exports all. The `.excalidraw.md` stays the
  editable source, and the publish hook re-exports edited drawings.
  Why PNG: the site can't render embedded `.excalidraw` files, and Quartz
  embeds `.svg` wikilinks as `<object>` with a broken path (they show
  blank). PNG embeds become `<img>`, whose paths Quartz fixes.

# DSA notes

For data structures and algorithms notes: state the algorithm in
pseudocode first, then give a working Java implementation.
Write the pseudocode in a `pseudo` code block (Pseudocode plugin,
pseudocode.js / algorithmicx syntax): `\begin{algorithm}` +
`\caption{Name}` + `\begin{algorithmic}`, then `\Procedure{Name}{$args$}`,
`\State`, `\If{}`/`\ElsIf{}`/`\Else`/`\EndIf`, `\For{}`/`\EndFor`,
`\While{}`/`\EndWhile`, `\Return`, `\Call{}{}`, `\Comment{}`, math in
`$...$` (`\gets` for assignment). Line numbers are on, so prose can
refer to "line 4". Only use `pseudo` blocks outside `Public/`: Quartz
can't render them, so published notes keep plain pseudocode code blocks.
Layout: `DSA/00 - Syllabus`, one folder per syllabus part
(`DSA/NN - Part Name/`) with numbered chapter notes
(`NN - Chapter.md`) and a `99 - Drawings` folder. Links between DSA
notes, including links to planned chapters, use full numbered vault paths
(`[[DSA/03 - Sorting and Searching/02 - Binary Search|Binary Search]]`).

# Java notes

Before writing or editing anything in `Java/`, read
`Java/99 - Authoring Guide.md`. It has the brief for each planned chapter,
the conventions the Java notes follow (these take precedence over the
ΕΠΛ111 model below), the checklist to run when a chapter is finished,
and past decisions. Keep `Java/00 - Syllabus.md` short (chapter titles
and one-line descriptions only), and put all authoring detail in the guide.

# Excluded folders

Ignore the `Papaioannou/` folder in all situations: do not read, search,
list, link to, or modify anything in it, unless explicitly asked to
perform an action in it.

# Reference notes for new notes

Use the notes in `Archive/2026-2027/1st Semester/ΕΠΛ111/01 - Προτασιακή-Κατηγορική Λογική/` as the model for all future notes:
- Folder per topic, with a `00 - Ευρετήριο` index note, numbered topic
  notes, a one-page cheat sheet (`Τυπολόγιο`), and practice-exercise
  notes with solutions in collapsed `> [!success]- Λύση` callouts.
- Each note: short intro line, then sections with headings.
- Callouts: `> [!note]` for definitions, `> [!important]` for key rules,
  `> [!warning]` for common mistakes, `> [!tip]` for tips.
- A "Συχνά Λάθη" (common mistakes) section wherever relevant.
- Tables for truth tables, comparisons and step-by-step proofs (with the
  rule/justification named on each line).
- Related notes cross-linked with [[wikilinks]] and a "Σχετικά" section
  at the end.
- Source material (slides) is the source of truth: keep its terminology
  and notation, and flag anything that looks wrong with a short
  "⚠️ Σημείωση" instead of silently changing it.

Do not change the formatting of the existing notes in `Archive/2026-2027/1st Semester/ΕΠΛ111/01 - Προτασιακή-Κατηγορική Λογική/`.

# Numbering folders and notes for sort order

Always name new folders and notes with a zero-padded numeric prefix
(`NN - Name`) so Obsidian's alphabetical sort matches the intended order:
- Use two digits (`01`, `02`, … `10`), never `1`, `2`, … `10`, so that
  `10` doesn't sort before `2`. Use three digits if a folder could hold 100+ items.
- `00` is reserved for the index note (`00 - Ευρετήριο`).
- Topic/unit folders use the unit's number from the source material
  (e.g. unit IV → `04 - …`). Leave gaps for missing units rather than
  renumbering (e.g. keep `01` free if unit I isn't there yet).
- Support folders that should sort last (e.g. `Material`) get `99 - …`.
- Keep names short: don't repeat the parent folder's name (e.g. no
  course code like `ΕΠΛ131` inside `1st Semester/ΕΠΛ131/`), and don't add
  Roman numerals or other secondary numbering on top of the numeric prefix.
  E.g. `1st Semester/ΕΠΛ131/04 - Πίνακες Μιας Διάστασης`, not `04 - ΕΠΛ131 IV Πίνακες …`.
- When moving or renaming, use Obsidian (see File Operations) so links update.

# Publishing

When I ask to publish, run:

    bash .claude/scripts/export-drawings.sh; obsidian.com quartz-syncer:mark path="Public/**" state=publish && obsidian.com quartz-syncer:sync force; bash .claude/scripts/sync-media.sh

- Use `sync force`, not `publish`: `publish` never deletes, so renamed or
  moved notes leave their old copies on the site. `sync force` also
  removes notes that no longer exist in the vault, so the site mirrors
  `Public/` exactly.
- Drawings reach the site as PNG exports (see Drawings), which the plugin
  publishes like any embedded image. Keep the plugin's `useExcalidraw` off.
  It would publish the raw `.excalidraw.md` files, and the site shows those
  as text dumps: Quartz's Excalidraw plugin isn't installed in the site
  build, and it couldn't render embeds inside notes anyway.
- Non-note files (PDFs, images, SVGs, …) are mirrored by
  `.claude/scripts/sync-media.sh`. The plugin doesn't publish PDFs, never
  removes old media, and its media cleanup sees every PDF as unused. The
  script adds, updates and removes files under `content/` so they match
  `Public/`, via a sparse clone in `~/.cache/quartz-media-sync`.
  `--dry-run` previews.
- Known site bug: `![[x.svg]]` embeds show blank (Quartz renders them as
  `<object>` with an unfixed path). Use PNG for images in `Public/`. The
  ΜΑΣ012 figures (`.claude/scripts/mas012_figures.py`) are 200-dpi PNGs
  embedded as `![[name.png|W]]`, where W = pixel width / 200 × 96 keeps
  their natural display size.
- Don't use arbitrary file publishing (`publish action=arbitrary`) or the
  plugin's `media clean`: the first copies files to the repo root by their
  full vault path (`Public/…`), outside `content/`, so Quartz never serves
  them; the second would delete every PDF.
- Use `Public/**`, not `Public/**/*.md` — the latter misses notes directly
  in `Public/` (e.g. `Public/index.md`, the site homepage).
- `state=publish` only sets the flag; never use `toggle`, `unpublish` or `unset`.
- The same command also runs automatically as a Stop hook in
  `.claude/settings.json`; keep the two in sync if either changes.
