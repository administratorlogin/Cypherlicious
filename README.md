# Cypherlicious

Build, preview and save Cypher queries for **BloodHound Community Edition (CE)** and **BloodHound Enterprise (BHE)**. Cypherlicious runs offline in a single HTML file. You can explore the library and write queries without connecting to a BloodHound instance.

[Try it online](https://administratorlogin.github.io/Cypherlicious/) · [Download index.html](https://github.com/administratorlogin/Cypherlicious/raw/refs/heads/main/index.html) · [What's new](changelog.md) · [Compatibility](compatibility.md) · [Roadmap](roadmap.md)

## Try it in a minute

1. [Try it online](https://administratorlogin.github.io/Cypherlicious/). For offline use, download `index.html` and open the saved file in a browser with JavaScript enabled. No installation, local server or build step is required.
2. In the basic builder, choose **Computer** as the starting object and **Count** as the result. The preview shows the Cypher for counting computer nodes.
3. Choose **Created in last 60 days** to narrow the count. Watch the preview change, then use **Undo** to compare the two queries.
4. Clear **Include editable filter values in copied query**, then select **Copy query** and paste the query into BloodHound to review and run it. You can also use **Run in BloodHound** to open the query in your instance.

Cypherlicious generates the query. BloodHound executes it against your graph and displays the results.

![Computer filter set to 60 days with Count selected and the generated Cypher below](docs/images/count.png)

*Step 3 shows how the date filter changes the count query.*

## Choose a starting point

| What you want to do | Where to start |
| --- | --- |
| List or count matching objects | Use the **basic builder** to choose from 41 object types, combine filters with AND or OR, and set a result limit. |
| Show how objects connect | Add a relationship and choose **Paths**. Where the target is optional, match any object, a specific name or a name pattern. |
| Look up a node or relationship | Open **Node explorer** or **Edge explorer** to browse the available types before returning to the builder. |
| Write a multi-step query | Open **Advanced query** to arrange clauses, nest filter groups and inspect the live preview. |
| Find an existing example | Use **Browse** in the SpecterOps query library to explore entries, filter entries and inspect source details. |
| Change a library query or paste an existing statement | Choose **Edit a copy** on a report or **Load query → Edit Cypher** for pasted text or a file. |
| Compare expected results across editions | Open **Cypher reference → Compatibility checks** and choose CE or Enterprise. |
| Check syntax offline | Open **Cypher reference** while working on a query. |

### Opening an existing query

Choose **Load query** and paste Cypher or pick a file. Read the suggestion below the text before opening it.

| Suggestion | What happens |
| --- | --- |
| Verified restore data | Reopens saved controls after checking the query against its restore line. |
| Library report | Opens the matching entry. If two entries share a query, choose the source you want. |
| Basic or Advanced builder | Opens visual controls after checking that they can reproduce the query. Use **Resume editor** to revisit the imported text. |
| Partial visual editing | Opens supported filter values as fields. The MATCH, WHERE and RETURN cards display exact source text. Use **Select in query text** to edit a clause directly. |
| Text only | Explains why visual editing is unavailable. Choose **View query** to read the complete source or **Edit Cypher** to edit it. When a line number is available, **Edit at issue** opens the editor with the relevant text selected. |

On a report such as **ACEs across trusts**, choose **Open in Advanced builder** to edit the steps. From a personal text copy, select **Check visual editing**. If the check succeeds, use the button that appears to open the suggested builder.

### Moving between text and visual controls

Choose **Review in editor** below a basic or Advanced query to compare the generated Cypher with your current text. The preview highlights the changed section. **Cancel** leaves both versions alone. **Use in editor** opens the generated text and keeps the previous editor copy in **Previous version**.

Choose **Resume editor** to return to the text you were already editing. It does not import pending visual changes. **Check visual editing** shows a preview of the regenerated statement before you switch back. Changes stay separate until you choose which version to use.

Export a draft to retain both editor versions. A named save contains the active query. Save each version by name if you want to keep more than one previous copy.

The [coverage results](testing.md#351-checks) cover all 322 library entries.

### Editing a personal copy

1. Open a library report and select **Edit a copy**. This opens the full query, including any valid parameter changes. From **Details**, the same button starts with the original template.
2. Change the text and expand **Compare with original** to see the source. **Restore original** resets the text. **Undo** brings your changes back.
3. Choose **Save as** to keep a named copy. **Back to builder** leaves your copy in **Resume editor**. The report remains available in the library.

To start from scratch, choose **Cypher editor**. If a copy is already open, the button reads **New Cypher**. Save your existing work before replacing it.

The editor copies plain text. Use a saved-query export to keep the original text and source information. The preview highlights syntax without validating the statement. Review the full query before opening it in BloodHound.

### Editing on a phone

Choose **Full screen** to use more of the display for text. Open **Find, replace and edit** for **Find previous** and **Find next**, optional case-insensitive matching, selection replacement, Replace all, Go to line and indentation. Search wraps in either direction and shows the current match number. Press Enter or Shift+Enter in the Find field to search forward or backward. Press Ctrl+/ or Command+/ to toggle comments. Tap **Complete word** below the text area for local suggestions. Typing also offers suggestions, and Ctrl+Space opens them on a keyboard. Use the arrow keys and Enter to choose one. The editor displays your line and column. The delimiter hints flag some unclosed quotes, comments or brackets. They cannot check the full syntax.

Select an advisory beneath the editor to jump to its source. Use **Find, replace and edit** to enable bracket and quote pairing or insert an editable query snippet at the cursor. Advisory checks use the local catalog and recognize simple scope patterns.

Open **Adjust values** above the query text to change supported literal comparisons without rewriting the surrounding query. Choose **Apply** or press Enter. **Result limit** appears when Cypherlicious recognizes the full read-only statement. Clear it to remove an existing limit. Use the query text for expressions, regexes, compound queries and values that lack a field.

### Partial visual editing

Choose **Open partial editor** when the import offers it. For an existing text copy, open **Partial visual editor** above Query text. A statement such as `MATCH (n:Item) WHERE n.name = 'old' AND coalesce(n.score, 0) > 3 RETURN n.score + 1` offers a field for `n.name`. The other expression stays in the source. Apply changes to the field, then use **Save as** to keep an editable text copy.

Partial editing needs one supported MATCH pattern and a WHERE comparison against a string or number for a bound variable. Comparisons inside Boolean groups can also expose controls. Function arguments and unsupported expressions remain in the raw text. Queries with multiple statements, uncertain clause boundaries or graph changes stay in the text editor.

### Working with advanced queries

After adding the first relationship, choose **Add hop** to extend the same MATCH pattern. Each hop has its own direction, types, range and destination node. Use **Remove last hop** to shorten the pattern. For example, `MATCH p = (a:Station)-[:CONNECTS]->(b)<-[:SERVES]-(c:Station) RETURN p` opens as a single MATCH card. The builder supports up to six relationships in a plain pattern. Shortest path wrappers still use one.

Open **Advanced** and choose **Add condition** in the **WHERE** section of a **MATCH**, **OPTIONAL MATCH** or **WITH** card. Enter a property such as `name` for the selected variable or enter the full reference `n.name`. Typing `n.` shows property suggestions for `n`. Use **AND** or **OR** to combine conditions. Select **NOT** to negate one condition or **NOT group** to negate a whole group. Choose a function to compare a transformed value. For example, select **toLower** on a name property and compare it with lowercase text. **coalesce** supplies a fallback for null values. Choose **Empty string** to compare against blank text.

Choose **Arithmetic** for a comparison value such as `n.baseline + 2`. Select a number or a variable or property for each operand. Use **Parenthesize arithmetic** to preserve grouping. The control supports a single operation.

For a timestamp in epoch seconds, choose **<**, **<=**, **>** or **>=**, then **Relative date (days ago)**. Enter a positive whole number. BloodHound evaluates the cutoff at query time using 86,400 seconds per day. Use 3.10.1 or later for arithmetic and the added date operators.

In **WITH**, use **Add constant** to name a number, string or Boolean. **Keep all variables** adds the available names to the projection. For a custom node kind, choose **any type** and enter its name in **Extra label or tag**. Relationship suggestions show the catalog’s traversal classification.

Use 3.7.0 or later to reopen copies that use these controls. Earlier builds can lose conditions or interpret new fields incorrectly.

Use the outline to reorder or collapse steps. Autocomplete and clause explanations help you build each step. The preview highlights syntax and estimates which columns the query will return.

**Review rename or move** lists references and shows the proposed change. Pick a variable and enter a new name, or choose the old and new step positions. Apply the change once and use **Undo** to reverse it. Direct field edits and drag moves remain manual.

Moving a step can put a variable before the clause that defines it. Use **First error** to jump to the problem and check the alias or step order. Type hints are advisory. A clean preview still needs verification in your BloodHound version.

![Advanced query outline with MATCH and RETURN steps and the Users selector](docs/images/outline.png)

*Select a step in the outline to edit its clause.*

### Exploring the library

The bundled library contains **322 SpecterOps entries**. Search across query text, switch between cards, compact and grouped views, or organize entries with stars, tags, collections and notes. Recent history helps you revisit an example. The [query audit](query-audit.md) documents sources, duplicates and revision differences.

![Library cards showing the source, result type, revision and copy controls](docs/images/cards.png)

*Open Details to review a query or use the star to bookmark it.*

> [!WARNING]
> Seven syntax examples can change graph data. Review the warning and the full query before running any example. Use only an installation where you have permission to make those changes.

## Save, reopen and back up your work

- **Return to a report.** Choose **Back to builder** to see your previous filters. Use **Resume report** to reopen the report. **Resume advanced query** works the same way. Returning from another query replaces this one resume slot.
- **Open saved text** from Saved queries to edit the Cypher that a visual save generated. New visual saves from 3.8.4 include both the controls and the generated text in JSON backups. If the controls cannot reproduce the saved query, the text is still available.
- **Open Backups** to export named queries and personal collections. **Export draft** also keeps unfinished filters and the paused query in a separate file. Restore that file in Backups. Check the draft status before closing the page.
- **Review imports.** Check counts before appending queries or merging collections. Duplicate names are kept and different notes are joined. Cancel to leave your data unchanged.

- **Keep editing later.** Use **Save** for a named query. To move a visual builder or report copy through the clipboard, choose **Copy query** or **Copy editable**, then paste it into **Load query**. **Copy Cypher only** leaves out the builder metadata.
- **Recover an interruption.** If the browser retained a draft, choose **Restore** when prompted. A draft can include unfinished selections. Complete required fields before copying, saving or running the query.
- **Move to another browser or device.** Export JSON from **My saved queries** and separately from **My collections**. Import each file in its matching section and check that your queries and personal library details are present before clearing the original browser data.

Browser storage can be temporary or unavailable, especially in private browsing. Opening a renamed or moved HTML file may also change which saved data the browser can access. **Keep both exports before upgrading.** Treat exported queries, notes and clipboard contents as sensitive because they may include names from your environment.

## Project architecture

See [architecture and decisions](ARCHITECTURE.md) for a map of the single-file app, import and restore rules, and the reasoning behind them.

## Compatibility and testing

The builder supports a subset of [BloodHound's Cypher syntax](https://bloodhound.specterops.io/analyze-data/explore/cypher-supported). The [compatibility notes](compatibility.md) describe coverage and limitations. Live verification against CE and Enterprise is still pending.

### Record a compatibility check

1. Open **Cypher reference → Compatibility checks**. Choose an edition and fill in the version, backend, query surface, permission level and date. Choose **Unknown** if the backend is unavailable.
2. Select a test. The first six use only literals. The last four require the exact [synthetic fixture](fixtures/synthetic-v1.json) in an authorized test environment. The pack describes expected data and results. It does not install a graph.
3. **Copy test query** copies one read-only statement. Review and run it separately in the test instance. Select **Observed rows** and enter the actual column names and rows as JSON, or choose the appropriate failure category.
4. **Export observations** before reloading or switching deployments. The page keeps separate worksheets for the two editions in memory. The JSON file contains your entries in plain text. Use synthetic values only.

See the [comparison guide](compatibility.md#recording-a-run) for result formats and the distinction between a missing fixture and a valid empty result.

### Run the regression suite

To run the offline regression suite, use a full repository checkout with Python, Playwright and Chromium installed. Keep the historical HTML files alongside the current build.

```sh
python review_test.py index.html
```

See [testing notes](testing.md) for coverage and [known issues](known-issues.md) for current limitations. When [reporting a problem](https://github.com/administratorlogin/Cypherlicious/issues), include the app version, browser, steps to reproduce and expected result. For execution errors, include the BloodHound edition and version, and remove sensitive names from any example query.
