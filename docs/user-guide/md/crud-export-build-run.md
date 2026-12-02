# Step 8: Export Package & Run Generated App

[Guide home](../README.md)

Write a package, validate it with the Engine and run its generated app locally.

## Before you start

Resolve manual follow-up items and select a working Engine checkout.

> **Shared mode** Build and Run are available in local mode. The shared workspace disables these actions.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Package actions, view 1](../assets/screens/crud-export-build-run-package-1.webp)

![Package actions, view 2](../assets/screens/crud-export-build-run-package-2.webp)

![Before Run, view 1](../assets/screens/crud-export-build-run-built-1.webp)

![Running application address, view 1](../assets/screens/crud-export-build-run-running-1.webp)

## Controls on this screen

<a id="crud-export-build-run--export-build-run.write"></a>

### 1. Write to Disk

Action

Write the reviewed manifest and its referenced files to the chosen output folder.

| Property | Details |
| --- | --- |
| What to do | Write the reviewed manifest and its referenced files to the chosen output folder. |
| Effect | Writes app-definition.yaml and its referenced contracts and mappings to the selected output folder. |

[app/templates/step8_export.html:39](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L39)

<a id="crud-export-build-run--export-build-run.validate"></a>

### 2. Validate Package

Action

Ask the Engine to validate the package Studio wrote.

| Property | Details |
| --- | --- |
| What to do | Ask the Engine to validate the package Studio wrote. |
| Effect | Runs Engine validation against the package on disk and displays its diagnostics. |
| Message and fix | Export the package first. → Choose Write to Disk, wait for the written file count, then choose Validate Package. |

[app/templates/step8_export.html:43](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L43) · [app/routes/export.py:616](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/export.py#L616)

<a id="crud-export-build-run--export-build-run.assess"></a>

### 3. Assess Source APIs

Action

Ask the Engine to assess the attached source contracts.

| Property | Details |
| --- | --- |
| What to do | Ask the Engine to assess the attached source contracts. |
| Effect | Runs the Engine’s assessment of the reviewed source contracts. |

[app/templates/step8_export.html:47](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L47)

<a id="crud-export-build-run--export-build-run.pipeline"></a>

### 4. Export & Validate

Action

Run write, validate and assess in sequence and inspect each result.

| Property | Details |
| --- | --- |
| What to do | Run write, validate and assess in sequence and inspect each result. |
| Effect | Writes the package and runs validation and source assessment in sequence. |
| Message and fix | ❌ Export failed — fix blockers and try again. → Open Completeness in Review, resolve the listed authoring blockers and repeat Export & Validate. |

[app/templates/step8_export.html:68](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L68) · [app/templates/step8_export.html:320](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L320)

<a id="crud-export-build-run--export-build-run.generate"></a>

### 5. Generate App

Action

Invoke the Engine against the current exported package.

| Property | Details |
| --- | --- |
| What to do | Invoke the Engine against the current exported package. |
| Effect | Produces a standalone application from the reviewed package through the Engine. |

[app/templates/step8_export.html:200](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L200)

<a id="crud-export-build-run--export-build-run.build"></a>

### 6. Build

Action

Compile and package the generated application. Studio’s build skips tests.

| Property | Details |
| --- | --- |
| What to do | Compile and package the generated application. Studio’s build skips tests. |
| Effect | Runs Maven on the generated project and packages the application with tests skipped. |
| Mode | Local |
| Feature flags | build_run_enabled |
| Message and fix | Generate the app first. → Write and validate the package, generate the app, then choose Build. |

[app/templates/step8_export.html:229](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L229) · [app/routes/export.py:814](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/export.py#L814)

<a id="crud-export-build-run--export-build-run.run"></a>

### 7. Run

Action

Launch the last successfully built application locally.

| Property | Details |
| --- | --- |
| What to do | Launch the last successfully built application locally. |
| Effect | Launches the built application locally and reports its address. |
| Mode | Local |
| Feature flags | build_run_enabled |
| Message and fix | Build the app successfully first. → Choose Build and inspect the build output before starting the generated app. |

[app/templates/step8_export.html:233](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L233) · [app/routes/export.py:853](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/export.py#L853)

<a id="crud-export-build-run--export-build-run.stop"></a>

### 8. Stop

Action

Stop the generated process. In-memory H2 data ends with it.

| Property | Details |
| --- | --- |
| What to do | Stop the generated process. In-memory H2 data ends with it. |
| Effect | Stops the generated application and releases its listening port. |
| Mode | Local |
| Feature flags | build_run_enabled |

[app/templates/step8_export.html:237](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L237)

<a id="crud-export-build-run--export-build-run.build-status"></a>

### 9. Build: idle

Display · Studio fills this

Check that the generated application built successfully before choosing Run.

| Property | Details |
| --- | --- |
| What to read | Check that the generated application built successfully before choosing Run. |
| Effect | Reports the last build result so you can decide whether to run the application. |
| Mode | Local |
| Feature flags | build_run_enabled |

[app/templates/step8_export.html:222](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L222)

<a id="crud-export-build-run--export-build-run.run-status"></a>

### 10. Run: idle

Display · Studio fills this

Wait for the local runtime to report running.

| Property | Details |
| --- | --- |
| What to read | Wait for the local runtime to report running. |
| Effect | Reports the lifecycle state of the generated application process. |
| Mode | Local |
| Feature flags | build_run_enabled |

[app/templates/step8_export.html:223](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L223)

<a id="crud-export-build-run--export-build-run.address"></a>

### 11. Local app base URL

Display · Studio fills this

Use the generated app address for create and read calls.

| Property | Details |
| --- | --- |
| What to read | Use the generated app address for create and read calls. |
| Effect | Identifies the running application endpoint for the lab’s HTTP calls. |
| Mode | Local |
| Feature flags | build_run_enabled |

[app/templates/step8_export.html:254](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L254)

## Done when

The local app responds to the intended calls and Stop ends its process.

## Common mistakes

- Use the generated app port for API calls. Studio’s Maven build skips tests.

## Related lab steps

- [Lab 2 · Step 8](lab-2.md#step-8)
- [Lab 1 · Step 9](lab-1.md#step-9)

[app/templates/step8_export.html:39](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step8_export.html#L39)
