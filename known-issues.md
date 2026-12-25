# Known limitations · 3.10.1

- Compatibility worksheets last until reload. They are separate from draft recovery, named queries and collection backups. Export observations before closing the page. Select **New worksheet** before recording another deployment in the same edition.
- A comparison checks manually entered JSON. It cannot confirm what ran on the server. Column names, case, order and JSON types must match. A path is checked through its projected endpoints, relationship type and hop count.
- Offline OpenGraph comparison checks exact names in a simplified list. Collector exports and raw graph data are intentionally outside that input format. Unknown names can belong to legitimate extensions.

- **Previous version** holds one alternate editor copy. Replacing the editor again can displace an earlier version. Draft exports can include sensitive text from both versions. Back up named copies before changing builds.
- The comparison shows the span from the first changed line through the last. Unchanged lines between edits can appear. A visual query with relative dates becomes a fixed snapshot when copied into the editor.
- Rename review requires a valid draft and an unambiguous declaration. Conflicting names and shadowed declarations require manual review. Moving a step can still change its meaning. No data is fetched to check results.
- Screen-reader behavior, physical keyboards and touch keyboards need device testing. Full-screen editing expands the editor inside the page. Exit full screen to use the main save and copy controls.

- 198 of 322 library entries support full visual conversion. Another 35 offer partial editing, and 89 use text only. Plain MATCH cards handle up to six relationships. Multi-hop shortest path wrappers stay in text. Partial controls require one supported MATCH pattern and a property comparison on a binding from that pattern. The fields can appear inside Boolean groups. Advanced calculated comparisons support one operation on the right side. Longer expressions and calculations in projections stay in Query text. Comments, multiple statements, unsupported expressions and some equivalent spellings prevent conversion. A text-only result does not mean a query is invalid.
- Resume editor keeps the imported source in the current draft. New visual saves also store the generated Cypher. Save a separate editor copy or export the draft to retain the original pasted text, including formatting. Visual changes do not update that editor text automatically. Older visual saves need to be reopened and saved again to add a generated text copy.
- Open Advanced copies using negation, custom labels, constants or function filters in 3.7.0 or later. Older builds can ignore new fields or reject a copy.
- Use 3.5.1 or later for new Advanced saves containing the Boolean property operator. Older versions do not recognize that operator.

- Editor copies need version 3.5.0 or later. Older builds cannot restore these saved entries. Keep a backup before switching versions. Each copy can include original and modified text, even when the edited text is redacted.
- The editor has one active copy and one alternate. A visual conversion of arbitrary text is outside this release. Large previews above 50,000 characters use plain text. A browser text area can normalize line endings when edited.
- The editor warns on known graph-changing examples and possible write keywords. The keyword warning skips quoted text and comments. It can miss operations or flag ambiguous syntax, and pauses above 50,000 characters. Review every query. A long launch URL may exceed browser or server limits.

- Resume keeps the most recently paused report or advanced query. Save named copies for longer-term use. Draft backups may include inactive fields and are plain text.
- Autosave uses Web Locks where available and compares stored draft text before writing. Without locks, simultaneous writes can race. Closing a tab before the saved indicator appears may lose recent edits. When paused, export the draft and reload to review the newer copy.

- Moving a step can invalidate later references. Check the outline, correct names or use Undo. Moving steps does not rewrite aliases.
- Estimated columns use local hints. Unknown types and empty results require deployment checks. The preview never fetches rows.
- The selector appears only for optional relationship names. Choosing Any object clears the name. Use Undo to restore it. A relationship with an existing target type still restricts that type.
- Name, Cypher and Markdown copies from the library use the original template. Load the report to change parameters. Output types are estimates from RETURN text.
- The library export includes private notes and recent IDs in plain text. File storage is browser-dependent. A collection backup is separate from saved queries. Imports merge notes, tags and collections and preserve the current layout.
- Personal saved queries are available via My saved queries. Filters reflect the embedded platforms. CE and Enterprise remain unverified.
- Reopen nested groups with 3.3.7 or later. Each condition list can contain 30 entries, with up to 60 total conditions and groups per step. Collapse state is temporary.
- Property suggestions depend on local node filters. Direct aliases retain suggestions. Calculated expressions and untyped variables may have none. Manual entry remains available.
- The library warning list covers seven reviewed report IDs. Re-audit changed bodies and new examples before shipping. The warning is local and is absent from copied Cypher.
- Variable hints reflect draft names. They cannot confirm runtime types or rename references when an earlier name changes. Correct dependent expressions before copying.
- Inline checks use local rules. Some compiler errors appear at step level. Type, unused name and repetition warnings are advisory. Duplicated steps retain names and may require editing.
- The live preview stacks above the editor below 1050 CSS pixels. Keyboard and browser zoom behavior can vary by device.
- Opening a new filename can change browser storage access. Export saves and preserve drafts before upgrading.
- Real device, persistent storage, edition and backend checks remain open. See [compatibility](compatibility.md) and the [regression record](testing.md).
- See [query audit](query-audit.md) for missing descriptions, repeated bodies and source differences. No library entry was removed.
