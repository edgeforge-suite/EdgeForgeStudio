# Kafka Integration — Step 3: Transform Mappings

[Guide home](../README.md)

Describe how an input event maps to an output event. This is registry Step 4.

## Before you start

Studio requires a saved route model. Otherwise Step 4 redirects to Route Model, which sends an empty project to Topic Ingest.

> **Kafka reference** No maintained sample; not lab-tested; values are illustrative.

> **Authoring note** The rail calls this Step 4. The current page heading says “Kafka Integration — Step 3: Transform Mappings”. The reference stops here.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![After saving the one-way route, view 1](../assets/screens/kafka-integration-kafka-transform-mappings-mapping-1.webp)

## Elements in tour order

<a id="kafka-integration-kafka-transform-mappings--kafka-transform-mappings.request"></a>

### 1. Request Mappings

Optional · Studio fills this

Inspect the request transformation for the saved one-way route.

| Property | Details |
| --- | --- |
| Control | panel |
| What to enter | Read the displayed value. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/kafka_step3_transforms.html:180](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step3_transforms.html#L180)

<a id="kafka-integration-kafka-transform-mappings--kafka-transform-mappings.add-mapping"></a>

### 2. + Add Mapping

Optional · You fill this

Add a field translation from the input event to the output.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/kafka_step3_transforms.html:183](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step3_transforms.html#L183)

<a id="kafka-integration-kafka-transform-mappings--kafka-transform-mappings.save"></a>

### 3. Save & Continue →

Optional · You fill this

Save the route’s transform mappings when you are ready to leave the screen.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Saves configured transform rows for the route when you continue. |
| Message and fix | Unable to save transform mappings. → Reopen the saved route in Step 3. Check each request mapping against the input and output schema before retrying. |

[app/templates/kafka_step3_transforms.html:14](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step3_transforms.html#L14) · [app/templates/kafka_step3_transforms.html:254](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step3_transforms.html#L254)

## Done when

You can locate Request Mappings for the saved route. The illustrative capture ends here.

## Common mistakes

- The page heading says Step 3. Its registry and rail position are 4.

[app/routes/kafka.py:1373](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1373) · [app/templates/kafka_step3_transforms.html:180](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step3_transforms.html#L180)
