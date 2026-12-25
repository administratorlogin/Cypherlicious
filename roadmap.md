# Cypherlicious roadmap

**Current release [3.10.1](index.html)** · [Focused checks passed](testing.md#3101-checks) · [322 library entries](query-audit.md) · [Live CE and Enterprise verification pending](compatibility.md)

**Next priority** · Extend explanations of parsed clauses and review the remaining expression gaps. See the [handoff review](handoff-review.md) for earlier editing decisions.

The milestones below are proposed targets. Check items off only after recording the result in [testing.md](testing.md). Track shipped changes in the [changelog](changelog.md) and outstanding limitations in [known issues](known-issues.md).

**Open release check** · Reopen an actual downloaded HTML file in a browser that permits local file navigation. See [testing](testing.md).

## Editor and builder milestones

**Goal** · Edit a library query or pasted Cypher, switch modes and keep every change. When only part of a query can be edited visually, show exactly which part and preserve the rest.

[Recorded baseline](testing.md#351-checks) · Of 322 library entries, 2 open in Basic and 116 in Advanced. The other 204 stay in text with a reason. These counts include duplicate bodies. Advanced already supports grouped `WHERE` conditions. Negation and expressions are the next gaps.

**Measure at each milestone** · Publish results in [testing.md](testing.md).

- Count fully visual, partially visual and text-only entries separately. The three counts must total 322. Compare only fully visual entries with the original 118.
- List changed outcomes by ID and the first remaining blocker for each incomplete conversion. Once the parser exists, report round-trip passes, mismatches and unsupported inputs separately.
- Confirm all original IDs and bodies are unchanged. Record the suite result, page errors, widths checked at 320, 375, 390 and 768 CSS pixels, and physical devices tested or still untested.

### 3.6.0 · Shared tokenizer and context-aware completion

- [x] Record the first blocker for each text-only import by library ID in the [conversion baseline](visual-import-baseline.csv).
- [x] Share token handling across preview highlighting, delimiter checks, write warnings and completion. Preserve queries and save formats.
- [x] Offer context-aware suggestions with a visible touch button, Ctrl+Space, arrow keys, Enter and Escape.
- [x] Add Advanced advisories for unbounded depth, fully unlabeled matches and missing final limits on queries returning non-aggregate items.
- [x] Confirm that SpecterOps documents both relationship shortcuts. Report catalog absence as a local observation.

[Offline test results](testing.md#360-checks) · Server-specific string escaping and shortcut behavior remain part of deployment verification.

### 3.6.1 · Editor search and navigation

- [x] Add Replace all, case-insensitive search, match counts and Go to line.
- [x] Preserve indentation on Enter and toggle comments with Ctrl+/.

### 3.6.2 · Editor advisories and snippets

- [x] Offer opt-in bracket and quote pairing. Keep Tab available for keyboard navigation.
- [x] Link advisories to their source positions. Check result clauses, local label and relationship names, simple variable scope, pagination, unbounded depth and undirected shortest paths. Flag disconnected matches in simple patterns.
- [x] Add editable snippets for listing, counting and filtering nodes.
- [ ] Verify on physical iOS VoiceOver and Android TalkBack. Defer complex scope analysis to the parser milestone.

### 3.7.0 · Builder expressions that real queries need

- [x] Support NOT on conditions and groups, named WITH constants and explicit empty strings.
- [x] Compare toLower, toUpper, size and coalesce results. Provide an older-than helper for epoch seconds evaluated at query time.
- [x] Carry variables forward, add custom labels and show catalog traversal metadata in relationship suggestions.

[147 visual conversions](testing.md#370-checks) · 29 more than the baseline. Use 3.7.0 or later for the extended Advanced fields.

### 3.7.1 · Visual WHERE and property access

- [x] Label WHERE sections and condition joins on applicable cards.
- [x] Accept qualified property references in WHERE and narrow suggestions by variable. Verify property editing, clipboard restore and imported WITH filters.

### 3.8.0 · Viewing and editing imports

- [x] Place the source viewer and text editor beside the input and keep them available for text fallback.
- [x] Locate import errors when the scanner or parser can identify the source position. Keep the original text for editing.
- [x] Verify viewing and editing all 322 bundled queries and recheck all 147 visual conversions.

### 3.8.1 · Adjust values in imported queries

- [x] Add an optional **Adjust values** panel with named and numbered source locations for supported property comparisons.
- [x] Replace only the selected literal in one undoable edit. Preserve comments, whitespace and quoting. Add a limit control for a recognized single read-only statement.
- [x] Verify exact generated output and legacy clipboard restore for the Basic builder’s Azure creation-date filters.
- [x] Measure current coverage. 101 of 322 bundled queries offer supported value fields, including 63 of 175 text-only entries. The app still has 147 fully visual conversions.

### 3.8.2 · Reopen more builder queries

- [x] Reopen supported one-hop path wrappers and homogeneous literal UNWIND lists. For relationship ranges, normalize the spelling only when both bounds were omitted.
- [x] Locate the second relationship on unsupported multi-hop imports and keep the full query editable as text.
- [x] Retain all prior visual imports and add 22 Advanced imports. Current coverage is [169 of 322](visual-import-3.8.2.csv).

### 3.8.3 · Editor pairing and smaller download

- [x] Skip past an adjacent closing bracket when pairing is enabled. Typing inside a string and typing with pairing disabled still insert the character.
- [x] Add Find previous and show the current match number. Search wraps in both directions and supports Enter and Shift+Enter from the search field.
- [x] Use the smaller embedded logo. The standalone download is 0.81 MB, down from 1.44 MB. Both themes passed the offline render check. [Verification](testing.md#383-checks)

**Deferred from the review**

- [ ] Revisit dialogs for sandboxed previews. The proposed rewrite failed existing checks for editor confirmations and collection rollback. Verify cancellation, error handling and rollback on a standalone page and in a sandboxed preview before including it.
- [ ] Revisit stricter Advanced validation for variable name collisions and control characters. The proposed rules hid two saves created in 3.8.2 and moved their editable copies to text mode. Keep existing saves visible and recoverable. Consider an advisory first, or provide a way to open the original Cypher before enforcing stricter rules.

### 3.8.4 · Recover the text of visual saves

- [x] Keep the generated Cypher alongside the controls when saving from Basic, Advanced or a report. Include it in JSON backups.
- [x] Compare the saved text against the builder output at the original timestamp. If the controls cannot reproduce the query, keep the entry available and offer **Open saved text**.
- [x] Verify recovery from a backup with changed output or newer state, and check relative dates at both save and reopen time. [Verification](testing.md#384-checks)

### 3.8.x · Parser, printer and visual import fixes

- [ ] Close gaps where plain Cypher emitted by the existing builder cannot reopen visually. Expand support for additional plain Cypher forms as the parser develops. Track live Azure date semantics separately from the fixed local round trip. Prove any relationship range equivalence in the parser and round-trip tests before accepting it.
- [ ] Preserve the source range of each supported clause and track comments. Prefer editing the affected range in place when that preserves comment placement. Keep the full source available and leave ambiguous cases in text.
- [ ] Gate new imports on the same token comparison and the existing scope rules. Check copy, saves, recovery and rename behavior alongside the parser changes.

The handoff measured 182 possible conversions in a scratch run with comments removed and 211 after prototype parser changes. These are exploratory figures. The earlier baseline was 147 of 322. Release 3.8.2 supports 169 visual imports.

#### Parser acceptance criteria

Run the new parser alongside the importer until it preserves all supported cases. Retain input and complexity limits.

- [ ] Parse read-only patterns, `WHERE` expressions, `WITH`, `UNWIND`, projections, sorting and pagination. Track comments and source positions on each node.
- [ ] Reject unsupported input with a reason and a position. Never guess.
- [ ] Reuse the Advanced compiler to regenerate supported queries. Check identifier case, literal values, explicit groups, order and comment preservation separately.
- [ ] Round-trip invariant — tokens of the printed query equal tokens of the input, after only the documented normalisations (whitespace, keyword case, supported function names, quote style, final semicolon).
- [ ] Run the invariant across all 322 entries. Publish the pass rate and a reason for every failure.
- [ ] Extend source locations to compiler and round-trip failures where a position can be established. Offer formatting only as a previewed, undoable edit after round-trip checks pass.

**Ready when** 322 of 322 either round-trip or fail with an explicit reason, no library body is altered, and parsing never blocks editing, copying or saving.

### Save and library usability follow-ups

- [ ] Offer **Replace** or **Keep both** when a save name already exists. Confirm the exact item being replaced and preserve the ability to keep both copies.
- [ ] When another tab pauses autosave, offer to load the latest stored draft or keep the current local draft. Preserve a recovery copy before switching and check for newer writes before saving again.
- [ ] Evaluate **Visual**, **Values only** and **Text** badges after the eligibility checks are shipped. Derive badges and filters from the same import and editing checks used to open the query.

### 3.9.0 · Raw cards and partial visual import

Let users edit supported filters without losing the rest of a pasted query.

- [x] Provide a text fallback for new visual saves whose original Cypher cannot be regenerated. See [3.8.4](#384--recover-the-text-of-visual-saves).
- [x] Verify previous editable copies and saves against the Cypher generated by 3.8.4. Cover versions 1 to 4, including the two 3.8.3 review regressions.
- [x] Show raw cards for the pattern, WHERE and result clauses. Offer literal controls only for independent top-level property comparisons against names bound by the supported pattern.
- [x] Preserve source bytes outside the selected value. Store edits in the existing editor state for Undo, Redo, recovery and named saves.
- [x] Keep graph changes, multiple statements and ambiguous clause boundaries in text. Use **Select in query text** to edit raw spans.
- [x] Record 169 full visual imports, 21 partial imports and 132 text only imports. [Coverage](visual-import-3.9.0.csv)

Follow-up work includes grouped predicate controls, richer expressions and multiple MATCH clauses. Raw cards preserve structure and bindings by keeping changes to that structure in the text editor.

### 3.10.0 · Multi-hop MATCH cards

- [x] Support up to six ordered relationships in one plain MATCH card. Preserve arrow directions, range bounds and path variables. Verify older single-hop state, rename review, keyboard controls and narrow layout in Chromium.
- [x] Show the number of ordered relationships in the flow description. Record visual coverage for all 322 entries. [Coverage](visual-import-3.10.0.csv)

### 3.10.1 · Calculated comparisons and grouped filter edits

- [x] Add typed operands for one arithmetic operation on the right side of an Advanced comparison. Preserve explicit parentheses and variable scope.
- [x] Support all four ordered epoch-second date comparisons. Check an existing saved date filter against its original Cypher.
- [x] Preserve source bytes when changing supported literals in grouped WHERE conditions. [Coverage](visual-import-3.10.1.csv)

### 3.10.x · Expressions and explanations

- [ ] Use the import audit to prioritize additional typed expressions, including arithmetic in projections and expressions with more than one operation.
- [ ] Extend the local explainer to parsed queries. Identify fragments it cannot explain.
- [ ] Preview conversion of a literal to a named `WITH` constant. Check variable scope before applying it.
- [ ] Query review checklist panel — read-only, bounded, labelled, limited, fixture-tested. Ties into the 3.5.3 evidence process.
- [ ] Consider saved-query export after verifying the target format against official documentation.

**Open device check** · Verify touch editing and screen reader behavior with multi-hop cards on physical devices.

### 3.11.0 · Two-way sync and workspace

Offer synchronization only after the corpus audit and only for queries with a proven lossless round trip. Keep independent editing available.

- [ ] Treat text as authoritative. Reparse edits to update cards. Apply a card edit only to the intended source range and preserve the previous draft.
- [ ] Freeze stale controls on parse failure or conflicting changes. Show a reason and a link to the problem. Never overwrite newer text.
- [ ] Single undo history across both modes.
- [ ] Multi-tab workspace for comparing versions. Respect the existing limit on stored copies on phones.
- [ ] Limit share links to public library IDs. Keep private values and drafts out of URLs.
- [ ] Command palette and keyboard shortcut sheet.

**Ready when** ten mode switches without edits leave the source byte-identical, undo works across modes, conflicting edits survive recovery and physical device checks are recorded.

## Open checks · Mobile editing and accessibility

- [ ] Check the first screen at 390 × 844 CSS pixels. Prioritize load, edit, preview and copy. Group secondary actions only if keyboard focus, undo and recovery remain easy to reach.
- [ ] Evaluate an optional symbol row for the existing mobile editor. Test cursor position, selection and on-screen keyboard behavior on physical devices.
- [ ] Keep highlighting in the preview until an in-editor overlay and line numbers pass selection, input composition, scrolling and screen-reader checks on physical devices.
- [ ] Test Safari on iOS with VoiceOver and Chrome on Android with TalkBack. Record browser and OS versions. Cover suggestions, grouped conditions, step ordering, validation and clipboard denial.
- [ ] Check portrait, landscape, 200% zoom and the on-screen keyboard. Try a compact Save and Copy bar only when normal actions are offscreen. Keep touch targets at least 44 CSS pixels tall.
- [ ] Keep focus on the relevant field after validation, undo and recovery. Verify that every drag action has a usable button or keyboard alternative.

**Ready when** a user can edit a nested draft, correct a hidden error, reorder a step, undo, save and copy on both devices without an obscured field or unreachable control. Record any untested device explicitly.

## Outstanding deployment evidence

The 3.5.3 release provides the worksheets and test cases. The tasks below require results from real deployments or representative installed schemas.

Start collecting evidence in parallel when authorized test environments are available. Publish verified labels only for the combinations actually tested.

- [ ] Record CE and Enterprise independently, including edition, version, backend where known, fixture revision and test date.
- [ ] Use read-only synthetic fixtures for nulls, mixed case, dates, duplicates, empty results and missing data. Compare expected columns, types, counts, ordering and path shapes. Exclude graph-changing examples.
- [ ] Distinguish unsupported syntax, unavailable schema, incomplete collection, valid empty results and untested behavior. Link each verified status to a reproducible test record.
- [ ] Verify backend differences in regex escaping and relative date expressions with benign fixtures. Use advisory messages for verified portability differences and keep the original bundled query bodies intact. Keep fixed date values on existing saves unless the user changes them.
- [ ] Check Unicode and long-query handling in the Run URL. Record confirmed limits by deployment.
- [ ] Extend the 3.5.3 name comparison only after checking a representative installed OpenGraph schema. Keep unknown coverage visible.

**Ready when** the [compatibility matrix](compatibility.md) identifies evidence for each verified claim. Offline parsing and successful clipboard restoration alone cannot establish deployment support.

## Maintenance and load size

- [x] Re-encode the embedded logo and verify rendering in both themes. See [3.8.3](#383--editor-pairing-and-smaller-download) for the file size and the open release check above for local file navigation.
- [ ] Add golden compiler cases and compatibility fixtures before considering a source split. Any build change must still produce a single standalone HTML file and preserve old saves, drafts and export formats.
- [ ] Evaluate a Content Security Policy with download, clipboard, offline startup and the external Run link covered by regression checks.

## Every release

- Update [index.html](index.html) directly. **Never change [index_old_stable.html](index_old_stable.html).** Preserve earlier versioned builds and the single-file offline workflow.
- Preserve all SpecterOps entries, IDs and original query bodies. Obtain explicit permission before removing functionality or code.
- Preserve save versions 1–4, both editable copy formats and recovery behavior at the 31st edit. Test undo and redo.
- Keep diagnostics advisory. They must leave generated text unchanged and never disable copying or saving. Retain existing validation errors, keep graph-changing examples in text with warnings and leave execution outside the offline app.
- Run `python review_test.py index.html` with the historical files listed in [testing.md](testing.md). Add a regression test for each fixed bug. Check old saves, drafts and collection imports.
- Update the title, header, changelog, roadmap and test record. Verify the published file against the tested copy and confirm the stable backup is unchanged.

## Cleanup requiring explicit approval

- Consider consolidating the two builder copy branches after tests cover the distinct v1 and adv1 markers. Keep both formats.
- Consider a shared history-size constant for the 30-entry checks in checkpoint and draft recovery. Verify the 31st edit, undo and redo before any consolidation.
- Retain QueryKit import aliases, storage keys, manual copy and temporary storage. These are compatibility and recovery paths. No feature removal is recommended from this review.

## Completed milestones

### 3.5.3 · Offline compatibility checks

- [x] Add separate CE and Enterprise worksheets with version, backend, query surface, permission level, test date and fixture revision.
- [x] Publish [ten read-only test cases](fixtures/synthetic-v1.json) with expected output. Cover mixed case, dates, duplicates, nulls, empty results, missing properties, ordering and a directed path projection.
- [x] Compare manually entered rows, separate failure categories and export an observation record. Leave all live claims unverified.
- [x] Compare a supplied list of OpenGraph names with the local catalog. Show unknown kinds explicitly. Check that collector records cannot be mistaken for installed graph schemas.

[Offline test results](testing.md#353-checks) · [Recording guide](compatibility.md#recording-a-run)

### 3.5.2 · Advanced Builder integration

- [x] Switch between text and visual modes without silently losing edits. Preview differences and retain the previous version. Explore multiple working tabs.
- [x] Evaluate editor autocomplete, line numbers, find and replace, indentation, syntax diagnostics and full-screen mobile editing.

The editor holds one alternate version in the draft. This limits the number of copies stored on a phone. Use named saves for additional versions. A multi-tab workspace remains a possible follow-up. The editor has on-demand completion, cursor coordinates, literal search and replacement, indentation, delimiter checks and a full-screen layout. A line-number gutter and persistent mobile action bar remain deferred pending device checks.

See the [test record](testing.md#352-checks) for timing, phone-width checks and outstanding hardware tests. The [library audit](query-audit.md) lists all 112 descriptions still to review.

#### Predictable Advanced editing

- [x] Show which later references a rename or move would affect. Offer a review step before applying related edits. Preserve manual edits and single-action undo.
- [x] Make remaining step-level errors point to the relevant field where possible. Test long aliases, maximum-size condition lists and a 20-step draft.
- [x] Show the calculation time for relative dates. Use one timestamp for the preview and clipboard payload within each action. Test with a simulated clock.
- [x] Extend round-trip tests for Paths, quoted text, Unicode, backslashes, legacy saves, modified restore comments and custom report days. Evaluate quoted identifiers on synthetic data before adding controls.

**Ready when** undo restores the prior query text and aliases, rejected imports preserve the draft, and preview and copied query bodies agree at a time boundary. Compare editing timings with the [3.4.1 baseline](testing.md) using the same workload.

#### Library documentation and provenance

- [x] Replace generated descriptions in reviewed batches. Start with 20 of the 132 entries lacking individual summaries or review notes. Track the remaining count by report ID in the [audit](query-audit.md).
- [x] Show data requirements, source revision, estimated output and existing row caps together. Preserve each report’s original behavior. A numeric LIMIT was found in 155 entries.
- [x] Review the 86 different-revision text differences and four snapshot-only IDs. Record decisions separately from changes to the embedded library. Retain both duplicate pairs and their saved references.
- [x] Verify that all seven known graph-changing examples retain warnings and launch confirmation in every applicable view.

**Ready when** every newly reviewed description has a source and report ID, all 322 original entries still resolve, and existing saved queries and collection references reopen correctly.

### 3.5.1 · Intelligent imports and visual conversion

- [x] Distinguish restored builder data, recognized reports, fully supported visual queries and text-only imports. Explain unsupported clauses. Preserve the full original whenever conversion is uncertain.
- [x] Measure round-trip coverage across all 322 entries. Check comments, literals, aliases, optional patterns, nested groups and return order before offering conversion.

[Coverage results](testing.md#351-checks) · 118 visual conversions and 204 text fallbacks. All 322 original entries are preserved.

### 3.5.0 · Cypher editor and personal copies

- [x] Open a blank editor, paste plain Cypher or edit a copy of a library report. Retain the report ID and revision. Keep original queries unchanged.
- [x] Support undo, redo, draft recovery, local saves, JSON transfer, plain copy, a highlighted preview and comparison with the original. Protect unsaved edits and confirm launches of free-form text.
- [x] Check simulated phone layout, long lines, exact text preservation, restoration and graph-change warnings. Describe validation limits.

### 3.4.2 · Draft recovery and backups

- [x] Show whether the current draft is saved locally, temporary, paused by another tab or waiting for recovery. Keep an export action within reach when storage fails.
- [x] Put saved-query and collection exports together. Explain what each contains, including plain-text notes and history. Keep both existing formats readable.
- [x] Preview import counts, conflicts and rejected entries before merging. Let the user cancel without changing stored data.
- [x] Test reloads, temporary storage, quota errors, competing tabs, pending filters and nested groups.
- [ ] Reopen the actual HTML file on supported browsers. Managed Chromium blocked local file navigation.

**Recovery target** · A backup restores names, queries, stars, tags, collections and notes in a fresh browser profile. A failed or canceled import leaves existing data intact. A stale tab cannot silently overwrite a newer draft.

- [x] Keep a resumable report or Advanced query when returning to the builder or library results. Give source metadata its own line on phones.

### 3.4.1

- [x] Make optional target filtering explicit and test recovery, undo and mobile widths.
- [x] Reduce repeated work in the Advanced panel and profile a 20-step draft.
- [x] Improve focus, keyboard shortcut discoverability and inline error descriptions.

### [3.4.0](Cypherlicious_v3.4.0.HTML)

- [x] Add an interactive outline with variable names, step errors and direct navigation.
- [x] Support pointer and keyboard reordering with undo and redo.
- [x] Explain steps and estimate columns locally without executing a query.
- [x] Compare library content, saved states and collection imports with 3.3.9.

### [3.3.9](Cypherlicious_v3.3.9.HTML)

- [x] Add full-text search, combined filters, sorting and persistent layouts.
- [x] Keep personal stars, tags, collections and recent history separate from community votes.
- [x] Add collection export and merge, source details, template previews, duplicate references and offline help.
- [x] Verify all 322 entries against 3.3.8 and recheck same-revision differences.

### [3.3.8](Cypherlicious_v3.3.8.HTML)

- [x] Search for variables, properties and functions with contextual hints.
- [x] Display inline validation, step counts, first-error navigation and advisory warnings.
- [x] Duplicate steps and conditions, toggle all cards and preview the query while editing.
- [x] Check previous saves, aliases, mobile widths and keyboard selection.

### [3.3.7](Cypherlicious_v3.3.7.HTML)

- [x] Add nested AND and OR groups to Advanced MATCH and WITH conditions.
- [x] Collapse steps and reopen them from navigation or pagination errors.
- [x] Add node property suggestions with direct alias tracking.
- [x] Check nested layouts at 320, 375, 390 and 768 CSS pixels.
- [x] Test prior-release saves and clipboard restoration.

### [3.3.6](Cypherlicious_v3.3.6.HTML)

- [x] Compare Advanced controls with the official [syntax reference](compatibility.md).
- [x] Add live scope hints, step navigation and refreshed suggestions.
- [x] [Audit all 322 reports](query-audit.md) and flag seven graph-changing examples.
- [x] Expand [offline testing](testing.md) to cover edited report windows, scope and warning behavior.

### [0.3.5](Cypherlicious_v0.3.5.HTML)

- [x] Preserve unfinished limits across type switches, draft restoration and history. In 0.3.4, typing `1e` and switching from Users to Computers and back silently selected All.
- [x] Provide separate editable and plain report copies, including the manual fallback.
- [x] Explain the scope of local validation and link advanced SKIP and LIMIT errors to their fields.

### Historical 0.3.5 regression record

Eight offline Chromium tests passed against the standalone HTML loaded in memory. Clipboard success and denial were simulated. No live BloodHound instance was contacted.

| Check | Result |
| --- | --- |
| Initial layout and IDs | No duplicate IDs or horizontal page overflow at 320, 375, 390, 768 and 1280 CSS pixels |
| Report round trips | All 322 restored the selected report with a nonempty preview. Changing days changed all six adjustable bodies |
| Objects and Count | All 82 unfiltered queries across 41 types retained the same text after an editable round trip |
| Limit bounds | 1 and 100000 accepted, 0 and 100001 blocked |
| Incomplete limit | Switching types kept Copy, Save and Run disabled |
| Recovery | In-memory draft restoration, Count, clear, undo and redo passed |
| Report clipboard | Both formats, required hostname, manual fallback and 320 px width passed |
| Advanced | RETURN skip and limit errors, focus, correction and editable round trip passed |
