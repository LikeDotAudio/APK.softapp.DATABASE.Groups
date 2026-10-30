# Delivery — DATABASE.Groups

## Build and test
Nothing to build here: the repository is `display.json` and documentation. Its only check is `.apk.scripts/smoke.py` (is HEAD on origin) — see [SMOKE.md](../%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md). No CI workflow.

## Where it lands
- **apk.audio** — on every push to the APK.audio root's `main`, its `.github/workflows/ci.yml` builds the Scanalyzer `Web_Front` (`wasm-pack` ×2, `npm ci`, `npx vite build --base ./`) and uploads the tree over FTPS with `PODS/POD.THIN/WEB.Frontend-Assets/.apk.scripts/deploy.py`. The screen this manifest names is then `https://apk.audio/APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/groups`. This repo reaches that run only through a submodule bump in the root (`.apk.scripts/deploy_all.py` pushes and bumps).
- **A node** — the manifest is copied with the whole Softapps tree into WEB.Frontend-Assets (`/srv/www/Softapps`) and Storage-Portal (`DATABASE.server.SQL`, `:8080/Softapps/`). There the Scanalyzer's `dist/` (gitignored) exists only if `npm run build` was run locally before the image build. After an edit: `up-stack.sh WEB.Frontend-Assets` and `up-stack.sh DATABASE.server.SQL`.

## Not automated
The submodule bump into the root; the node image rebuilds and the local Scanalyzer build before them. Nothing tests the route resolves to the intended tab.

Repository: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.Groups.git`
