# Step 6: Rules

[Guide home](../README.md)

Review business rules by entity and record any legacy notes.

## Before you start

Finish the contract authoring steps for the chosen app type.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Entity rule-set board, view 1](../assets/screens/crud-rules-mappings-board-1.webp)

![Focused Account rule-set, view 1](../assets/screens/crud-rules-mappings-edit-1.webp)

![Focused Account rule-set, view 2](../assets/screens/crud-rules-mappings-edit-2.webp)

![Expanded legacy notes, view 1](../assets/screens/crud-rules-mappings-notes-1.webp)

## Elements in tour order

<a id="crud-rules-mappings--rules-mappings.rules-board"></a>

### 1. Rules triage board

Optional · Studio fills this

Review the number and origin of rules for each entity.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step6_rules.html:85](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L85)

<a id="crud-rules-mappings--rules-mappings.edit"></a>

### 2. Edit

Optional · You fill this

Open the selected entity’s rule set. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | link |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step6_rules.html:34](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L34)

<a id="crud-rules-mappings--rules-mappings.field-rules"></a>

### 3. accountId

Optional · Studio fills this

Inspect the rule rows grouped under each canonical field. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step6_rules.html:125](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L125)

<a id="crud-rules-mappings--rules-mappings.save"></a>

### 4. Save rule-set

Optional · You fill this

Persist the focused entity’s rules.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes reviewed rules under rules/ and retains optional project notes. |
| Message and fix | Rule-set was not saved. → Review the first rule blocker for this entity, correct its field or value and save again. |

[app/templates/step6_rules.html:147](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L147) · [app/templates/step6_rules.html:1508](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L1508)

<a id="crud-rules-mappings--rules-mappings.legacy"></a>

### 5. Legacy Notes

Optional · You fill this

Expand the optional notes for details that accompany the contract.

| Property | Details |
| --- | --- |
| Control | disclosure |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step6_rules.html:150](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L150)

<a id="crud-rules-mappings--rules-mappings.notes"></a>

### 6. Notes

Optional · You fill this

Enter contextual notes to preserve with the project.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | Synthetic review notes |
| Effect | Writes legacy/<slug>-notes.md when a slug and notes are present. |
| Message and fix | Legacy notes were not saved. → Check the note slug and retry saving the notes before leaving this step. |

[app/templates/step6_rules.html:150](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L150) · [app/templates/step6_rules.html:1548](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L1548)

## Done when

The saved rule set or shared notes reflect the decisions you reviewed.

## Common mistakes

- A fresh CRUD project derives six rules from the Account spec. Opening the sample keeps its one saved allowed-status rule.

## Related lab steps

- [Lab 2 · step 6](lab-2.md#step-6)
- [Lab 1 · step 8](lab-1.md#step-8)

[Next screen · Step 7: Review Checkpoint](crud-review.md)

[app/templates/step6_rules.html:85](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L85)
