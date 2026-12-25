# Cypherlicious changelog

## [3.10.1](index.html) · Calculated comparisons and grouped filter edits

- Edit one arithmetic operation on the right side of an Advanced WHERE comparison. Operands can be numbers or references to in-scope variables and properties.
- Compare epoch-second properties with a relative cutoff using any of the four ordered comparison operators.
- Edit supported values inside Boolean groups in the partial editor. Fourteen more bundled queries now offer partial editing, and five previously partial queries gained more fields. [Coverage by query](visual-import-3.10.1.csv)

## [3.10.0](index.html) · Multi-hop MATCH cards

- Edit up to six ordered relationships in one Advanced MATCH or OPTIONAL MATCH card. Each hop keeps its direction, types, range and node. Path names and variables stay available to filters and projections.
- Import 29 more bundled queries fully into Advanced. Of the 322 entries, 198 now support full editing and 21 support partial editing. [Coverage by query](visual-import-3.10.0.csv)
- Includes the partial editor developed for 3.9.0. That build was kept local.

## [3.9.0](index.html) · Partial visual editing

- Open supported filter values in a partial editor when the full query cannot open in Basic or Advanced. Raw cards show the original clauses and can select them in Query text.
- An edit replaces only the selected literal. Comments, line endings and surrounding expressions stay in the saved text. Undo, Redo, draft recovery and named backups use the existing editor state.
- The library audit found 169 full visual imports, 21 partial imports and 132 text only imports. [Coverage by query](visual-import-3.9.0.csv)

## [3.8.4](index.html) · Saved query text recovery

- Save the generated Cypher alongside Basic, Advanced and report controls. Choose **Open saved text** to edit the exact generated query as a personal copy.
- If a builder can no longer reproduce the saved query, keep it in Saved queries with its original Cypher. JSON export and import preserve that text alongside the controls.

## [3.8.3](index.html) · Editor search and bracket pairing

- Use **Find previous** or **Find next** to cycle through matches. The editor shows your position in the results. Press Enter or Shift+Enter from the Find field to move forward or backward.
- When bracket pairing is on, typing the closing bracket at the cursor moves past it. For example, typing `count(n)` produces one closing parenthesis.
- Reduce the standalone HTML download from 1.44 MB to 0.81 MB with a smaller embedded logo.

## [3.8.2](index.html) · Reopen more queries visually

- Reopen supported single-relationship shortest-path wrappers and literal lists in UNWIND. Normalize a fully open relationship range to the builder’s unbounded spelling.
- Point a multi-hop import warning at the second relationship and keep the query available for text editing.
- Open 22 more bundled queries visually. [Import comparison](visual-import-3.8.2.csv)

## [3.8.1](index.html) · Adjust imported query values

- Use **Adjust values** in the text editor to edit supported string and numeric property comparisons. Each edit preserves the rest of the source and can be undone.
- Add, change or remove **Result limit** on a recognized single read-only statement.
- Reopen the Basic builder’s Azure creation-date output from plain Cypher. Existing editable copies still restore.

## [3.8.0](index.html) · View and edit imported queries

- Put **View query** and **Edit Cypher** beside the import input. The read-only viewer and editor use the same source, including text from a file.
- Show a line number for visual import errors that have a source location. Use **Edit at issue** from import or **Jump to issue** after checking visual editing in the editor.

## [3.7.1](index.html) · Visual WHERE filters

- Find the WHERE section on MATCH, OPTIONAL MATCH and WITH cards. Use AND or OR to combine filters.
- Type a qualified property such as `n.name` in the property field. Type `n.` for suggestions for that variable. Projection and reference fields also filter property suggestions by variable.

## [3.7.0](index.html) · Advanced conditions and imports

- Negate a condition or group, compare a function result, use an explicit empty string and set an age in days for epoch-second timestamps.
- Define named WITH constants, carry variables forward and add custom labels. The relationship picker shows traversal metadata from the local catalog.
- Open 29 more library entries visually. See the [per-entry comparison](visual-import-3.7.0.csv).
- Use version 3.7.0 or later for copies using the new controls. The Advanced state format retains version 3 with optional fields. Earlier readers may ignore new fields or reject them.

## [3.6.2](index.html) · Editor advisories and snippets

- Select an advisory to jump to the relevant text. Local checks cover missing result clauses, names absent from the bundled catalog, simple variable scope, pagination and potentially expensive patterns.
- Enable bracket and quote pairing and insert editable read-only snippets from **Find, replace and edit**.

## [3.6.1](index.html) · Find and edit

