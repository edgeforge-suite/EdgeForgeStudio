# Studio workspace

[Guide home](../README.md)

Orient yourself before editing or saving a project.

## Before you start

Open Studio in local mode.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Account workspace, view 1](../assets/screens/shared-shell-workspace-1.webp)

![Expanded data handling notice, view 1](../assets/screens/shared-shell-notice-1.webp)

![Inactive steps on the router rail, view 1](../assets/screens/shared-shell-router-1.webp)

![Review drawer control, view 1](../assets/screens/shared-shell-review-1.webp)

## Elements in tour order

<a id="shared-shell--shell.brand"></a>

### 1. EdgeForge Studio

Optional · Studio fills this

Identifies the Studio workspace across all eight steps.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:80](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L80)

<a id="shared-shell--shell.step-rail"></a>

### 2. Wizard steps

Optional · Studio fills this

Use the rail to revisit a step and check its completion state.

| Property | Details |
| --- | --- |
| Control | navigation |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:91](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L91)

<a id="shared-shell--shell.step"></a>

### 3. Project Setup

Optional · You fill this

Open an applicable step. Saved project state follows you between screens. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | link |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:94](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L94)

<a id="shared-shell--shell.inapplicable-step"></a>

### 4. Not applicable

Optional · Studio fills this

This app type skips the indicated step. Continue to the next active link. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:129](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L129)

<a id="shared-shell--shell.project-file"></a>

### 5. Project File

Optional · Studio fills this

Keep a portable snapshot of your authoring decisions.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:140](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L140)

<a id="shared-shell--shell.save-project"></a>

### 6. Save Project

Optional · You fill this

Download the current Studio project as JSON for a later session.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Workspace navigation and display only. |

[app/templates/base.html:145](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L145)

<a id="shared-shell--shell.open-project"></a>

### 7. Open Project

Optional · Studio fills this

Choose a saved Studio project JSON to restore its authoring state.

| Property | Details |
| --- | --- |
| Control | choice |
| What to enter | Read the displayed value. In the file dialog, press ⌘⇧G (macOS) or type the path (Linux), then paste. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:152](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L152)

<a id="shared-shell--shell.project-header"></a>

### 8. Governed authoring workspace

Optional · Studio fills this

Read the active project name and bounded context before editing.

| Property | Details |
| --- | --- |
| Control | header |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:173](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L173)

<a id="shared-shell--shell.archetype"></a>

### 9. CRUD

Optional · Studio fills this

The active app type determines which steps apply.

| Property | Details |
| --- | --- |
| Control | status |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:183](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L183)

<a id="shared-shell--shell.step-indicator"></a>

### 10. Step 1 of 8

Optional · Studio fills this

Check your position in the registry for the current app type.

| Property | Details |
| --- | --- |
| Control | status |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:184](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L184)

<a id="shared-shell--shell.data-handling"></a>

### 11. Data handling

Optional · You fill this

Read what Studio retains before uploading or pasting content.

| Property | Details |
| --- | --- |
| Control | disclosure |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:186](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L186)

<a id="shared-shell--shell.data-notice"></a>

### 12. Use synthetic or approved content only.

Optional · Studio fills this

Uploads can appear in saved projects and exported packages.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:187](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L187)

<a id="shared-shell--shell.context-toggle"></a>

### 13. Toggle Right Rail

Optional · You fill this

Open or close the context panels for this step.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:195](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L195)

<a id="shared-shell--shell.review-toggle"></a>

### 14. Toggle Review Drawer

Optional · You fill this

Open the review drawer to inspect the manifest, decisions and completeness.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/base.html:205](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L205)

## Done when

You can identify the project, its app type and the active step.

## Common mistakes

- A saved project JSON restores authoring state. The manifest package is written separately in Step 8.

## Related lab steps

- [Lab 1 · step 6](lab-1.md#step-6)

[Next screen · Step 1: Project Kickoff](crud-project-setup.md)

[app/templates/base.html:80](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/base.html#L80)
