# Principles — DATABASE.Groups

A launcher manifest; the screen it opens is the Scanalyzer's Groups tab (`PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/src`). Ecosystem rules: the APK.audio root's `Documentation/🏛Philosophy/`.

| Principle | Kept by |
|---|---|
| **A soft app declares itself; the code lives once.** The folder carries `display.json`; nothing is copied here. | `display.json` |
| **Count what is shown, not what exists.** The table is computed from `filteredData`, so it cannot disagree with the screen beside it. | `SCANALYZER.Like.audio/Web_Front/src/components/GroupsTab/GroupsTab.tsx:14–33` |
| **One taxonomy, one place.** Grouping is UCS category → subcategory, decided only by `taxonomyKeys()`; no category → `(unclassified)`. | `SCANALYZER.Like.audio/Web_Front/src/groupColors.ts:154` |
| **Say empty out loud.** No samples → "No samples in the current view.", not a blank table. | `GroupsTab.tsx:40` |

## Where it falls short
- `dataOut: exported_csv_table` and the name "Groups & CSV" promise an export the screen does not have; the manifest's own `description` says "exports nothing".
- `topic` and `dataChannels` name MQTT topics no code uses.
- `#/groups` is reachable only by hash; it is not on the Scanalyzer's own tab strip.