- Search without regard to case, see match counts, replace all matches in one undoable edit and jump to a line.
- Preserve indentation on Enter and toggle line comments with Ctrl+/ or Command+/.

## [3.6.0](index.html) · Cypher editor suggestions and warnings

- Use local suggestions for labels, relationship types, properties and variables. Open **Complete word** below the editor or press Ctrl+Space, then choose a suggestion with the arrow keys and Enter.
- Share token handling across highlighting, delimiter checks and write warnings. Preserve quoted names, comments and literal values in the preview.
- Add Advanced notes for missing result limits, unbounded depth and unlabeled matches. Identify relationship names absent from the bundled catalog.
- Record the first visual import blocker per library entry in the [conversion baseline](visual-import-baseline.csv).

## [3.5.3](index.html) · Offline compatibility checks

- Add separate CE and Enterprise worksheets under **Cypher reference → Compatibility checks**. Export observations with deployment details and the fixture revision.
- Include a [ten-case read-only test pack](fixtures/synthetic-v1.json). Compare typed rows, ordering, column names and path projections. Distinguish an expected empty result from a missing fixture or unsupported query.
- Compare supplied OpenGraph names with the local catalog. Unknown names stay visible. No deployment has been certified by these offline checks.

## 3.5.2 · Compare and recover edits

- Review differences between visual controls and editor text before switching. Keep one previous text version through recovery or draft export.
- Expand the editor on small screens. Find exact text, replace the selection, change indentation, complete a word and check the cursor position and delimiters.
- Review affected references before renaming a variable or moving a step. Undo the operation in one action. Basic relative-date copies now share the preview timestamp.
- Add 20 reviewed descriptions and show platform, recognized labels and numeric limits in Details. The [audit](query-audit.md) records 112 pending descriptions and the decisions for differing revisions. The catalog bodies are unchanged.

## 3.5.1 · Intelligent imports and visual conversion

