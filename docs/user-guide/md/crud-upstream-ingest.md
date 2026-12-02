# Step 2: Upstream Contract

[Guide home](../README.md)

Read a reviewed OpenAPI document and inspect how its schemas were classified.

## Before you start

Save a CRUD project in Step 1.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Choose a contract source, view 1](../assets/screens/crud-upstream-ingest-source-1.webp)

![Upload tab before classification, view 1](../assets/screens/crud-upstream-ingest-before-1.webp)

![Upload without a selected file, view 1](../assets/screens/crud-upstream-ingest-warning-1.webp)

![After Upload & Classify, view 1](../assets/screens/crud-upstream-ingest-after-1.webp)

## Elements in tour order

<a id="crud-upstream-ingest--upstream-ingest.url-tab"></a>

### 1. OpenAPI URL

Optional · You fill this

Choose this tab when a source system publishes the reviewed OpenAPI contract.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step2_upstream.html:30](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L30)

<a id="crud-upstream-ingest--upstream-ingest.upload-tab"></a>

### 2. Upload Spec File

Optional · You fill this

Choose a local file for the upstream contract.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step2_upstream.html:31](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L31)

<a id="crud-upstream-ingest--upstream-ingest.manual-tab"></a>

### 3. Manual / Samples Only

Optional · You fill this

Explore entity scope manually before bringing in an export-ready contract.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step2_upstream.html:32](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L32)

<a id="crud-upstream-ingest--upstream-ingest.source-url"></a>

### 4. Spec URL

Optional · You fill this

Enter the approved HTTP or HTTPS address for the specification.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | https://api.example.com/openapi.json |
| Effect | Supplies the specification referenced by the upstream interface in app-definition.yaml. |
| Message and fix | Enter a URL first. → Enter the approved specification address or switch to Upload Spec File. |

[app/templates/step2_upstream.html:49](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L49) · [app/templates/step2_upstream.html:636](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L636)

<a id="crud-upstream-ingest--upstream-ingest.fetch"></a>

### 5. Fetch & Classify

Optional · You fill this

Fetch the chosen address under Studio’s URL policy and inspect the result.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step2_upstream.html:53](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L53)

<a id="crud-upstream-ingest--upstream-ingest.source-file"></a>

### 6. OpenAPI JSON or YAML file

Optional · You fill this

Select a reviewed JSON or YAML OpenAPI file.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | OpenAPI JSON or YAML file In the file dialog, press ⌘⇧G (macOS) or type the path (Linux), then paste. |
| Example | account-api-spec.json |
| Effect | Supplies the specification referenced by the upstream interface in app-definition.yaml. |
| Message and fix | Select a file first. → Choose the local OpenAPI JSON or YAML file before selecting Upload & Classify. |

[app/templates/step2_upstream.html:71](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L71) · [app/templates/step2_upstream.html:653](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L653)

<a id="crud-upstream-ingest--upstream-ingest.classify"></a>

### 7. Upload & Classify

Optional · You fill this

Read the file into project state and classify its schemas and operations.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step2_upstream.html:74](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L74)

<a id="crud-upstream-ingest--upstream-ingest.ingest-status"></a>

### 8. Select a file first.

Optional · Studio fills this

Read the outcome before moving on to the next step.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step2_upstream.html:103](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L103)

<a id="crud-upstream-ingest--upstream-ingest.classifications"></a>

### 9. Classification Results

Optional · Studio fills this

Check the schema, classification, confidence and reason for Account.

| Property | Details |
| --- | --- |
| Control | table |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step2_upstream.html:596](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L596)

## Done when

Classification Results shows Account. Continue to Entity Model.

## Common mistakes

- Choosing a file alone does not classify it. Use Upload & Classify.

## Related lab steps

- [Lab 2 · step 2](lab-2.md#step-2)
- [Lab 1 · step 8](lab-1.md#step-8)

[Next screen · Step 3: Entity Model](crud-entity-model.md)

[app/templates/step2_upstream.html:30](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L30)
