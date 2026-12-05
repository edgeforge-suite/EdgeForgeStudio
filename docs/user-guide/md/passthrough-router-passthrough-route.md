# Step 3: Route & Transform

[Guide home](../README.md)

Select one inbound operation, route by field value and map flat payload fields.

## Before you start

A raw inbound OpenAPI contract must be present.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

> **Authoring note** After loading or reclassifying the source, check Default Target before saving. Select SPEC_CLAIMS if the selector shows its placeholder.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Saved Claims Intake routing and transforms, view 1](../assets/screens/passthrough-router-passthrough-route-route-1.webp)

![Saved Claims Intake routing and transforms, view 2](../assets/screens/passthrough-router-passthrough-route-route-2.webp)

![Saved Claims Intake routing and transforms, view 3](../assets/screens/passthrough-router-passthrough-route-route-3.webp)

## Controls on this screen

<a id="passthrough-router-passthrough-route--passthrough-route.inbound"></a>

### 1. Selected inbound REST operation

Required · You fill this

Choose the single inbound operation the router accepts.

| Property | Details |
| --- | --- |
| What to enter | Choose the single inbound operation the router accepts. |
| Example | submitClaim |
| Effect | Selects the inbound operation included in the router package. |
| Message and fix | Ingest the upstream OpenAPI spec first. → Return to Upstream Contract, upload and classify the Claims Intake spec, then choose the inbound operation. |

[app/templates/step3_passthrough.html:38](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L38) · [app/routes/passthrough.py:679](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/passthrough.py#L679)

<a id="passthrough-router-passthrough-route--passthrough-route.add-target"></a>

### 2. + Add Target

Action

Create a downstream target and select its operation.

| Property | Details |
| --- | --- |
| What to do | Create a downstream target and select its operation. |
| Effect | Adds a downstream target for configuration. |

[app/templates/step3_passthrough.html:57](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L57)

<a id="passthrough-router-passthrough-route--passthrough-route.route-field"></a>

### 3. Route Field

Required · You fill this

Choose the inbound request field whose value selects the target.

| Property | Details |
| --- | --- |
| What to enter | Choose the inbound request field whose value selects the target. |
| Example | lineOfBusiness |
| Effect | Sets the inbound field checked when choosing a destination. |

[app/templates/step3_passthrough.html:71](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L71)

<a id="passthrough-router-passthrough-route--passthrough-route.default-target"></a>

### 4. Default Target

Required · You fill this

Select the target used when no equality row matches.

| Property | Details |
| --- | --- |
| What to enter | Select the target used when no equality row matches. |
| Example | SPEC_CLAIMS |
| Effect | Sets the destination used if none of the configured matches applies. |

[app/templates/step3_passthrough.html:76](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L76)

<a id="passthrough-router-passthrough-route--passthrough-route.add-route"></a>

### 5. + Add Route

Action

Add one equality match and its downstream system.

| Property | Details |
| --- | --- |
| What to do | Add one equality match and its downstream system. |
| Effect | Adds an equality condition and its destination to the route table. |

[app/templates/step3_passthrough.html:84](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L84)

<a id="passthrough-router-passthrough-route--passthrough-route.match"></a>

### 6. match value

Optional · You fill this

Enter the literal inbound value that selects a downstream system.

Enter the literal inbound value that selects a downstream system. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Enter the literal inbound value that selects a downstream system. |
| Example | AUTO |
| Effect | Sets the literal value tested against the incoming route field. |

[app/templates/step3_passthrough.html:293](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L293)

<a id="passthrough-router-passthrough-route--passthrough-route.target"></a>

### 7. target

Optional · You fill this

Select the system that handles this match.

Select the system that handles this match. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Select the system that handles this match. |
| Example | AUTO_CLAIMS |
| Effect | Sends matching requests to the selected system. |

[app/templates/step3_passthrough.html:294](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L294)

<a id="passthrough-router-passthrough-route--passthrough-route.add-transform"></a>

### 8. + Add Transform

Action

Add a flat source-to-target field transformation.

| Property | Details |
| --- | --- |
| What to do | Add a flat source-to-target field transformation. |
| Effect | Adds a field transformation to the selected target. |

[app/templates/step3_passthrough.html:106](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L106)

<a id="passthrough-router-passthrough-route--passthrough-route.source"></a>

### 9. source field

Optional · You fill this

Use a field from the inbound payload.

Use a field from the inbound payload. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Use a field from the inbound payload. |
| Example | amount |
| Effect | Chooses the inbound value supplied to the transformation. |

[app/templates/step3_passthrough.html:310](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L310)

<a id="passthrough-router-passthrough-route--passthrough-route.destination"></a>

### 10. target field

Optional · You fill this

Use the field name expected by the target.

Use the field name expected by the target. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Use the field name expected by the target. |
| Example | claimAmount |
| Effect | Names the field populated on the downstream request. |

[app/templates/step3_passthrough.html:311](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L311)

<a id="passthrough-router-passthrough-route--passthrough-route.save"></a>

### 11. Save & Continue →

Action

Persist the reviewed operation, targets, route matches and transforms.

| Property | Details |
| --- | --- |
| What to do | Persist the reviewed operation, targets, route matches and transforms. |
| Effect | Saves the inbound choice, targets and routing decisions for export. |

[app/templates/step3_passthrough.html:115](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L115)

## Done when

AUTO and PROP route to their selected systems, with a default for other values.

## Common mistakes

- Match the incoming field value exactly and choose a default target.

[Next screen · Step 6: Rules](passthrough-router-rules-mappings.md)

[app/templates/step3_passthrough.html:38](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_passthrough.html#L38)
