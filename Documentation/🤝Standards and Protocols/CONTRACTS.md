# DATABASE.Groups contracts

## Manifest (`display.json`)

| Field | Value | Read by |
|---|---|---|
| `id` | `Scanalyzer_Groups` | `check.py:88` |
| `name`, `icon`, `description`, `stage` (`"10"`) | the tile | `PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py:118` `place_app()` |
| `group`, `subGroup` | `Scanalyzer`, `2 · Views` | `apps.py:118` (role) |
| `app` | `APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/groups` | `apps.py:118`, carried only for a portal path |
| no `topic` | the screen uses no MQTT | `check.py:91` fails if it returns |
| no CSV word in `name` | the screen exports none | `check.py:93` |

## Command line

`python3 check.py [display.json ...]`: exit 0 = each Scanalyzer launcher opens a real route, exit 1 = a broken link or a manifest that does not parse (`check.py:131`). Problem codes `bad_json` and `config_invalid` come from `contracts/python/apkaudio_contracts/problems` when present (`check.py:31-59`).

## What it depends on

| Contract | Kept at |
|---|---|
| `#/groups` is in `TAB_IDS` | `SCANALYZER.Like.audio/Web_Front/src/App.tsx:42` |
| `?solo=1` removes the header; hand-offs use `postMessage({apkos:'scanalyzer'})` | `Web_Front/src/soloWindow.ts:22-41` (parent answers in `APK:OS/Scanalyzer/hand-off/`) |
| The table counts `filteredData` | `Web_Front/src/components/GroupsTab/GroupsTab.tsx:15-34` |

The manifest also sets `kind: web`, `class: execution`, `autostart: false`. `check.py` also requires `Web_Front/index.html` and a `build` script in `Web_Front/package.json`, warns (`WARN`) when `dist/index.html` is not built, and prints `FAIL`/`OK` lines (`check.py:99-134`).

## Audit coverage

Read line by line: `check.py`, `display.json`.

Not read: `README.md` and other documentation pages.
