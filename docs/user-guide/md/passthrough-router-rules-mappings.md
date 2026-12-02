# Step 6: Rules

[Guide home](../README.md)

Review shared notes for Claims Intake without selecting CRUD entities.

## Before you start

Finish the contract authoring steps for the chosen app type.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Expanded legacy notes, view 1](../assets/screens/passthrough-router-rules-mappings-notes-1.webp)

## Controls on this screen

<a id="passthrough-router-rules-mappings--rules-mappings.legacy"></a>

### 1. Legacy Notes

Action

Expand the optional notes for details that accompany the contract.

| Property | Details |
| --- | --- |
| What to do | Expand the optional notes for details that accompany the contract. |
| Effect | Opens the optional legacy notes editor. |

[app/templates/step6_rules.html:150](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L150)

<a id="passthrough-router-rules-mappings--rules-mappings.notes"></a>

### 2. Notes

Optional · You fill this

Enter contextual notes to preserve with the project.

| Property | Details |
| --- | --- |
| What to enter | Enter contextual notes to preserve with the project. |
| Example | Synthetic review notes |
| Effect | Includes the authored legacy notes in the export when a slug and notes are supplied. |
| Message and fix | Legacy notes were not saved. → Check the note slug and retry saving the notes before leaving this step. |

[app/templates/step6_rules.html:150](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L150) · [app/templates/step6_rules.html:1548](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L1548)

<a id="passthrough-router-rules-mappings--rules-mappings.continue"></a>

### 3. Save & Continue →

Action

Save shared notes and continue to Review.

| Property | Details |
| --- | --- |
| What to do | Save shared notes and continue to Review. |
| Effect | Stores the shared notes and opens Review. |

[app/templates/step6_rules.html:151](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L151)

## Done when

Review the saved notes and continue to the router’s Review Checkpoint.

## Common mistakes

- Use Route & Transform to edit the router matches.

[Next screen · Step 7: Review Checkpoint](passthrough-router-review.md)

[app/templates/step6_rules.html:150](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L150)
