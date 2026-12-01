# Step 7: Review Checkpoint

[Guide home](../README.md)

Inspect the manifest, trace relationships and resolve manual follow-up items.

## Before you start

Save the changes you want to review.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Review posture and trace, view 1](../assets/screens/crud-review-posture-1.webp)

![Review posture and trace, view 2](../assets/screens/crud-review-posture-2.webp)

![Manifest Diff panel, view 1](../assets/screens/crud-review-manifest-1.webp)

![Decision History panel, view 1](../assets/screens/crud-review-history-1.webp)

![Completeness panel, view 1](../assets/screens/crud-review-completeness-1.webp)

## Elements in tour order

<a id="crud-review--review.trace"></a>

### 1. Trace by entity

Optional · You fill this

Trace one canonical entity across its contracts, handoffs and rules.

| Property | Details |
| --- | --- |
| Control | select |
| What to enter | Choose an available option |
| Example | Account |
| Effect | Review views describe the package. Mark reviewed updates the Studio project posture. |

[app/templates/step7_review.html:137](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L137)

<a id="crud-review--review.review-posture"></a>

### 2. Mark reviewed

Optional · You fill this

Record your review posture for this version of the project.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |
| Message and fix | Review posture could not be updated. → Reload Review and retry marking the current project reviewed. Inspect the separate completeness findings before export. |

[app/templates/step7_review.html:279](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L279) · [app/templates/step7_review.html:1007](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L1007)

<a id="crud-review--review.manifest-tab"></a>

### 3. Manifest Diff

Optional · You fill this

Inspect the manifest preview before writing the package.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step7_review.html:377](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L377)

<a id="crud-review--review.history-tab"></a>

### 4. Decision History

Optional · You fill this

Read the retained decision history and latest-state sections.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step7_review.html:378](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L378)

<a id="crud-review--review.completeness-tab"></a>

### 5. Completeness

Optional · You fill this

Inspect manual follow-up items and resolve blockers before export.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step7_review.html:379](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L379)

<a id="crud-review--review.manifest"></a>

### 6. Manifest Diff

Optional · Studio fills this

Inspect the YAML Studio will write from these decisions.

| Property | Details |
| --- | --- |
| Control | preview |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step7_review.html:392](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L392)

<a id="crud-review--review.completeness"></a>

### 7. Completeness

Optional · Studio fills this

Review detailed completeness findings and follow their links back to authoring.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step7_review.html:910](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L910)

<a id="crud-review--review.history"></a>

### 8. Decision History

Optional · Studio fills this

Inspect the sources and categories of recorded decisions.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step7_review.html:421](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L421)

## Done when

Completeness has no manual follow-up items and the preview names the intended interfaces.

## Common mistakes

- Marking a project reviewed cannot clear unresolved export blockers.

## Related lab steps

- [Lab 2 · step 7](lab-2.md#step-7)
- [Lab 1 · step 8](lab-1.md#step-8)

[Next screen · Step 8: Export Package & Run Generated App](crud-export-build-run.md)

[app/templates/step7_review.html:137](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L137)
