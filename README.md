# Groups (`DATABASE.Groups`)

> **Type**: launcher manifest only — no source of its own
> **Opens**: the Scanalyzer's `groups` screen, `Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/groups`
> **Remote**: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.Groups.git`

---

## What it is

This repository is two files: this README and `display.json`. It puts **Groups** on the
launcher; the screen it names is built and shipped by the Scanalyzer
(`Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio`). The Scanalyzer's `02_DATABASES/` symlinks into this family were removed on 2026-10-30 (SCANALYZER.Like.audio), so nothing reaches this folder by file path.

## What the screen does

`Web_Front/src/components/GroupsTab/GroupsTab.tsx` draws one table: the samples **in the
current view** counted by UCS category, then by UCS subcategory under each, largest first.
"Current view" is the Scanalyzer's `filteredData` — the scope bar, the text filter and the
Groups hide set all apply — so the counts always describe what the rest of the app is showing.
A sample with no UCS category counts under `(unclassified)` (`src/groupColors.ts`,
`taxonomyKeys`). An empty view says "No samples in the current view." rather than drawing an
empty table.

It is read-only and exports nothing. There is no CSV download on this screen; the only CSV the
Scanalyzer writes is the Extractor's `<name>.regions.csv`.

## How it is opened

- `?solo=1#/groups` — `#/groups` is one of the hash routes in `TAB_IDS` (`Web_Front/src/App.tsx`).
  It is not on the Scanalyzer's own tab strip; the hash is the only way in.
- `?solo=1` (`Web_Front/src/soloWindow.ts`) hides the Scanalyzer's header and tab strip because
  the OS window already carries the title. Hand-offs to other screens go to the parent frame by
  `postMessage({ apkos: 'scanalyzer', … })`, answered by
  `APK:OS/Scanalyzer/hand-off/scanalyzer-hand-off.js` — not over MQTT.

## The manifest

`display.json` is read by `walk_project()` / `place_app()` in
`PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py`, the reader for folders under `Softapps/`. That reader
takes `name`, `icon`, `description`, `stage` (`"10"`, so the folder files at pipeline stage 10),
`role`, `feeds`, `group` — and `app`: a portal path (`APK:…`) is carried onto the tile, and the
Launch Pad frames it instead of the folder (`place_app()`, LOOSE-web-osapi-the-launch-pads). So
the tile opens the screen,
`APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/groups`.
The manifest carries no `topic`: the screen talks to nothing over MQTT (hand-offs are a
`postMessage`).

## Check

`python3 check.py` — fails if `#/groups` is no longer in the Scanalyzer's `TAB_IDS`
(`Web_Front/src/App.tsx`), if `Web_Front` has lost its page or build script, or if the manifest
drifts back to an inert `topic` or a CSV promise. The built `dist/index.html` is gitignored, so its
absence is a warning. It takes other manifests too:
`python3 check.py ../../../OS/Scanalyzer*/display.json` checks every OS Scanalyzer launcher.

## Philosophy

- **Count what is shown, not what exists.** The table is computed from `filteredData`, never the
  whole library, so it cannot disagree with the screen beside it
  (`GroupsTab.tsx`, header comment: it used to bucket on a removed field and ignore every filter).
- **One taxonomy.** Grouping is UCS category → subcategory only; `taxonomyKeys()` in
  `src/groupColors.ts` is the single place that decides a sample's group.
- **Say empty out loud.** No samples → a sentence, not a blank table (`GroupsTab.tsx`).
- **A soft app declares itself.** The folder exists to carry `display.json`; the code lives once,
  in the Scanalyzer, and is not copied here.

<!-- wiki:smoke -->
**Smoke test** — ✅ PASS 1/1 since 2026-10-30 12:51 EDT — [results](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)
<!-- /wiki:smoke -->

## 📚 Wiki
Principles, architecture and delivery: [Documentation/README.md](Documentation/README.md).

## Manual, contracts, character, ideas

- [Manual](Documentation/🧩Manual%20and%20Artifacts/MANUAL.md) (Simplified Technical English)
- [Contracts](Documentation/🤝Standards%20and%20Protocols/CONTRACTS.md)
- [Character](Documentation/🏛Philosophy/CHARACTER.md)
- [Development ideas](Documentation/💡Notes%20and%20Ideas/DEVELOPMENT-IDEAS.md)
