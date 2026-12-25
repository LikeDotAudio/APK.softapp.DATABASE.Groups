# DATABASE.Groups manual

## Purpose

This folder puts the **Groups** tile on the Launch Pad. The tile opens a count table of the samples in the current Scanalyzer view.

## Before you start

- You need the APK.audio operating system.
- You must build the Scanalyzer front end.
- You need a sample library in the Scanalyzer.

## Install and start

1. Open the Launch Pad.
2. Open the tile **Groups**.

## Operate

1. Set the scope bar and the text filter in the Scanalyzer.
2. Open the **Groups** tile.
3. Read the count for each UCS category.
4. Read the counts for the subcategories below each category.

The largest count is at the top. A sample with no category is in `(unclassified)`.

## Screen

The picture shows the real window with no samples loaded.

![Groups window that says that there are no samples in the current view](../📸Shots/groups-window.png)

To check the tile link, run `python3 check.py` in this folder.

## Troubleshooting

| Problem | Cause | Action |
|---|---|---|
| "No samples in the current view." | The view is empty. | Load a library or clear the filter. |
| `check.py` reports a missing route | The Scanalyzer renamed the tab. | Change the `app` value in `display.json`. |
| `check.py` warns "not built here" | The `dist` folder is absent. | Run `npm run build` in `Web_Front`. |
| `check.py` reports bad JSON | `display.json` has an error. | Correct the line that the message gives. |

## Limits

- The window only shows data.
- The window exports no file.
- The tab is not on the Scanalyzer tab strip. Only the hash opens it.
