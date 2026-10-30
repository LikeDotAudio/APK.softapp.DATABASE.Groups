# Delivery — DATABASE.Groups

## Build and test
Nothing to build here: the repository is `display.json` and documentation. Its only check is `.apk.scripts/smoke.py` (is HEAD on origin) — see [SMOKE.md](../%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md). No CI workflow.

## Where it lands
- **The manifest** is copied with the whole Softapps tree into WEB.Frontend-Assets (`/srv/www/Softapps`) and Storage-Portal (`DATABASE.server.SQL`, `:8080/Softapps/`). After an edit: `up-stack.sh WEB.Frontend-Assets` and `up-stack.sh DATABASE.server.SQL`.
- **The screen it names** is `APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/groups`, i.e. the Scanalyzer's `Web_Front/dist/`. `dist/` is not committed and no workflow builds it, so it is present in an image only when `npm run build` was run in `PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front` before the image build. On a node: `http://<node>:8080/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/groups`.

## Not automated
Building the Scanalyzer `dist/` before an image build; the image rebuilds. No public site of its own.

Repository: `https://github.com/LikeDotAudio/APK.softapp.DATABASE.Groups.git`
