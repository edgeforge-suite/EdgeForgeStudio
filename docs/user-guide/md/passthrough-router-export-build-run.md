# Step 8: Export Package & Run Generated App

[Guide home](../README.md)

Write a package, validate it with the Engine and run its generated app locally.

## Before you start

Resolve manual follow-up items and select a working Engine checkout.

> **Shared mode** Build and Run are available in local mode. The shared-mode workspace disables these actions.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Package actions, view 1](../assets/screens/passthrough-router-export-build-run-package-1.webp)

![Package actions, view 2](../assets/screens/passthrough-router-export-build-run-package-2.webp)

## Elements in tour order

<a id="passthrough-router-export-build-run--export-build-run.write"></a>

### 1. Write to Disk

Optional · You fill this

Write the reviewed manifest and its referenced files to the chosen output folder.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes the package, then invokes the Engine. Build and Run operate on generated-app. |

[app/templates/step8_export.html:39](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L39)

<a id="passthrough-router-export-build-run--export-build-run.validate"></a>

### 2. Validate Package

Optional · You fill this

Ask the Engine to validate the package Studio wrote.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes the package, then invokes the Engine. Build and Run operate on generated-app. |
| Message and fix | Export the package first. → Choose Write to Disk, wait for the written file count, then choose Validate Package. |

[app/templates/step8_export.html:43](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L43) · [app/routes/export.py:616](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/export.py#L616)

<a id="passthrough-router-export-build-run--export-build-run.assess"></a>

### 3. Assess Source APIs

Optional · You fill this

Ask the Engine to assess the attached source contracts.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes the package, then invokes the Engine. Build and Run operate on generated-app. |

[app/templates/step8_export.html:47](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L47)

<a id="passthrough-router-export-build-run--export-build-run.pipeline"></a>

### 4. Export & Validate

Optional · You fill this

Run write, validate and assess in sequence and inspect each result.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes the package, then invokes the Engine. Build and Run operate on generated-app. |
| Message and fix | ❌ Export failed — fix blockers and try again. → Open Completeness in Review, resolve the listed authoring blockers and repeat Export & Validate. |

[app/templates/step8_export.html:68](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L68) · [app/templates/step8_export.html:320](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L320)

<a id="passthrough-router-export-build-run--export-build-run.generate"></a>

### 5. Generate App

Optional · You fill this

Invoke the Engine against the current exported package.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes the package, then invokes the Engine. Build and Run operate on generated-app. |

[app/templates/step8_export.html:200](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L200)

## Done when

Review the package actions for Claims Intake. This screen reference does not exercise its generated app.

## Common mistakes

- Use the generated app port for API calls. Studio’s Maven build skips tests.

[app/templates/step8_export.html:39](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L39)
