# Architecture — DATABASE.Groups

## What is here
`display.json` (id `Scanalyzer_Groups`, group `Scanalyzer`, sub-group `2 · Views`, stage `10`) and documentation. The Scanalyzer's `02_DATABASES/` symlinks into this family were removed on 2026-10-30 (SCANALYZER.Like.audio), so nothing reaches this folder by file path.

## How it is opened
`app` = `APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/groups`. `groups` is in `TAB_IDS` (`SCANALYZER.Like.audio/Web_Front/src/App.tsx` `TAB_IDS`); `?solo=1` hides the Scanalyzer chrome (`SCANALYZER.Like.audio/Web_Front/src/soloWindow.ts`). Hand-offs go to the parent frame by `postMessage({ apkos: 'scanalyzer', … })`, answered by `PODS/POD.THIN/OS/Scanalyzer/hand-off/scanalyzer-hand-off.js`.

The Softapps walker (`walk_project()` / `place_app()` in `PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py`) reads `name`, `icon`, `description`, `stage`, `role`, `feeds`, `group`, and carries `app` (a portal path) onto the tile, which the Launch Pad frames instead of the folder. No `topic`.

`check.py` verifies the `app` route against `TAB_IDS` and the Web_Front app (see README "Check").

## What the screen does
`GroupsTab.tsx` counts the samples in the current view by UCS category, then subcategory, largest first. Read-only.

## Files
| File | Role |
|---|---|
| `display.json` | launcher manifest |
| `check.py` | route/manifest check, `python3 check.py` |
| `README.md` | front door |
| `Documentation/` | this wiki |
