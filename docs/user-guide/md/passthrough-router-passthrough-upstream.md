# Step 2: Upstream Contract

[Guide home](../README.md)

Choose the single inbound OpenAPI contract for the router.

## Before you start

Open the maintained synthetic Claims Intake Router project.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Inbound source choices, view 1](../assets/screens/passthrough-router-passthrough-upstream-source-1.webp)

![Local spec file, view 1](../assets/screens/passthrough-router-passthrough-upstream-file-1.webp)

![Upload without a selected file, view 1](../assets/screens/passthrough-router-passthrough-upstream-warning-1.webp)

![Detected inbound operations, view 1](../assets/screens/passthrough-router-passthrough-upstream-after-1.webp)

## Controls on this screen

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.url-tab"></a>

### 1. OpenAPI URL

Action

Choose this tab when a source system publishes the reviewed OpenAPI contract.

| Property | Details |
| --- | --- |
| What to do | Choose this tab when a source system publishes the reviewed OpenAPI contract. |
| Effect | Shows the URL field for an upstream OpenAPI specification. |

[app/templates/step2_upstream.html:30](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L30)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.upload-tab"></a>

### 2. Upload Spec File

Action

Choose a local file for the upstream contract.

| Property | Details |
| --- | --- |
| What to do | Choose a local file for the upstream contract. |
| Effect | Shows the file picker for a local JSON or YAML specification. |

[app/templates/step2_upstream.html:31](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L31)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.manual-tab"></a>

### 3. Manual / Samples Only

Action

Explore entity scope manually before bringing in an export-ready contract.

| Property | Details |
| --- | --- |
| What to do | Explore entity scope manually before bringing in an export-ready contract. |
| Effect | Opens the manual input view for initial planning. |

[app/templates/step2_upstream.html:32](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L32)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.source-url"></a>

### 4. Spec URL

Optional · You fill this

Enter the approved HTTP or HTTPS address for the specification.

| Property | Details |
| --- | --- |
| What to enter | Enter the approved HTTP or HTTPS address for the specification. |
| Example | https://api.example.com/openapi.json |
| Effect | Supplies the address Studio will fetch when you classify the specification. |
| Message and fix | Enter a URL first. → Enter the approved specification address or switch to Upload Spec File. |

[app/templates/step2_upstream.html:49](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L49) · [app/templates/step2_upstream.html:636](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L636)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.fetch"></a>

### 5. Fetch & Classify

Action

Fetch the chosen address under Studio’s URL policy and inspect the result.

| Property | Details |
| --- | --- |
| What to do | Fetch the chosen address under Studio’s URL policy and inspect the result. |
| Effect | Retrieves the specified contract and populates the classification results. |

[app/templates/step2_upstream.html:53](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L53)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.source-file"></a>

### 6. OpenAPI JSON or YAML file

Optional · You fill this

Select a reviewed JSON or YAML OpenAPI file.

| Property | Details |
| --- | --- |
| What to enter | Select a reviewed JSON or YAML OpenAPI file. In the file dialog, press ⌘⇧G (macOS) or type the path (Linux), then paste. |
| Example | account-api-spec.json |
| Effect | Selects the contract file that Upload & Classify will inspect. |
| Message and fix | Select a file first. → Choose the local OpenAPI JSON or YAML file before selecting Upload & Classify. |

[app/templates/step2_upstream.html:71](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L71) · [app/templates/step2_upstream.html:653](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L653)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.classify"></a>

### 7. Upload & Classify

Action

Read the file into project state and classify its schemas and operations.

| Property | Details |
| --- | --- |
| What to do | Read the file into project state and classify its schemas and operations. |
| Effect | Reads the selected file and makes its discovered operations available for review. |

[app/templates/step2_upstream.html:74](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L74)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.ingest-status"></a>

### 8. Contract ingest result

Display · Studio fills this

Check the ingest result for a missing file or an error from the selected source.

Read the outcome before moving on to the next step.

| Property | Details |
| --- | --- |
| Studio label | Select a file first. |
| What to read | Read the message after classifying the specification. |
| Effect | Reports whether the preceding ingest action succeeded or needs attention. |

[app/templates/step2_upstream.html:103](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L103)

<a id="passthrough-router-passthrough-upstream--passthrough-upstream.operations"></a>

### 9. Detected Operations

Display · Studio fills this

Inspect the method and path for the inbound router operation.

| Property | Details |
| --- | --- |
| What to read | Inspect the method and path for the inbound router operation. |
| Effect | Shows the inbound operations available for selecting a router entry point. |

[app/templates/step2_upstream.html:581](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L581)

## Done when

Detected Operations lists submitClaim and its HTTP path.

## Common mistakes

- Router classification lists operations. CRUD entity mapping belongs to the other app type.

[Next screen · Step 3: Route & Transform](passthrough-router-passthrough-route.md)

[app/templates/step2_upstream.html:30](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L30)
