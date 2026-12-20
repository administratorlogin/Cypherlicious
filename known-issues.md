# Known limitations · 3.3.7

- Reopen nested groups with 3.3.7 or later. Each condition list can contain 30 entries, with up to 60 total conditions and groups per step. Collapse state is temporary.
- Property suggestions depend on local node filters and browser datalist support. Direct aliases retain suggestions. Calculated expressions and untyped variables may have none. Manual entry remains available.
- The warning list covers seven reviewed report IDs. Re-audit changed bodies and new examples before shipping. The warning is local and is absent from copied Cypher.
- Variable hints reflect draft names. They do not verify types or rename references when an earlier name changes. Correct dependent expressions before copying.
- Opening a new filename can change browser storage access. Export saves and preserve drafts before upgrading.
- Real device, persistent storage, edition and backend checks remain open. See [compatibility](compatibility.md) and the [regression record](testing.md).
- See [query audit](query-audit.md) for missing descriptions, repeated bodies and source differences. No library entry was removed.
