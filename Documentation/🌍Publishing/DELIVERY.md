# Delivery — DATABASE.Groups

## Build and test
Nothing to build here: the repository is `display.json` and documentation. Tested: `python3 check.py` (the route is in Scanalyzer `TAB_IDS`, Web_Front exists, manifest has no inert topic/CSV promise; run by hand). Deployment check: `.apk.scripts/smoke.py` (is HEAD on origin) — see [SMOKE.md](../%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md). No CI workflow.

## Where it lands
- **apk.audio** — on every push to the APK.audio root's `main`, its `.github/workflows/ci.yml` builds the Scanalyzer `Web_Front` (`wasm-pack` ×2, `npm ci`, `npx vite build --base ./`) and uploads the tree over FTPS with `.apk.scripts/deploy.py (root)`. The screen this manifest names is then `https://apk.audio/APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/groups`. This repo reaches that run only through a submodule bump in the root (`.apk.scripts/deploy_all.py` pushes and bumps).
- **A node** — the manifest is copied with the whole Softapps tree into WEB.Frontend-Assets (`/srv/www/Softapps`) and Storage-Portal (`DATABASE.server.SQL`, `:8080/Softapps/`). There the Scanalyzer's `dist/` (gitignored) exists only if `npm run build` was run locally before the image build. After an edit: `up-stack.sh WEB.Frontend-Assets` and `up-stack.sh DATABASE.server.SQL`.

## Not automated
The submodule bump into the root; the node image rebuilds and the local Scanalyzer build before them. `check.py` is run by hand (the root CI verifies nothing on purpose).

Repository: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.Groups.git`

## Delivered 2026-11-04

From this repository's own commits (the commit message is the record):

- feat(softapp): errors with a way back, and what the app takes in, puts out and lets you control (`54b0257`)

## Delivered from the 2026-10-30 audit

- **Manifest and README agree** — `display.json` `name` is "Groups" (no "& CSV"), the `description` opens "VIEW: UCS COUNTS" instead of "EXECUTION: DEVICE UNDER TEST", the inert `topic` is gone; README's manifest section lists only keys that exist and gives the real symlink target `../../../DATABASE/DATABASE.Groups`. The tile stays in the OS launcher under Scanalyzer › 2 · Views (WEB.OsApi walker).
- **Route check** — `check.py` fails when `#/groups` leaves the Scanalyzer's `TAB_IDS`, when Web_Front loses its page/build script, or when the manifest drifts back. Verified: `python3 check.py` OK; a copy with `#/grups` → FAIL exit 1; `python3 check.py ../../../OS/Scanalyzer*/display.json` → OK, 10 OS launchers.
- **Retire into an OS display** — Kept by design: this is the only copy of the manifest (the Favorites move removed a duplicate; here there is none), so moving it would only relocate one file. Reason written in PRINCIPLES "Kept by design".
- **Reverse symlink removed upstream** — SCANALYZER.Like.audio dropped `02_DATABASES/DATABASE.Groups` (S01, 2026-10-30); README, architecture and principles updated.

## Releases
- **Released `2.0.0`, tag `v2.0.0`** (2026-11-01, ROAD-3452, the owner's V2) — no SDK pin; every manifest says 2.0.0; GitHub release `v2.0.0`.
