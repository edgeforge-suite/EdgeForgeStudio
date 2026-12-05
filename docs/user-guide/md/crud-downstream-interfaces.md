# Step 5: Downstream Interfaces

[Guide home](../README.md)

Describe the end-of-day output record and map Account fields into it.

## Before you start

Finish the staging handoff or open the Account sample.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Saved downstream contract, view 1](../assets/screens/crud-downstream-interfaces-board-1.webp)

![Fixed-width editor, view 1](../assets/screens/crud-downstream-interfaces-edit-1.webp)

![Fixed-width editor, view 2](../assets/screens/crud-downstream-interfaces-edit-2.webp)

## Controls on this screen

<a id="crud-downstream-interfaces--downstream-interfaces.interface-board"></a>

### 1. Downstream contract triage board

Display · Studio fills this

Inspect readiness of each downstream interface.

| Property | Details |
| --- | --- |
| What to read | Inspect readiness of each downstream interface. |
| Effect | Lists downstream contracts and their review status. |

[app/templates/step5_downstream.html:71](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L71)

<a id="crud-downstream-interfaces--downstream-interfaces.edit"></a>

### 2. Edit

Action

Open the saved downstream interface to inspect its layout.

Open the saved downstream interface to inspect its layout. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to do | Open the saved downstream interface to inspect its layout. |
| Effect | Opens one saved layout and its mappings for editing. |

[app/templates/step5_downstream.html:55](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L55)

<a id="crud-downstream-interfaces--downstream-interfaces.add"></a>

### 3. + Add Downstream Interface

Action

Create an outbound interface and select its contract type.

| Property | Details |
| --- | --- |
| What to do | Create an outbound interface and select its contract type. |
| Effect | Adds a draft downstream interface to the project form. |

[app/templates/step5_downstream.html:163](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L163)

<a id="crud-downstream-interfaces--downstream-interfaces.save-new"></a>

### 4. Save New & Continue →

Action

Save the new downstream interface and continue to Rules.

| Property | Details |
| --- | --- |
| What to do | Save the new downstream interface and continue to Rules. |
| Effect | Saves the new downstream contract and opens Rules. |
| Message and fix | The downstream interface could not be saved. → Review the highlighted contract fields and repair the layout or mapping before saving again. |

[app/templates/step5_downstream.html:168](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L168) · [app/templates/step5_downstream.html:2274](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L2274)

<a id="crud-downstream-interfaces--downstream-interfaces.name"></a>

### 5. Interface Name

Required · You fill this

Name the downstream contract so its layout and mappings can be identified in the package.

Name the contract used for the end-of-day file. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Name the downstream contract so its layout and mappings can be identified in the package. |
| Example | account-eod |
| Effect | Identifies the downstream contract in its package references. |

[app/templates/step5_downstream.html:256](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L256)

<a id="crud-downstream-interfaces--downstream-interfaces.type"></a>

### 6. Type

Required · You fill this

Choose the format of the downstream contract.

Choose a fixed-width file for the Account downstream interface. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Choose the format of the downstream contract. |
| Example | file-fixed-width |
| Effect | Selects the layout and adapter configuration for the downstream format. |

[app/templates/step5_downstream.html:264](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L264)

<a id="crud-downstream-interfaces--downstream-interfaces.version"></a>

### 7. Version

Optional · You fill this

Record the downstream contract version.

Record the downstream contract version. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Record the downstream contract version. |
| Example | 1.0 |
| Effect | Records the version of the exported downstream contract. |

[app/templates/step5_downstream.html:273](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L273)

<a id="crud-downstream-interfaces--downstream-interfaces.entity"></a>

### 8. Canonical entity link (optional)

Optional · You fill this

Link the reviewed layout to a canonical entity.

Link the reviewed layout to a canonical entity. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Link the reviewed layout to a canonical entity. |
| Example | Account |
| Effect | Connects the outbound layout to its canonical source entity. |

[app/templates/step5_downstream.html:277](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L277)

<a id="crud-downstream-interfaces--downstream-interfaces.add-field"></a>

### 9. + Add Field

Action

Add a fixed-width field in output order.

Add a fixed-width field in output order. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to do | Add a fixed-width field in output order. |
| Effect | Adds a field definition to the fixed-width layout. |

[app/templates/step5_downstream.html:430](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L430)

<a id="crud-downstream-interfaces--downstream-interfaces.field-name"></a>

### 10. Field Name

Required · You fill this

Use the field name from the downstream layout.

Use the field name from the downstream layout. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Use the field name from the downstream layout. |
| Example | account_id |
| Effect | Names the destination field used by the contract mapping. |

[app/templates/step5_downstream.html:604](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L604)

<a id="crud-downstream-interfaces--downstream-interfaces.start"></a>

### 11. Start

Required · You fill this

Enter the one-based starting character position.

Enter the one-based starting character position. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Enter the one-based starting character position. |
| Example | 1 |
| Effect | Sets the first character position of the fixed-width field. |

[app/templates/step5_downstream.html:605](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L605)

<a id="crud-downstream-interfaces--downstream-interfaces.length"></a>

### 12. Length

Required · You fill this

Enter the width in characters.

Enter the width in characters. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Enter the width in characters. |
| Example | 12 |
| Effect | Sets how many characters the field occupies in the record. |

[app/templates/step5_downstream.html:606](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L606)

<a id="crud-downstream-interfaces--downstream-interfaces.add-mapping"></a>

### 13. + Add Mapping

Action

Create one canonical-to-contract mapping for each output field.

Create one canonical-to-contract mapping for each output field. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to do | Create one canonical-to-contract mapping for each output field. |
| Effect | Adds a mapping row linking a canonical value to an outbound field. |

[app/templates/step5_downstream.html:460](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L460)

<a id="crud-downstream-interfaces--downstream-interfaces.mapping-source"></a>

### 14. Entity.field

Optional · You fill this

Enter the canonical field to write.

Enter the canonical field to write. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Enter the canonical field to write. |
| Example | Account.accountId |
| Effect | Chooses the canonical field written into the outbound record. |

[app/templates/step5_downstream.html:779](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L779)

<a id="crud-downstream-interfaces--downstream-interfaces.mapping-target"></a>

### 15. contract_field

Optional · You fill this

Enter the output field from the layout.

Enter the output field from the layout. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Enter the output field from the layout. |
| Example | account_id |
| Effect | Identifies the layout field that receives that value. |

[app/templates/step5_downstream.html:780](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L780)

## Done when

Five fields match the positions, widths and mappings in Lab 2.

## Common mistakes

- Positions count characters starting at one. Check start positions again after editing a width.

## Related lab steps

- [Lab 2 · Step 5](lab-2.md#step-5)
- [Lab 1 · Step 8](lab-1.md#step-8)

[Next screen · Step 6: Rules](crud-rules-mappings.md)

[app/templates/step5_downstream.html:71](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L71)
