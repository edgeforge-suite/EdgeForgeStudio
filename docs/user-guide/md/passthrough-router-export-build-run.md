# Step 8: Export Package & Run Generated App

[Guide home](../README.md)

Write a package, validate it with the Engine and run its generated app locally.

## Before you start

Resolve manual follow-up items and select a working Engine checkout.

> **Shared mode** Build and Run are available in local mode. The shared workspace disables these actions.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Package actions, view 1](../assets/screens/passthrough-router-export-build-run-package-1.webp)

![Package actions, view 2](../assets/screens/passthrough-router-export-build-run-package-2.webp)

## Controls on this screen

<a id="passthrough-router-export-build-run--export-build-run.write"></a>

### 1. Write to Disk

Action

Write the reviewed manifest and its referenced files to the chosen output folder.

| Property | Details |
| --- | --- |
| What to do | Write the reviewed manifest and its referenced files to the chosen output folder. |
| Effect | Writes app-definition.yaml and its referenced contracts and mappings to the selected output folder. |

[app/templates/step8_export.html:39](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L39)

<a id="passthrough-router-export-build-run--export-build-run.validate"></a>

### 2. Validate Package

Action

Ask the Engine to validate the package Studio wrote.

| Property | Details |
| --- | --- |
| What to do | Ask the Engine to validate the package Studio wrote. |
| Effect | Runs Engine validation against the package on disk and displays its diagnostics. |
| Message and fix | Export the package first. → Choose Write to Disk, wait for the written file count, then choose Validate Package. |

[app/templates/step8_export.html:43](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L43) · [app/routes/export.py:616](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/export.py#L616)

<a id="passthrough-router-export-build-run--export-build-run.assess"></a>

### 3. Assess Source APIs

Action

Ask the Engine to assess the attached source contracts.

| Property | Details |
| --- | --- |
| What to do | Ask the Engine to assess the attached source contracts. |
| Effect | Runs the Engine’s assessment of the reviewed source contracts. |

[app/templates/step8_export.html:47](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L47)

<a id="passthrough-router-export-build-run--export-build-run.pipeline"></a>

### 4. Export & Validate

Action

Run write, validate and assess in sequence and inspect each result.

| Property | Details |
| --- | --- |
| What to do | Run write, validate and assess in sequence and inspect each result. |
| Effect | Writes the package and runs validation and source assessment in sequence. |
| Message and fix | ❌ Export failed — fix blockers and try again. → Open Completeness in Review, resolve the listed authoring blockers and repeat Export & Validate. |

[app/templates/step8_export.html:68](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L68) · [app/templates/step8_export.html:320](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L320)

<a id="passthrough-router-export-build-run--export-build-run.generate"></a>

### 5. Generate App

Action

Invoke the Engine against the current exported package.

| Property | Details |
| --- | --- |
| What to do | Invoke the Engine against the current exported package. |
| Effect | Produces a standalone application from the reviewed package through the Engine. |

[app/templates/step8_export.html:200](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L200)

## Done when

Review the package actions for Claims Intake. This screen reference does not exercise its generated app.

## Common mistakes

- Use the generated app port for API calls. Studio’s Maven build skips tests.

[app/templates/step8_export.html:39](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L39)
