# Step 4: Data Handoffs

[Guide home](../README.md)

Describe the staging table and the fields that feed it.

## Before you start

Select Account and save Step 3.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Saved staging handoff, view 1](../assets/screens/crud-data-handoffs-board-1.webp)

![Focused staging table with manual override, view 1](../assets/screens/crud-data-handoffs-edit-1.webp)

![Focused staging table with manual override, view 2](../assets/screens/crud-data-handoffs-edit-2.webp)

![Focused staging table with manual override, view 3](../assets/screens/crud-data-handoffs-edit-3.webp)

## Controls on this screen

<a id="crud-data-handoffs--data-handoffs.handoff-board"></a>

### 1. Data handoff triage board

Display · Studio fills this

Review the readiness of previously saved staging handoffs.

| Property | Details |
| --- | --- |
| What to read | Review the readiness of previously saved staging handoffs. |
| Effect | Shows which saved handoffs are ready for review. |

[app/templates/step4_handoffs.html:64](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L64)

<a id="crud-data-handoffs--data-handoffs.edit"></a>

### 2. Edit

Action

Open a saved handoff to inspect its SQL and field mappings.

Open a saved handoff to inspect its SQL and field mappings. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to do | Open a saved handoff to inspect its SQL and field mappings. |
| Effect | Opens the saved handoff’s SQL and mappings for editing. |

[app/templates/step4_handoffs.html:49](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L49)

<a id="crud-data-handoffs--data-handoffs.add"></a>

### 3. + Add Data Handoff

Action

Start a new staging-table handoff.

| Property | Details |
| --- | --- |
| What to do | Start a new staging-table handoff. |
| Effect | Adds a draft staging-table handoff to the form. |

[app/templates/step4_handoffs.html:144](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L144)

<a id="crud-data-handoffs--data-handoffs.save-new"></a>

### 4. Save New & Continue →

Action

Save the newly authored handoff and proceed to Downstream Interfaces.

| Property | Details |
| --- | --- |
| What to do | Save the newly authored handoff and proceed to Downstream Interfaces. |
| Effect | Saves the new handoff configuration and opens Downstream Interfaces. |

[app/templates/step4_handoffs.html:149](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L149)

<a id="crud-data-handoffs--data-handoffs.name"></a>

### 5. Handoff Name

Required · You fill this

Give the exported staging handoff a unique name.

Give the exported staging handoff a unique name. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Give the exported staging handoff a unique name. |
| Example | account-staging-table |
| Effect | Identifies the staging handoff in the exported package. |

[app/templates/step4_handoffs.html:168](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L168)

<a id="crud-data-handoffs--data-handoffs.version"></a>

### 6. Version

Optional · You fill this

Record the version of this staging contract.

Record the version of this staging contract. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Record the version of this staging contract. |
| Example | 1.0 |
| Effect | Sets the version associated with this staging-table contract. |

[app/templates/step4_handoffs.html:180](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L180)

<a id="crud-data-handoffs--data-handoffs.entity"></a>

### 7. Entity Name

Optional · You fill this

Name the canonical entity whose fields feed the staging table.

Name the canonical entity whose fields feed the staging table. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Name the canonical entity whose fields feed the staging table. |
| Example | Account |
| Effect | Associates the handoff with the named canonical entity. |

[app/templates/step4_handoffs.html:184](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L184)

<a id="crud-data-handoffs--data-handoffs.table"></a>

### 8. Table Name

Required · You fill this

Use the table identifier from the reviewed SQL.

Use the table identifier from the reviewed SQL. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Use the table identifier from the reviewed SQL. |
| Example | account_staging |
| Effect | Names the staging table that receives the mapped fields. |

[app/templates/step4_handoffs.html:188](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L188)

<a id="crud-data-handoffs--data-handoffs.manual-sql"></a>

### 9. Manual DDL override · expand editor

Action

Expand the override to supply reviewed SQL, including constraints missing from the column editor.

Open the SQL override to preserve the primary key in the sample DDL. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Studio label | Manual DDL override (advanced) |
| What to do | Expand the override to supply reviewed SQL, including constraints missing from the column editor. |
| Effect | Opens the editor for supplying reviewed SQL. |

[app/templates/step4_handoffs.html:247](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L247)

<a id="crud-data-handoffs--data-handoffs.sql"></a>

### 10. Staging SQL · override text

Optional · You fill this

Paste the complete CREATE TABLE statement including its primary key.

Paste the complete CREATE TABLE statement including its primary key. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Studio label | Manual DDL override (advanced) |
| What to enter | Paste the complete CREATE TABLE statement including its primary key. |
| Example | account-staging-table.sql |
| Effect | Uses the supplied DDL, including its constraints, for the exported staging contract. |

[app/templates/step4_handoffs.html:256](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L256)

<a id="crud-data-handoffs--data-handoffs.add-mapping"></a>

### 11. + Add Mapping

Action

Insert a canonical-field to staging-column mapping row.

Insert a canonical-field to staging-column mapping row. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to do | Insert a canonical-field to staging-column mapping row. |
| Effect | Adds a row for one canonical-field to staging-column mapping. |

[app/templates/step4_handoffs.html:266](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L266)

<a id="crud-data-handoffs--data-handoffs.mapping-source"></a>

### 12. Entity.field

Optional · You fill this

Choose the source using a qualified canonical field name.

Choose the source using a qualified canonical field name. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Choose the source using a qualified canonical field name. |
| Example | Account.accountId |
| Effect | Identifies the canonical value supplied to this staging column. |

[app/templates/step4_handoffs.html:683](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L683)

<a id="crud-data-handoffs--data-handoffs.mapping-target"></a>

### 13. column_name

Optional · You fill this

Enter the corresponding column from the reviewed SQL.

Enter the corresponding column from the reviewed SQL. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Enter the corresponding column from the reviewed SQL. |
| Example | account_id |
| Effect | Names the column that receives the selected canonical value. |

[app/templates/step4_handoffs.html:684](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L684)

<a id="crud-data-handoffs--data-handoffs.save"></a>

### 14. Save

Action

Save changes to the focused handoff.

| Property | Details |
| --- | --- |
| What to do | Save changes to the focused handoff. |
| Effect | Stores changes to the focused handoff for the next export. |
| Message and fix | The data handoff could not be saved. → Open the focused handoff, check the highlighted field and effective SQL, and save it again. |

[app/templates/step4_handoffs.html:136](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L136) · [app/templates/step4_handoffs.html:1239](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L1239)

## Done when

The table shows its primary key and all three canonical-to-column mappings.

## Common mistakes

- The structured column editor cannot express the sample primary key. Use the full manual SQL override.

## Related lab steps

- [Lab 2 · Step 4](lab-2.md#step-4)
- [Lab 1 · Step 8](lab-1.md#step-8)

[Next screen · Step 5: Downstream Interfaces](crud-downstream-interfaces.md)

[app/templates/step4_handoffs.html:64](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L64)
