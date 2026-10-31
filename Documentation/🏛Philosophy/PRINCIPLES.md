# Principles — DATABASE.Groups

A launcher manifest; the screen it opens is the Scanalyzer's Groups tab (`PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/src`). Ecosystem rules: the APK.audio root's `Documentation/🏛Philosophy/`.

| Principle | Kept by |
|---|---|
| **A soft app declares itself; the code lives once.** The folder carries `display.json`; nothing is copied here. | `display.json` |
| **Count what is shown, not what exists.** The table is computed from `filteredData`, so it cannot disagree with the screen beside it. | `SCANALYZER.Like.audio/Web_Front/src/components/GroupsTab/GroupsTab.tsx:14–33` |
| **One taxonomy, one place.** Grouping is UCS category → subcategory, decided only by `taxonomyKeys()`; no category → `(unclassified)`. | `SCANALYZER.Like.audio/Web_Front/src/groupColors.ts:154` |
| **A launcher's link is checked.** The route must be a real Scanalyzer tab. | `check.py` |
| **Say empty out loud.** No samples → "No samples in the current view.", not a blank table. | `GroupsTab.tsx:40` |

## Where it falls short
- `#/groups` is reachable only by hash; it is not on the Scanalyzer's own tab strip. `check.py` fails if the route leaves `TAB_IDS`, so a rename is caught by hand-run check rather than in production.

## Kept by design
- **This folder keeps its own `display.json`** rather than becoming an OS display with a `launcher` pointer (the DATABASE.Favorites shape). Favorites moved because there were two drifting copies of one manifest; Groups has exactly one, so moving it removes no duplicate and only changes which repo holds the same file. The Scanalyzer's `02_DATABASES/DATABASE.Groups` symlink is that repo's choice of how to list its views.
