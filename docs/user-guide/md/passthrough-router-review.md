# Step 7: Review Checkpoint

[Guide home](../README.md)

Inspect the manifest, trace relationships and resolve manual follow-up items.

## Before you start

Save the changes you want to review.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Review posture and trace, view 1](../assets/screens/passthrough-router-review-posture-1.webp)

![Manifest Diff panel, view 1](../assets/screens/passthrough-router-review-manifest-1.webp)

![Decision History panel, view 1](../assets/screens/passthrough-router-review-history-1.webp)

![Completeness panel, view 1](../assets/screens/passthrough-router-review-completeness-1.webp)

## Controls on this screen

<a id="passthrough-router-review--review.review-posture"></a>

### 1. Mark reviewed

Action

Record your review posture for this version of the project.

| Property | Details |
| --- | --- |
| What to do | Record your review posture for this version of the project. |
| Effect | Records a reviewed decision in the project’s review history. |
| Message and fix | Review posture could not be updated. → Reload Review and retry marking the current project reviewed. Inspect the separate completeness findings before export. |

[app/templates/step7_review.html:279](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L279) · [app/templates/step7_review.html:1007](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L1007)

<a id="passthrough-router-review--review.manifest-tab"></a>

### 2. Manifest Diff · tab

Action

Inspect the manifest preview before writing the package.

| Property | Details |
| --- | --- |
| Studio label | Manifest Diff |
| What to do | Inspect the manifest preview before writing the package. |
| Effect | Shows the manifest comparison in the review drawer. |

[app/templates/step7_review.html:377](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L377)

<a id="passthrough-router-review--review.history-tab"></a>

### 3. Decision History · tab

Action

Read the retained decision history and latest-state sections.

| Property | Details |
| --- | --- |
| Studio label | Decision History |
| What to do | Read the retained decision history and latest-state sections. |
| Effect | Opens the history of authoring and review decisions. |

[app/templates/step7_review.html:378](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L378)

<a id="passthrough-router-review--review.completeness-tab"></a>

### 4. Completeness · tab

Action

Inspect manual follow-up items and resolve blockers before export.

| Property | Details |
| --- | --- |
| Studio label | Completeness |
| What to do | Inspect manual follow-up items and resolve blockers before export. |
| Effect | Opens the assessment of missing inputs and manual follow-up items. |

[app/templates/step7_review.html:379](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L379)

<a id="passthrough-router-review--review.manifest"></a>

### 5. Manifest Diff · results

Display · Studio fills this

Inspect the YAML Studio will write from these decisions.

| Property | Details |
| --- | --- |
| Studio label | Manifest Diff |
| What to read | Inspect the YAML Studio will write from these decisions. |
| Effect | Displays differences between the compared manifest views. |

[app/templates/step7_review.html:392](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L392)

<a id="passthrough-router-review--review.completeness"></a>

### 6. Completeness · results

Display · Studio fills this

Review detailed completeness findings and follow their links back to authoring.

| Property | Details |
| --- | --- |
| Studio label | Completeness |
| What to read | Review detailed completeness findings and follow their links back to authoring. |
| Effect | Shows completeness findings and links back to authoring. |

[app/templates/step7_review.html:910](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L910)

<a id="passthrough-router-review--review.history"></a>

### 7. Decision History · results

Display · Studio fills this

Inspect the sources and categories of recorded decisions.

| Property | Details |
| --- | --- |
| Studio label | Decision History |
| What to read | Inspect the sources and categories of recorded decisions. |
| Effect | Shows which decisions were retained and how they were recorded. |

[app/templates/step7_review.html:421](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L421)

## Done when

The manifest names the inbound operation and the downstream targets, with no manual follow-up items.

## Common mistakes

- Marking a project reviewed cannot clear unresolved export blockers.

[Next screen · Step 8: Export Package & Run Generated App](passthrough-router-export-build-run.md)

[app/templates/step7_review.html:279](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L279)
