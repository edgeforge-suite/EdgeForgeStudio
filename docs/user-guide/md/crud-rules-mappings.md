# Step 6: Rules

[Guide home](../README.md)

Review business rules by entity and record any legacy notes.

## Before you start

Finish the contract authoring steps for the chosen app type.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Entity rule-set board, view 1](../assets/screens/crud-rules-mappings-board-1.webp)

![Focused Account rule-set, view 1](../assets/screens/crud-rules-mappings-edit-1.webp)

![Focused Account rule-set, view 2](../assets/screens/crud-rules-mappings-edit-2.webp)

![Expanded legacy notes, view 1](../assets/screens/crud-rules-mappings-notes-1.webp)

## Controls on this screen

<a id="crud-rules-mappings--rules-mappings.rules-board"></a>

### 1. Rules triage board

Display · Studio fills this

Review the number and origin of rules for each entity.

| Property | Details |
| --- | --- |
| What to read | Review the number and origin of rules for each entity. |
| Effect | Summarizes the saved and derived rules for each entity. |

[app/templates/step6_rules.html:85](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L85)

<a id="crud-rules-mappings--rules-mappings.edit"></a>

### 2. Edit

Action

Open the selected entity’s rule set.

Open the selected entity’s rule set. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to do | Open the selected entity’s rule set. |
| Effect | Opens the chosen entity’s field-level rule editor. |

[app/templates/step6_rules.html:34](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L34)

<a id="crud-rules-mappings--rules-mappings.field-rules"></a>

### 3. accountId

Display · Studio fills this

Inspect the rule rows grouped under each canonical field.

Inspect the rule rows grouped under each canonical field. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to read | Inspect the rule rows grouped under each canonical field. |
| Effect | Shows the constraints attached to this field for review. |

[app/templates/step6_rules.html:125](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L125)

<a id="crud-rules-mappings--rules-mappings.save"></a>

### 4. Save rule-set

Action

Persist the focused entity’s rules.

| Property | Details |
| --- | --- |
| What to do | Persist the focused entity’s rules. |
| Effect | Stores the reviewed constraints for export under rules/. |
| Message and fix | Rule-set was not saved. → Review the first rule blocker for this entity, correct its field or value and save again. |

[app/templates/step6_rules.html:147](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L147) · [app/templates/step6_rules.html:1508](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L1508)

<a id="crud-rules-mappings--rules-mappings.legacy"></a>

### 5. Legacy Notes

Action

Expand the optional notes for details that accompany the contract.

| Property | Details |
| --- | --- |
| What to do | Expand the optional notes for details that accompany the contract. |
| Effect | Opens the optional legacy notes editor. |

[app/templates/step6_rules.html:150](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L150)

<a id="crud-rules-mappings--rules-mappings.notes"></a>

### 6. Notes

Optional · You fill this

Enter contextual notes to preserve with the project.

| Property | Details |
| --- | --- |
| What to enter | Enter contextual notes to preserve with the project. |
| Example | Synthetic review notes |
| Effect | Includes the authored legacy notes in the export when a slug and notes are supplied. |
| Message and fix | Legacy notes were not saved. → Check the note slug and retry saving the notes before leaving this step. |

[app/templates/step6_rules.html:150](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L150) · [app/templates/step6_rules.html:1548](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L1548)

## Done when

The saved rule set or shared notes reflect the decisions you reviewed.

## Common mistakes

- A fresh CRUD project derives six rules from the Account spec. Opening the sample keeps its one saved allowed-status rule.

## Related lab steps

- [Lab 2 · Step 6](lab-2.md#step-6)
- [Lab 1 · Step 8](lab-1.md#step-8)

[Next screen · Step 7: Review Checkpoint](crud-review.md)

[app/templates/step6_rules.html:85](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L85)
