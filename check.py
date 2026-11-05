#!/usr/bin/env python3
# Part of the APK.audio project — http://APK.audio — made by Anthony Kuzub
# MIT Licence. Full text in LICENSE at the root.
"""Does this launcher still open a real Scanalyzer screen?

    python3 check.py                      this folder's display.json
    python3 check.py <display.json> ...   any other Scanalyzer launcher (e.g. the OS displays)

For every manifest whose `app` points into SCANALYZER.Like.audio/Web_Front:
  1. the hash route (`#/groups`) is one of the Scanalyzer's `TAB_IDS`
     (Web_Front/src/App.tsx) — a renamed route fails here, not silently;
  2. the Web_Front app exists (Web_Front/index.html + a `build` script);
  3. the built page `Web_Front/dist/index.html` is present — it is a build
     output, not tracked, so its absence is a warning ("not built here"), not
     a failure.
Also fails on the manifest drift the 2026-10-30 audit found here: a `topic`
nothing uses, or a name promising a CSV the screen does not export.
Exit 0 = fine, 1 = a broken link or a display.json that does not parse
(named, with the line and column, never a traceback). Needs the APK.audio monorepo checkout.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SOFTAPPS_PREFIX = "APK:Softapps/"
SCANALYZER = "SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front"


def bad_manifest(path, err):
    """A display.json that does not parse, as a plain problem with the fix —
    not a traceback. Uses the bench's error catalogue
    (apkaudio_contracts.problems) when it is importable; a short message when
    it is not, since this check must run with nothing installed."""
    if isinstance(err, json.JSONDecodeError):
        detail = f"{path}: line {err.lineno}, column {err.colno}: {err.msg}"
        code = "bad_json"
        own = [f"Open {path.name} at line {err.lineno}, column {err.colno} (a missing comma, "
               "a trailing comma or an unquoted key is the usual cause) and fix it, then rerun."]
    else:
        detail = f"{path}: {err.strerror or err}"
        code = "config_invalid"
        own = [f"Check {path} exists and is readable, then rerun."]
    try:
        from apkaudio_contracts.problems import problem, problem_text
    except ImportError:
        # Not installed: a checkout carries the same package in contracts/python
        # (as MANAGER.Docktor/SRC/manager/paths.py finds it).
        checkout = next((q / "contracts" / "python" for q in HERE.parents
                         if (q / "contracts" / "python" / "apkaudio_contracts").is_dir()), None)
        if checkout is None:
            return f"{detail}\n  Fix: {own[0]}"
        sys.path.insert(0, str(checkout))
        try:
            from apkaudio_contracts.problems import problem, problem_text
        except ImportError:
            return f"{detail}\n  Fix: {own[0]}"
    return problem_text(problem(code, detail=detail, subject=path.name, fix=own))


def read_manifest(path):
    """(manifest, None), or (None, the problem text) when it cannot be read."""
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except (json.JSONDecodeError, OSError) as err:
        return None, bad_manifest(path, err)


def softapps_root():
    for parent in HERE.parents:
        if parent.name == "Softapps" and (parent / SCANALYZER).is_dir():
            return parent
    return None


def tab_ids(web_front):
    app = (web_front / "src" / "App.tsx").read_text(encoding="utf-8")
    match = re.search(r"const TAB_IDS\s*=\s*\[([^\]]*)\]", app)
    return set(re.findall(r"'([^']+)'", match.group(1))) if match else set()


def check(manifest_path, softapps, failures, warnings):
    manifest, bad = read_manifest(manifest_path)
    if bad is not None:
        failures.append(bad)
        return 0
    label = manifest.get("id", manifest_path.parent.name)
    app = manifest.get("app", "")
    if manifest_path.parent == HERE:
        if "topic" in manifest:
            failures.append(f"{label}: inert `topic` is back in display.json")
        if "csv" in manifest.get("name", "").lower():
            failures.append(f"{label}: name promises a CSV; the screen exports none")
    if SCANALYZER not in app:
        return 0
    path, _, route = app.partition("#/")
    path = path.split("?")[0]
    web_front = softapps / SCANALYZER
    ids = tab_ids(web_front)
    if not ids:
        failures.append(f"{label}: could not read TAB_IDS from {SCANALYZER}/src/App.tsx")
    elif route and route not in ids:
        failures.append(f"{label}: route #/{route} is not in Scanalyzer TAB_IDS {sorted(ids)}")
    if not (web_front / "index.html").is_file():
        failures.append(f"{label}: {SCANALYZER}/index.html is missing")
    package = web_front / "package.json"
    if not package.is_file() or "build" not in json.loads(package.read_text()).get("scripts", {}):
        failures.append(f"{label}: {SCANALYZER}/package.json has no build script")
    built = softapps / path[len(SOFTAPPS_PREFIX):] if path.startswith(SOFTAPPS_PREFIX) else None
    if built is None:
        failures.append(f"{label}: app {app!r} does not start with {SOFTAPPS_PREFIX}")
    elif not built.is_file():
        warnings.append(f"{label}: {built.relative_to(softapps)} not built here (npm run build in Web_Front)")
    return 1


def main(argv):
    softapps = softapps_root()
    if softapps is None:
        print("FAIL not inside the APK.audio monorepo (no Softapps/ with the Scanalyzer)")
        return 1
    manifests = [pathlib.Path(a).resolve() for a in argv] or [HERE / "display.json"]
    failures, warnings, checked = [], [], 0
    for manifest in manifests:
        checked += check(manifest, softapps, failures, warnings)
    for warning in warnings:
        print("WARN", warning)
    for failure in failures:
        print("FAIL", failure)
    if failures:
        return 1
    print(f"OK {checked} Scanalyzer launcher(s) open a real route")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
