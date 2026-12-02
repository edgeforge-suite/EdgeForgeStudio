# Step 3: Entity Model

[Guide home](../README.md)

Select the canonical entity, identity, operation, example bodies and field mappings.

## Before you start

Upload the Account specification or open the Account sample.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

> **Authoring note** The saved Account pack embeds the upstream spec. If Phase 2 warns about a missing spec URL or path, check the Step 8 package validation result before changing the contract.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Saved Account selection and identity, view 1](../assets/screens/crud-entity-model-scope-1.webp)

![Saved Account selection and identity, view 2](../assets/screens/crud-entity-model-scope-2.webp)

![Expanded operation and field mappings, view 1](../assets/screens/crud-entity-model-samples-1.webp)

![Expanded operation and field mappings, view 2](../assets/screens/crud-entity-model-samples-2.webp)

## Elements in tour order

<a id="crud-entity-model--entity-model.entity"></a>

### 1. Account

Required · You fill this

Include the canonical entity used by the selected operation. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | checkbox |
| What to enter | Keep Account selected for the Account project. |
| Example | Account |
| Effect | Keeps the entity definition in the project for the selected upstream operations. |
| Message and fix | Select at least one entity to continue. → Select Account and save the selection again. |

[app/templates/step3_entities.html:161](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L161) · [app/static/js/step3_entities.js:1828](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/static/js/step3_entities.js#L1828)

<a id="crud-entity-model--entity-model.persistence-identity"></a>

### 2. Persistence identity

Optional in Studio · required in Lab 2 · You fill this

In a fresh project, save the entity and operation selection, reopen Entity Model and choose the field. The Account labs use accountId to look up persisted records.

| Property | Details |
| --- | --- |
| Control | select |
| What to enter | Choose accountId (string) after saving the Account selection. |
| Example | accountId |
| Effect | Records Account.accountId as the persistence identity used by the Engine. |

[app/templates/step3_entities.html:310](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L310)

<a id="crud-entity-model--entity-model.save-identity"></a>

### 3. Save Role Decisions

Optional · You fill this

Save the explicit persistence identity before exporting.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Choose Save Role Decisions after selecting the identity field. |
| Example | — |
| Effect | Persists the field role used by the Engine for repository identity. |

[app/templates/step3_entities.html:374](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L374)

<a id="crud-entity-model--entity-model.operation-table"></a>

### 4. Operations

Optional · Studio fills this

Review which operations are included and which entity each one belongs to.

| Property | Details |
| --- | --- |
| Control | table |
| What to enter | Read the entity assignment and selection for each discovered operation. |
| Example | — |
| Effect | Shows which operations will be included when you save the selection. |

[app/templates/step3_entities.html:393](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L393)

<a id="crud-entity-model--entity-model.operation"></a>

### 5. createAccount · operation selection

Required · You fill this

In the Account walkthrough select createAccount. The source contract also lists two read operations. They remain outside the operation selection in these labs.

| Property | Details |
| --- | --- |
| Control | checkbox |
| What to enter | Select createAccount for the Account lab and clear the other operations. |
| Example | createAccount |
| Effect | Includes the operation in the upstream interface when you save the selection. |

[app/templates/step3_entities.html:403](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L403)

<a id="crud-entity-model--entity-model.operation-entity"></a>

### 6. Assign to Entity

Optional · You fill this

Assign the selected operation to its canonical entity. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | select |
| What to enter | Choose Account for the selected createAccount operation. |
| Example | Account |
| Effect | Associates the upstream operation with its canonical entity when saved. |

[app/templates/step3_entities.html:411](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L411)

<a id="crud-entity-model--entity-model.save-selection"></a>

### 7. Save Selection →

Optional · You fill this

Save the selection to create the upstream interface and reveal sample editing.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Save the entity, operation and assignment. In Lab 2, reopen Step 3 to choose the persistence identity. |
| Example | — |
| Effect | Creates or updates the selected entities and upstream interface in project state. |

[app/templates/step3_entities.html:428](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L428)

<a id="crud-entity-model--entity-model.save-mappings"></a>

### 8. Save & Continue to Step 4 →

Optional · You fill this

Save both sets of samples and mappings and open Data Handoffs.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Save the request and response mappings and continue to Data Handoffs. |
| Example | — |
| Effect | Saves both samples and mapping directions for the interface. Step 8 writes their files. |

[app/templates/step3_entities.html:461](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L461)

<a id="crud-entity-model--entity-model.operation-samples"></a>

### 9. createAccount · sample bodies

Optional · You fill this

Expand the operation to review its request and response bodies. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | disclosure |
| What to enter | Expand createAccount to enter its sample bodies. |
| Example | — |
| Effect | Opens the request and response editors for the selected operation. |

[app/static/js/step3_entities.js:1927](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/static/js/step3_entities.js#L1927)

<a id="crud-entity-model--entity-model.request-sample"></a>

### 10. Request JSON (optional)

Optional · You fill this

Paste the synthetic request body from the sample pack. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Paste the JSON body contained in the example file. |
| Example | sample-createaccount-request.json |
| Effect | Supplies the upstream request sample JSON referenced from the exported interface. |

[app/static/js/step3_entities.js:1935](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/static/js/step3_entities.js#L1935)

<a id="crud-entity-model--entity-model.response-sample"></a>

### 11. Response JSON (optional)

Optional · You fill this

Paste the synthetic response body from the sample pack. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Paste the JSON body contained in the example file. |
| Example | sample-createaccount-response.json |
| Effect | Supplies the upstream response sample JSON referenced from the exported interface. |

[app/static/js/step3_entities.js:1945](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/static/js/step3_entities.js#L1945)

<a id="crud-entity-model--entity-model.field-mappings"></a>

### 12. Field Mappings

Optional · You fill this

Check both tables. The Account example maps six request fields and six response fields. The request and response use opposite directions.

| Property | Details |
| --- | --- |
| Control | disclosure |
| What to enter | Expand Field Mappings to review both directions. |
| Example | — |
| Effect | Shows the editable API-to-entity and entity-to-API field pairs. |

[app/static/js/step3_entities.js:1968](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/static/js/step3_entities.js#L1968)

<a id="crud-entity-model--entity-model.mapping-source"></a>

### 13. Source (API field)

Optional · You fill this

Use the property name as it appears in the API payload. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Enter the field name from the source side of this mapping. |
| Example | accountId |
| Effect | Sets the source property in the corresponding request or response mapping row. |

[app/static/js/step3_entities.js:2081](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/static/js/step3_entities.js#L2081)

<a id="crud-entity-model--entity-model.mapping-target"></a>

### 14. Target (Entity field)

Optional · You fill this

Set the canonical destination for this API field. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Enter its matching field on the destination side. |
| Example | Account.accountId |
| Effect | Sets the destination field in the corresponding request or response mapping row. |

[app/static/js/step3_entities.js:2084](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/static/js/step3_entities.js#L2084)

## Done when

Only createAccount is selected, accountId is the persistence identity and both mapping directions have six rows.

## Common mistakes

- In a fresh project save the selection and reopen Step 3 first. The identity picker uses saved entities.

## Related lab steps

- [Lab 2 · step 3](lab-2.md#step-3)
- [Lab 1 · step 8](lab-1.md#step-8)

[Next screen · Step 4: Data Handoffs](crud-data-handoffs.md)

[app/templates/step3_entities.html:161](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L161)
