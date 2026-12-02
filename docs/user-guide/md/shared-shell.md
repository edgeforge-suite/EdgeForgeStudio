# Studio workspace

[Guide home](../README.md)

Orient yourself before editing or saving a project.

## Before you start

Open Studio in local mode.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Account workspace, view 1](../assets/screens/shared-shell-workspace-1.webp)

![Expanded data handling notice, view 1](../assets/screens/shared-shell-notice-1.webp)

![Inactive steps on the router rail, view 1](../assets/screens/shared-shell-router-1.webp)

![Review drawer control, view 1](../assets/screens/shared-shell-review-1.webp)

## Controls on this screen

<a id="shared-shell--shell.brand"></a>

### 1. EdgeForge Studio

Display · Studio fills this

Identifies the Studio workspace across all eight steps.

| Property | Details |
| --- | --- |
| What to read | Identifies the Studio workspace across all eight steps. |
| Effect | Identifies the workspace on every wizard screen. |

[app/templates/base.html:80](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L80)

<a id="shared-shell--shell.step-rail"></a>

### 2. Wizard steps

Display · Studio fills this

Use the rail to revisit a step and check its completion state.

| Property | Details |
| --- | --- |
| What to read | Use the rail to revisit a step and check its completion state. |
| Effect | Shows which steps apply and which have saved decisions. |

[app/templates/base.html:91](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L91)

<a id="shared-shell--shell.step"></a>

### 3. Project Setup

Action

Open an applicable step. Saved project state follows you between screens.

Open an applicable step. Saved project state follows you between screens. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to do | Open an applicable step. Saved project state follows you between screens. |
| Effect | Opens the selected wizard step in the current project. |

[app/templates/base.html:94](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L94)

<a id="shared-shell--shell.inapplicable-step"></a>

### 4. Not applicable

Display · Studio fills this

This app type skips the indicated step. Continue to the next active link.

This app type skips the indicated step. Continue to the next active link. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to read | This app type skips the indicated step. Continue to the next active link. |
| Effect | Explains why this step has no link for this project type. |

[app/templates/base.html:129](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L129)

<a id="shared-shell--shell.project-file"></a>

### 5. Project File

Display · Studio fills this

Keep a portable snapshot of your authoring decisions.

| Property | Details |
| --- | --- |
| What to read | Keep a portable snapshot of your authoring decisions. |
| Effect | Groups the controls for downloading or restoring a project. |

[app/templates/base.html:140](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L140)

<a id="shared-shell--shell.save-project"></a>

### 6. Save Project

Action

Download the current Studio project as JSON for a later session.

| Property | Details |
| --- | --- |
| What to do | Download the current Studio project as JSON for a later session. |
| Effect | Downloads the saved authoring decisions as a portable project JSON file. |

[app/templates/base.html:145](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L145)

<a id="shared-shell--shell.open-project"></a>

### 7. Open Project

Optional · Studio fills this

Choose a saved Studio project JSON to restore its authoring state.

| Property | Details |
| --- | --- |
| What to enter | Choose a saved Studio project JSON to restore its authoring state. In the file dialog, press ⌘⇧G (macOS) or type the path (Linux), then paste. |
| Effect | Restores the project’s saved decisions into this Studio session. |

[app/templates/base.html:152](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L152)

<a id="shared-shell--shell.project-header"></a>

### 8. Governed authoring workspace

Display · Studio fills this

Read the active project name and bounded context before editing.

| Property | Details |
| --- | --- |
| What to read | Read the active project name and bounded context before editing. |
| Effect | Displays the active project’s name and bounded context. |

[app/templates/base.html:173](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L173)

<a id="shared-shell--shell.archetype"></a>

### 9. CRUD

Display · Studio fills this

The active app type determines which steps apply.

| Property | Details |
| --- | --- |
| What to read | The active app type determines which steps apply. |
| Effect | Shows which wizard flow Studio is using. |

[app/templates/base.html:183](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L183)

<a id="shared-shell--shell.step-indicator"></a>

### 10. Step 1 of 8

Display · Studio fills this

Check your position in the registry for the current app type.

| Property | Details |
| --- | --- |
| What to read | Check your position in the registry for the current app type. |
| Effect | Shows the current step number for this app type. |

[app/templates/base.html:184](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L184)

<a id="shared-shell--shell.data-handling"></a>

### 11. Data handling

Action

Read what Studio retains before uploading or pasting content.

| Property | Details |
| --- | --- |
| What to do | Read what Studio retains before uploading or pasting content. |
| Effect | Opens the notice about handling uploaded or pasted content. |

[app/templates/base.html:186](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L186)

<a id="shared-shell--shell.data-notice"></a>

### 12. Use synthetic or approved content only.

Display · Studio fills this

Uploads can appear in saved projects and exported packages.

| Property | Details |
| --- | --- |
| What to read | Uploads can appear in saved projects and exported packages. |
| Effect | Explains how supplied material may travel with saved and exported files. |

[app/templates/base.html:187](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L187)

<a id="shared-shell--shell.context-toggle"></a>

### 13. Toggle Right Rail

Action

Open or close the context panels for this step.

| Property | Details |
| --- | --- |
| What to do | Open or close the context panels for this step. |
| Effect | Shows or hides context for the current step. |

[app/templates/base.html:195](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L195)

<a id="shared-shell--shell.review-toggle"></a>

### 14. Toggle Review Drawer

Action

Open the review drawer to inspect the manifest, decisions and completeness.

| Property | Details |
| --- | --- |
| What to do | Open the review drawer to inspect the manifest, decisions and completeness. |
| Effect | Shows or hides the review panels for the current project. |

[app/templates/base.html:205](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L205)

## Done when

You can identify the project, its app type and the active step.

## Common mistakes

- A saved project JSON restores authoring state. The manifest package is written separately in Step 8.

## Related lab steps

- [Lab 1 · Step 6](lab-1.md#step-6)

[Next screen · Step 1: Project Kickoff](crud-project-setup.md)

[app/templates/base.html:80](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L80)
