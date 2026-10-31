# 🔍 Architecture audit — DATABASE.Groups (2026-10-30)

Audited against the APK.audio multi-repo architecture standard: coupling, boundaries, duplication, contracts.
← [Audits](INDEX.md) · Improvements: [🛣Roadmap/IMPROVEMENTS.md](../%F0%9F%9B%A3Roadmap/IMPROVEMENTS.md)

## Bounded context
A launcher manifest only: `display.json` that opens the Scanalyzer's `#/groups` screen (UCS category/subcategory counts of the current view). No code. Sampled: both tracked files (README, `display.json`), and the Scanalyzer symlink that points here.

## Context map
| Talks to | How (topic / endpoint / file / import) | Relationship |
|---|---|---|
| SCANALYZER.Like.audio | `app` = `APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/groups` | Conformist (opens a screen another repo owns, by URL + hash route) |
| SCANALYZER.Like.audio | reverse symlink `02_DATABASES/DATABASE.Groups -> ../../../DATABASE/DATABASE.Groups` | File-level coupling (owned by the Scanalyzer) |
| WEB.OsApi walker | reads `display.json` (`walk_project()` / `place_app()`) | Conformist |

## Scorecard
| Category | Score (0–3) | Finding |
|---|---|---|
| Coupling & Cohesion | 2 | Depends on another repo's built `dist/` path and hash route (now checked); the Scanalyzer reaches back in by symlink (its choice; kept by design here) |
| Boundary Integrity | 3 | No code, no libraries, nothing published |
| Duplication Control | 3 | The screen's code is not copied here |
| Testing & Contracts | 3 | `check.py` verifies the route against `TAB_IDS` and the Web_Front app (delivered) |
| Change management | 3 | Manifest and README agree; no inert topic (delivered) |
Score key: 3 meets the standard · 2 minor gaps · 1 significant gaps · 0 absent / violated.

## Findings
1. **Good: no code, no copy.** The repo is README + [`display.json`](../../display.json); the screen lives once in `SCANALYZER.Like.audio/Web_Front/src/components/GroupsTab/GroupsTab.tsx`.
2. **Coupled to a build artefact path and a hidden route.** `app` names `Web_Front/dist/index.html?solo=1#/groups`; `#/groups` is not on the Scanalyzer's own tab strip, so the hash in this manifest is the only entry. `check.py` now fails when the route leaves `TAB_IDS`.
3. **Reverse symlink.** `SCANALYZER.Like.audio/02_DATABASES/DATABASE.Groups -> ../../../DATABASE/DATABASE.Groups`. The dependency points both ways; the symlink is the Scanalyzer's. Retiring this folder into an OS display was considered and kept by design (PRINCIPLES).

Delivered items were removed from this page; see [🌍Publishing/DELIVERY.md](../%F0%9F%8C%8DPublishing/DELIVERY.md#delivered-from-the-2026-10-30-audit).
