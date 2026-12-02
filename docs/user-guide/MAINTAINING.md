# Maintaining the Studio User Guide

The guide is published in this checkout as HTML and a GitHub-readable Markdown mirror. Start at [the mirror](README.md) or open `index.html` on disk. Studio does not import the guide or its tools.

## Edit and rebuild

Use Python 3.11 or later from this directory.

```sh
python3.11 build.py
python3.11 build.py --check
```

Edit the JSON, renderer or source styles. The build checks the lab format, citations, catalog, capture inventory and HTML/Markdown parity before writing the built pages. A citation contains a repository-relative path, one-based line and exact snippet. When a snippet moves, the diagnostic lists its current matching lines. Review the implementation before refreshing the location. Studio checks run in pytest. To check the pinned external documentation in a local Engine clone containing the listed revision, run `python3.11 tools/check_engine_links.py /path/to/EdgeForge`.

The four home paths and the expected-differences table live in `content/pages.json`. Lab JSON defines the prose, commands and dependency graph for checkpoint clearing. Link each Lab 2 step to its screen using the screen’s `lab_steps`. Keep the data format strict. Introduce a new block in both renderers and validators together. The browser substitutes shell-quoted values into commands. Chained command boxes stop at the first failure, and environment creation is guarded by a directory check. Cleanup steps stop and list the workspace.

## Add a screen, element or state

1. Look up the step ID, position and app type in `app/wizard_registry.py`. Use `shell` for the shared frame. Confirm the route, template and guards against the source.
2. The reusable authoring catalog is `data/ui-catalog.json`. Define a screen’s purpose, entry and completion conditions, ordered tour, visible states, elements, notes, related lab steps and sources. Keep coordinates in `data/hotspots.json` only. Supply a short context-independent tip, the exact visible label, a concrete input example, its effect and the verified messages and fixes.
3. Bind the element to `data-ef-guide="<step-id>.<job>"`. A repeated row uses the same anchor with `repeats: true`. Keep the product fixture in `tests/fixtures/guide_anchors.json` in sync. Its render tests open actual projects. Script-created rows are verified in the browser capture. The guide build compares the catalog and the fixture in both directions.
4. Add applicable IDs to the capture states. For a pattern-only field, describe its condition in `when.patterns`. The Kafka one-way capture verifies request-reply controls by temporarily selecting that pattern after the last picture. They appear as text-only entries. Keep Knowledge Assist off during capture.
5. Add the real UI actions to `tools/capture.py`, recapture, inspect the pictures, update the capture receipt and rebuild both formats. Each new public image needs synthetic content, a neutral path and a text description. The inventory links every file to its state and screen.

## Capture and browser QA

These tools use their own environment and a locally installed Google Chrome. Never install these dependencies into Studio’s runtime environment. From this directory:

```sh
python3.11 -m venv /tmp/edgeforge-guide-tools
/tmp/edgeforge-guide-tools/bin/python -m pip install -r tools/requirements.txt
/tmp/edgeforge-guide-tools/bin/python tools/capture.py --studio /path/to/anchor-checkout --engine /path/to/EdgeForge --python /path/to/studio-venv/bin/python
python3.11 build.py
/tmp/edgeforge-guide-tools/bin/python tools/browser_qa.py
```

Use an isolated clean Studio checkout at `data/ui-catalog.json`’s revision and the released Engine tag with its dependencies, JDK 17 and Maven 3.9+. Capture starts a fresh loopback Studio instance, uses Open Project for Account and Claims, and authors one synthetic Kafka topic pair and route through Step 1 onward. For Account it generates, builds, launches and stops the generated app to obtain a real running address. Use the system fonts for the recorded macOS/Chrome version, 1440 × 900, scale 2, reduced motion and the script’s fixed locale. The script scrolls Studio’s panels, measures visible anchor boxes, scans body text and form values before saving each image, and rejects personal identifiers. Inspect every screenshot again before committing it. Keep raw logs, local paths and session identifiers outside the repository.

For a focused design review of the home page, the Account path steps, the Project Kickoff tour and search, use `tools/browser_qa.py --design-slice`. The cards below the home screenshot use the seven entries in `content/showcase.json`. Each `region` is an `[x, y, width, height]` slice of its 1440 × 900 capture: one whole component, overlapping its anchor, at most 290 × 140. End a region where the component has no text, because its right edge fades out. Each destination follows the Account rail and each source snippet is checked at build time. New external links go through the shared link renderer so readers can keep their place. Troubleshooting prose must resolve setup tokens before rendering.

Each “Look for this” figure in `content/look-for.json` lists screenshot groups in reading order. Each group names its `file`, its `region` as `[x, y, width, height]` in 1440 × 900 capture pixels, and its ordered `controls` as anchor/instruction pairs. Choose the whole labelled component. Leave at least eight pixels around every measured anchor and end the crop in whitespace. The outer six pixels form the mat. There is no edge fade. Groups are limited to 1100 × 300 capture pixels. The lab marker uses the saved, checked instance for a repeating operation when the capture records a `selected_boxes` entry.

For a wide input, an optional `blank: [start_x, end_x]` identifies an empty horizontal interval in absolute capture coordinates. Check the entire height of that interval visually. Only this space can shorten on narrow screens. Both ends of the field, its text and its native borders retain the same scale. A visible mobile region must fit within 340 capture pixels after removing this interval. When a group of fields needs to stack, supply `compact` regions with one `anchor` each, in the same order and inside the main region. The renderer keeps the full group whenever it fits and caps magnification at 1.25×. Check every figure at both desktop and phone widths after editing its geometry.

Browser QA exercises disk and HTTP modes, layout at five widths, pointer and keyboard markers, focus, announcements, clipboard and storage fallback, search, navigation, checkpoint clearing, computed text contrast and print styles. Safari, Firefox, human assistive-technology observations and real print pagination have separate status in `data/test-status.json`. A guide user’s own checkpoints never change the lab run records. Credit the runner and record the guide commit used. For a run before the guide existed, leave the revision null and describe its basis. The lab headers and the Tested setups table derive “Followed this guide” or “Scripted from the walkthrough” from that field, so a lab says it has not been followed until a run records a guide revision. Include the Studio and Engine tags, exact tools, OS, architecture, browser, HTTP outcomes and the final stop. Record setup-only checks separately in `partial_runs`, with the last completed step and the guide revision. Only complete runs contribute to a lab badge. Rebuild both formats after changing these results.

## Website handoff

```sh
python3.11 build.py --site /tmp/edgeforge-guide-site
```

Choose an empty destination. Copy its contents under the host’s `/guide/` when website hosting is approved. It contains the three pages, local screenshots and licenses. All runtime assets use relative references or embedded data. Only user-activated documentation citations leave the guide. Embedded CSS and JavaScript use per-page CSP hashes. For the future HTTP policy, preserve those exact hashes and the local image/data-font permissions, and set a host-appropriate `frame-ancestors` response header. Refresh the policy when built bytes change. Font licenses and the source provenance accompany the eight embedded Latin font subsets under `src/fonts/`.

## Future in-app guidance

A future local walkthrough can reuse the catalog IDs, conditions, tips and tour order. That feature needs its own design gate and must stay local with no network or telemetry. A Knowledge Assist-only tip would declare `when.ka: on` and stay hidden when Knowledge Assist is off. Reuse in the running app would require adding catalog data to package-data and verifying it from a clean installed wheel. PR #8 fixed the favicon’s omission from the wheel.
