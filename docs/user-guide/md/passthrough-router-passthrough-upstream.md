# Step 2: Upstream Contract

[Guide home](../README.md)

Choose the single inbound OpenAPI contract for the router.

## Before you start

Open the maintained synthetic Claims Intake Router project.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Inbound source choices, view 1](../assets/screens/passthrough-router-passthrough-upstream-source-1.webp)

![Local spec file, view 1](../assets/screens/passthrough-router-passthrough-upstream-file-1.webp)

![Upload without a selected file, view 1](../assets/screens/passthrough-router-passthrough-upstream-warning-1.webp)

![Detected inbound operations, view 1](../assets/screens/passthrough-router-passthrough-upstream-after-1.webp)

## Elements in tour order

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.url-tab"></a>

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

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.upload-tab"></a>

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

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.manual-tab"></a>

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

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.source-url"></a>

### 4. Spec URL

Optional · You fill this

Enter the approved HTTP or HTTPS address for the specification.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | https://api.example.com/openapi.json |
| Effect | Provides the inbound OpenAPI source for the reviewed operation. |
| Message and fix | Enter a URL first. → Enter the approved specification address or switch to Upload Spec File. |

[app/templates/step2_upstream.html:49](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L49) · [app/templates/step2_upstream.html:636](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L636)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.fetch"></a>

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

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.source-file"></a>

### 6. OpenAPI JSON or YAML file

Optional · You fill this

Select a reviewed JSON or YAML OpenAPI file.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | OpenAPI JSON or YAML file In the file dialog, press ⌘⇧G (macOS) or type the path (Linux), then paste. |
| Example | account-api-spec.json |
| Effect | Provides the inbound OpenAPI source for the reviewed operation. |
| Message and fix | Select a file first. → Choose the local OpenAPI JSON or YAML file before selecting Upload & Classify. |

[app/templates/step2_upstream.html:71](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L71) · [app/templates/step2_upstream.html:653](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L653)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.classify"></a>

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

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.ingest-status"></a>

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

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.operations"></a>

### 9. Detected Operations

Optional · Studio fills this

Inspect the method and path for the inbound router operation.

| Property | Details |
| --- | --- |
| Control | table |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step2_upstream.html:581](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L581)

## Done when

Detected Operations lists submitClaim and its HTTP path.

## Common mistakes

- Router classification lists operations. CRUD entity mapping belongs to the other app type.

[Next screen · Step 3: Route & Transform](passthrough-router-passthrough-route.md)

[app/templates/step2_upstream.html:30](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L30)
