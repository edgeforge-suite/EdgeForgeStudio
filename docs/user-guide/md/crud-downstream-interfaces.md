# Step 5: Downstream Interfaces

[Guide home](../README.md)

Describe the end-of-day output record and map Account fields into it.

## Before you start

Finish the staging handoff or open the Account sample.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Saved downstream contract, view 1](../assets/screens/crud-downstream-interfaces-board-1.webp)

![Fixed-width editor, view 1](../assets/screens/crud-downstream-interfaces-edit-1.webp)

![Fixed-width editor, view 2](../assets/screens/crud-downstream-interfaces-edit-2.webp)

## Elements in tour order

<a id="crud-downstream-interfaces--downstream-interfaces.interface-board"></a>

### 1. Downstream contract triage board

Optional · Studio fills this

Inspect readiness of each downstream interface.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step5_downstream.html:71](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L71)

<a id="crud-downstream-interfaces--downstream-interfaces.edit"></a>

### 2. Edit

Optional · You fill this

Open the saved downstream interface to inspect its layout. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | link |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step5_downstream.html:55](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L55)

<a id="crud-downstream-interfaces--downstream-interfaces.add"></a>

### 3. + Add Downstream Interface

Optional · You fill this

Create an outbound interface and select its contract type.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step5_downstream.html:163](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L163)

<a id="crud-downstream-interfaces--downstream-interfaces.save-new"></a>

### 4. Save New & Continue →

Optional · You fill this

Save the new downstream interface and continue to Rules.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |
| Message and fix | The downstream interface could not be saved. → Review the highlighted contract fields and repair the layout or mapping before saving again. |

[app/templates/step5_downstream.html:168](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L168) · [app/templates/step5_downstream.html:2274](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L2274)

<a id="crud-downstream-interfaces--downstream-interfaces.name"></a>

### 5. Interface Name

Required · You fill this

Name the contract used for the end-of-day file. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | account-eod |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |

[app/templates/step5_downstream.html:256](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L256)

<a id="crud-downstream-interfaces--downstream-interfaces.type"></a>

### 6. Type

Required · You fill this

Choose a fixed-width file for the Account downstream interface. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | select |
| What to enter | Choose an available option |
| Example | file-fixed-width |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |

[app/templates/step5_downstream.html:264](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L264)

<a id="crud-downstream-interfaces--downstream-interfaces.version"></a>

### 7. Version

Optional · You fill this

Record the downstream contract version. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | 1.0 |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |

[app/templates/step5_downstream.html:273](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L273)

<a id="crud-downstream-interfaces--downstream-interfaces.entity"></a>

### 8. Canonical entity link (optional)

Optional · You fill this

Link the reviewed layout to a canonical entity. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | Account |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |

[app/templates/step5_downstream.html:277](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L277)

<a id="crud-downstream-interfaces--downstream-interfaces.add-field"></a>

### 9. + Add Field

Optional · You fill this

Add a fixed-width field in output order. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step5_downstream.html:430](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L430)

<a id="crud-downstream-interfaces--downstream-interfaces.field-name"></a>

### 10. Field Name

Required · You fill this

Use the field name from the downstream layout. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | account_id |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |

[app/templates/step5_downstream.html:604](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L604)

<a id="crud-downstream-interfaces--downstream-interfaces.start"></a>

### 11. Start

Required · You fill this

Enter the one-based starting character position. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Positive whole number |
| Example | 1 |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |

[app/templates/step5_downstream.html:605](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L605)

<a id="crud-downstream-interfaces--downstream-interfaces.length"></a>

### 12. Length

Required · You fill this

Enter the width in characters. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Positive whole number |
| Example | 12 |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |

[app/templates/step5_downstream.html:606](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L606)

<a id="crud-downstream-interfaces--downstream-interfaces.add-mapping"></a>

### 13. + Add Mapping

Optional · You fill this

Create one canonical-to-contract mapping for each output field. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step5_downstream.html:460](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L460)

<a id="crud-downstream-interfaces--downstream-interfaces.mapping-source"></a>

### 14. Entity.field

Optional · You fill this

Enter the canonical field to write. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | Account.accountId |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |

[app/templates/step5_downstream.html:779](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L779)

<a id="crud-downstream-interfaces--downstream-interfaces.mapping-target"></a>

### 15. contract_field

Optional · You fill this

Enter the output field from the layout. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | account_id |
| Effect | Writes downstream/account-eod-layout.yaml and downstream/account-eod-mapping.yaml. |

[app/templates/step5_downstream.html:780](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L780)

## Done when

Five fields match the positions, widths and mappings in Lab 2.

## Common mistakes

- Positions count characters starting at one. Check start positions again after editing a width.

## Related lab steps

- [Lab 2 · step 5](lab-2.md#step-5)
- [Lab 1 · step 8](lab-1.md#step-8)

[Next screen · Step 6: Rules](crud-rules-mappings.md)

[app/templates/step5_downstream.html:71](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L71)