- Preview the suggested destination for pasted queries and files. Select a source when two library entries have identical text.
- Open supported reports in visual controls or use **Check visual editing** from the editor. Keep the input in **Resume editor**. Unsupported conversions explain why the complete text stays available.
- Preserve direct Boolean property tests in Advanced Builder. The **ACEs across trusts** example can now open as visual steps.
- [Offline regression results](testing.md#351-checks) cover all 322 entries. The original catalog and historical builds are unchanged.

## 3.5.0 · Cypher editor

- Edit a personal copy from a report or its library details. Compare with the source, restore the original or undo changes. The 322 bundled entries remain unchanged.
- Start a blank query or use **Load query → Edit Cypher** for pasted text or files. Resume the editor after returning to the builder.
- Save named copies, export and restore them with their original text, or copy plain Cypher. Every editor launch requires confirmation. Highlighting and warning hints do not validate queries.

## 3.4.2 · Recovery and backups

- Resume the last report or Advanced query from the basic builder. Source information now has its own row on mobile.
- See draft status and use Backups for separate saved-query, collection and draft files. Recovery checks for edits from other tabs.
- Review conflicts before import. Failed writes leave the existing list or collection intact.

## 3.4.1 · Target selection, accessibility and performance

- Optional relationship targets now offer Any object, Specific name and Name pattern. A restricted target type keeps its type. Required targets retain their existing fields.
- Hide unused fields and wildcard hints. Incomplete selections show an inline error and pause Copy, Save and Run. Undo, draft recovery and type switching preserve incomplete edits.
- Reuse catalog property hints, shared scope calculations and unchanged outline content. Announce Advanced validation status and expose keyboard shortcuts to assistive technology.
- Passed 35 offline tests. The query compilers, all 322 library records and the stable backup are unchanged.

## Default build

Promoted v3.4.0 to [index.html](index.html). Preserved the original v0.3.4 file byte for byte as [index_old_stable.html](index_old_stable.html).

## [3.4.0](Cypherlicious_v3.4.0.HTML) · Advanced Builder 2.0

- Select a numbered outline card to open its editor. Error counts and variable names update as you edit.
- Drag a grip to another position or focus an outline button and press Alt + ↑ or ↓. Escape cancels a drag. Existing move buttons and undo/redo remain available. RETURN stays last.
- Open **Explain steps** for a plain-language overview or **Estimated columns** for column names, likely types and expressions. The live preview now highlights Cypher syntax.
- Preserved both query compilers, all 322 library records and previous HTML files. Existing saves and collection formats remain unchanged.

Export local saves and personal collections before switching filenames. See [testing](testing.md) and [limitations](known-issues.md).

## [3.3.9](Cypherlicious_v3.3.9.HTML) · Query Library 2.0

- Browse richer cards, compact rows or category groups. Search query text, descriptions, names, IDs, personal notes and tags. Combine filters and sort by name, votes or recent use.
- Star entries, organize them in named collections and add local notes. Export and merge collection JSON from **My collections**. The saved builder query export remains separate.
- Open Details for the original template, revision, source, inferred output, editable parameters and duplicate references. Copy the name, original Cypher or Markdown. Load the template to edit values or copy restore data.
- Search the offline Cypher reference from either panel. Confirm before replacing an edited draft.
- Preserved all 322 entries, including the two identical-body pairs. The 132 entries without a summary or review note now show generated context. See the [audit](query-audit.md).
- All 28 [offline tests](testing.md) passed. Browser storage can vary by file path. Export your work before switching files and protect exports containing private notes.

## [3.3.8](Cypherlicious_v3.3.8.HTML) · Autocomplete and inline validation

- Search variables, properties and functions with keyboard or touch. Function hints describe expected arguments. Property hints use local filters and direct aliases.
- Check errors near their controls, see counts on collapsed steps and jump to the first detected error. Sort choices refresh as aliases change.
- Review advisory warnings for repeated conditions, unused names, unknown properties and likely type mismatches. Custom properties remain editable.
- Duplicate steps and conditions, expand or collapse all steps and toggle live preview. Wide screens show the preview alongside the builder.
- All 22 [offline checks](testing.md) passed, including previous saves and editable copies. The embedded library and earlier HTML releases are unchanged.

Export existing saves before changing local filenames. [Known limitations](known-issues.md) include incomplete type information and unverified live deployments.

## [3.3.7](Cypherlicious_v3.3.7.HTML) · Advanced panel

- Nest AND and OR condition groups up to three levels in MATCH and WITH steps. Empty groups block copying until completed or removed.
- Collapse individual steps or RETURN without changing the query. Jump navigation and the pagination error link reopen collapsed cards.
- Suggest properties from the local node catalog, including direct WITH aliases. Custom property names remain editable.
- Use wrapping controls, larger touch targets and 16 px input text on narrow screens.
- All 16 [offline tests](testing.md) passed. The 322 embedded report bodies and all earlier HTML files remain unchanged.

**Compatibility** — Export your existing saves before changing filenames. The new build reads previous flat conditions. Use 3.3.7 or later to reopen nested groups. Collapse state is temporary.

## [3.3.6](Cypherlicious_v3.3.6.HTML) · Advanced panel and query audit

- Added numbered steps, jump navigation, live names after each step and refreshed variable suggestions.
- Marked seven graph-changing examples and added confirmation before opening them in BloodHound.
- Compared 322 reports against the supplied snapshot. Preserved all report bodies, earlier HTML files and save formats.
- Passed 11 offline Chromium tests. See [testing](testing.md), [compatibility](compatibility.md), [audit](query-audit.md) and [known issues](known-issues.md).
- This release follows 0.3.5 using the requested 3.3.6 numbering.

## [0.3.5](Cypherlicious_v0.3.5.HTML) · Stability and usability

- An incomplete numeric limit now stays invalid after switching object types, undoing edits or restoring a draft. Re-enter a number or choose **Clear limit** to request all rows. Count still works independently.
- Reports now offer **Copy editable** and **Copy Cypher only**. Editable copies preserve the existing restore comment. Both formats may include typed values. The manual copy dialog follows the same choice.
- Advanced queries distinguish local checks from deployment compatibility. Invalid SKIP and LIMIT values link to the relevant field. Other compiler errors remain in the preview.
- All eight offline Chromium regression tests passed, including 322 report round trips and 82 object/count cases. See the [roadmap](roadmap.md) for coverage and remaining checks.

**Upgrading locally** — Export saved queries and preserve the current draft before opening the new file. Browsers can isolate storage by file path. The original index.html and clipboard and save format versions are unchanged.

## 0.3.4 · Reviewed baseline

The uploaded file matched index.html byte for byte. The baseline review identified an incomplete limit becoming unlimited after switching types. Four regression tests passed and one reproduced that bug.

SHA-256 `9493f2ceb576cfa77f6feefdb489874cbab996a839151cd18a3a75545677a85b`

## Release practice

Publish future releases directly to `index.html`. Never change `index_old_stable.html`. Preserve existing versioned HTML files. Update the version in the title and header, changelog.md and roadmap.md for each release. Get explicit permission before removing code or functionality.
