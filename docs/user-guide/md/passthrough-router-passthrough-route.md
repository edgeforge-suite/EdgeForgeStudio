# Step 3: Route & Transform

[Guide home](../README.md)

Select one inbound operation, route by field value and map flat payload fields.

## Before you start

A raw inbound OpenAPI contract must be present.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

> **Authoring note** After loading or reclassifying the source, check Default Target before saving. Select SPEC_CLAIMS if the selector shows its placeholder.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Saved Claims Intake routing and transforms, view 1](../assets/screens/passthrough-router-passthrough-route-route-1.webp)

![Saved Claims Intake routing and transforms, view 2](../assets/screens/passthrough-router-passthrough-route-route-2.webp)

![Saved Claims Intake routing and transforms, view 3](../assets/screens/passthrough-router-passthrough-route-route-3.webp)

## Elements in tour order

<a id="passthrough-router-passthrough-route--passthrough-route.inbound"></a>

### 1. Selected inbound REST operation

Required · You fill this

Choose the single inbound operation the router accepts.

| Property | Details |
| --- | --- |
| Control | select |
| What to enter | Choose an available option |
| Example | submitClaim |
| Effect | Writes the filtered upstream spec, downstream specs and passthrough routing rules. |
| Message and fix | Ingest the upstream OpenAPI spec first. → Return to Upstream Contract, upload and classify the Claims Intake spec, then choose the inbound operation. |

[app/templates/step3_passthrough.html:38](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L38) · [app/routes/passthrough.py:679](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/passthrough.py#L679)

<a id="passthrough-router-passthrough-route--passthrough-route.add-target"></a>

### 2. + Add Target

Optional · You fill this

Create a downstream target and select its operation.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step3_passthrough.html:57](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L57)

<a id="passthrough-router-passthrough-route--passthrough-route.route-field"></a>

### 3. Route Field

Required · You fill this

Choose the inbound request field whose value selects the target.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | lineOfBusiness |
| Effect | Writes the filtered upstream spec, downstream specs and passthrough routing rules. |

[app/templates/step3_passthrough.html:71](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L71)

<a id="passthrough-router-passthrough-route--passthrough-route.default-target"></a>

### 4. Default Target

Required · You fill this

Select the target used when no equality row matches.

| Property | Details |
| --- | --- |
| Control | select |
| What to enter | Choose an available option |
| Example | SPEC_CLAIMS |
| Effect | Writes the filtered upstream spec, downstream specs and passthrough routing rules. |

[app/templates/step3_passthrough.html:76](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L76)

<a id="passthrough-router-passthrough-route--passthrough-route.add-route"></a>

### 5. + Add Route

Optional · You fill this

Add one equality match and its downstream system.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step3_passthrough.html:84](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L84)

<a id="passthrough-router-passthrough-route--passthrough-route.match"></a>

### 6. match value

Optional · You fill this

Enter the literal inbound value that selects a downstream system. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | AUTO |
| Effect | Writes the filtered upstream spec, downstream specs and passthrough routing rules. |

[app/templates/step3_passthrough.html:293](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L293)

<a id="passthrough-router-passthrough-route--passthrough-route.target"></a>

### 7. target

Optional · You fill this

Select the system that handles this match. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | select |
| What to enter | Choose an available option |
| Example | AUTO_CLAIMS |
| Effect | Writes the filtered upstream spec, downstream specs and passthrough routing rules. |

[app/templates/step3_passthrough.html:294](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L294)

<a id="passthrough-router-passthrough-route--passthrough-route.add-transform"></a>

### 8. + Add Transform

Optional · You fill this

Add a flat source-to-target field transformation.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/step3_passthrough.html:106](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L106)

<a id="passthrough-router-passthrough-route--passthrough-route.source"></a>

### 9. source field

Optional · You fill this

Use a field from the inbound payload. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | amount |
| Effect | Writes the filtered upstream spec, downstream specs and passthrough routing rules. |

[app/templates/step3_passthrough.html:310](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L310)

<a id="passthrough-router-passthrough-route--passthrough-route.destination"></a>

### 10. target field

Optional · You fill this

Use the field name expected by the target. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | claimAmount |
| Effect | Writes the filtered upstream spec, downstream specs and passthrough routing rules. |

[app/templates/step3_passthrough.html:311](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L311)

<a id="passthrough-router-passthrough-route--passthrough-route.save"></a>

### 11. Save & Continue →

Optional · You fill this

Persist the reviewed operation, targets, route matches and transforms.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Writes the filtered upstream spec, downstream specs and passthrough routing rules. |

[app/templates/step3_passthrough.html:115](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L115)

## Done when

AUTO and PROP route to their selected systems, with a default for other values.

## Common mistakes

- Match the incoming field value exactly and choose a default target.

[Next screen · Step 6: Rules](passthrough-router-rules-mappings.md)

[app/templates/step3_passthrough.html:38](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L38)
