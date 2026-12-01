# Step 4: Data Handoffs

[Guide home](../README.md)

Describe the staging table and the fields that feed it.

## Before you start

Select Account and save Step 3.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Saved staging handoff, view 1](../assets/screens/crud-data-handoffs-board-1.webp)

![Focused staging table with manual override, view 1](../assets/screens/crud-data-handoffs-edit-1.webp)

![Focused staging table with manual override, view 2](../assets/screens/crud-data-handoffs-edit-2.webp)

![Focused staging table with manual override, view 3](../assets/screens/crud-data-handoffs-edit-3.webp)

## Elements in tour order

<a id="crud-data-handoffs--data-handoffs.handoff-board"></a>

### 1. Data handoff triage board

Optional · Studio fills this

Review the readiness of previously saved staging handoffs.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step4_handoffs.html:64](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L64)

<a id="crud-data-handoffs--data-handoffs.edit"></a>

### 2. Edit

Optional · You fill this

Open a saved handoff to inspect its SQL and field mappings. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | link |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step4_handoffs.html:49](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L49)

<a id="crud-data-handoffs--data-handoffs.add"></a>

### 3. + Add Data Handoff

Optional · You fill this

Start a new staging-table handoff.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step4_handoffs.html:144](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L144)

<a id="crud-data-handoffs--data-handoffs.save-new"></a>

### 4. Save New & Continue →

Optional · You fill this

Save the newly authored handoff and proceed to Downstream Interfaces.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes data-handoffs/account-staging-table.sql and its mapping YAML. |

[app/templates/step4_handoffs.html:149](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L149)

<a id="crud-data-handoffs--data-handoffs.name"></a>

### 5. Handoff Name

Required · You fill this

Give the exported staging handoff a unique name. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | account-staging-table |
| Effect | Writes data-handoffs/account-staging-table.sql and its mapping YAML. |

[app/templates/step4_handoffs.html:168](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L168)

<a id="crud-data-handoffs--data-handoffs.version"></a>

### 6. Version

Optional · You fill this

Record the version of this staging contract. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | 1.0 |
| Effect | Writes data-handoffs/account-staging-table.sql and its mapping YAML. |

[app/templates/step4_handoffs.html:180](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L180)

<a id="crud-data-handoffs--data-handoffs.entity"></a>

### 7. Entity Name

Optional · You fill this

Name the canonical entity whose fields feed the staging table. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | Account |
| Effect | Writes data-handoffs/account-staging-table.sql and its mapping YAML. |

[app/templates/step4_handoffs.html:184](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L184)

<a id="crud-data-handoffs--data-handoffs.table"></a>

### 8. Table Name

Required · You fill this

Use the table identifier from the reviewed SQL. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | account_staging |
| Effect | Writes data-handoffs/account-staging-table.sql and its mapping YAML. |

[app/templates/step4_handoffs.html:188](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L188)

<a id="crud-data-handoffs--data-handoffs.manual-sql"></a>

### 9. Manual DDL override (advanced)

Optional · You fill this

Open the SQL override to preserve the primary key in the sample DDL. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | disclosure |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step4_handoffs.html:247](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L247)

<a id="crud-data-handoffs--data-handoffs.sql"></a>

### 10. Manual DDL override (advanced)

Optional · You fill this

Paste the complete CREATE TABLE statement including its primary key. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Complete SQL CREATE TABLE statement |
| Example | account-staging-table.sql |
| Effect | Writes data-handoffs/account-staging-table.sql and its mapping YAML. |

[app/templates/step4_handoffs.html:256](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L256)

<a id="crud-data-handoffs--data-handoffs.add-mapping"></a>

### 11. + Add Mapping

Optional · You fill this

Insert a canonical-field to staging-column mapping row. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step4_handoffs.html:266](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L266)

<a id="crud-data-handoffs--data-handoffs.mapping-source"></a>

### 12. Entity.field

Optional · You fill this

Choose the source using a qualified canonical field name. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | Account.accountId |
| Effect | Writes data-handoffs/account-staging-table.sql and its mapping YAML. |

[app/templates/step4_handoffs.html:683](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L683)

<a id="crud-data-handoffs--data-handoffs.mapping-target"></a>

### 13. column_name

Optional · You fill this

Enter the corresponding column from the reviewed SQL. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | account_id |
| Effect | Writes data-handoffs/account-staging-table.sql and its mapping YAML. |

[app/templates/step4_handoffs.html:684](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L684)

<a id="crud-data-handoffs--data-handoffs.save"></a>

### 14. Save

Optional · You fill this

Save changes to the focused handoff.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes data-handoffs/account-staging-table.sql and its mapping YAML. |
| Message and fix | The data handoff could not be saved. → Open the focused handoff, check the highlighted field and effective SQL, and save it again. |

[app/templates/step4_handoffs.html:136](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L136) · [app/templates/step4_handoffs.html:1239](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L1239)

## Done when

The table shows its primary key and all three canonical-to-column mappings.

## Common mistakes

- The structured column editor cannot express the sample primary key. Use the full manual SQL override.

## Related lab steps

- [Lab 2 · step 4](lab-2.md#step-4)
- [Lab 1 · step 8](lab-1.md#step-8)

[Next screen · Step 5: Downstream Interfaces](crud-downstream-interfaces.md)

[app/templates/step4_handoffs.html:64](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L64)
