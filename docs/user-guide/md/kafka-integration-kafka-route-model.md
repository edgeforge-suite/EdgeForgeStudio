# Step 3: Route Model

[Guide home](../README.md)

Choose the delivery pattern for a saved Kafka route.

## Before you start

Studio requires a saved named topic pair or a named router-pattern model with router configuration. Otherwise Step 3 redirects to Topic Ingest.

> **Kafka reference** No maintained sample; not lab-tested; values are illustrative.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![One-way route before saving, view 1](../assets/screens/kafka-integration-kafka-route-model-pattern-1.webp)

## Controls on this screen

<a id="kafka-integration-kafka-route-model--kafka-route-model.one-way"></a>

### 1. Fire-and-forget

Optional · You fill this

Forward each request without awaiting a correlated reply.

Use one-way delivery for the illustrative route. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Forward each request without awaiting a correlated reply. |
| Example | fire-and-forget |
| Effect | Configures one-way forwarding without waiting for a reply. |

[app/templates/kafka_step2_routes.html:366](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L366)

<a id="kafka-integration-kafka-route-model--kafka-route-model.reply"></a>

### 2. Request-reply

Optional · You fill this

Select this pattern to show reply channels and correlation settings.

Select this pattern to show reply channels and correlation settings. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Select this pattern to show reply channels and correlation settings. |
| Example | request-reply |
| Effect | Reveals the settings for routing replies and matching them to requests. |

[app/templates/kafka_step2_routes.html:370](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L370)

<a id="kafka-integration-kafka-route-model--kafka-route-model.router"></a>

### 3. Router

Optional · You fill this

Select this pattern to configure a request-path router.

Select this pattern to configure a request-path router. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Select this pattern to configure a request-path router. |
| Example | router |
| Effect | Reveals the routing configuration for selecting a downstream destination. |

[app/templates/kafka_step2_routes.html:374](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L374)

<a id="kafka-integration-kafka-route-model--kafka-route-model.upstream-reply"></a>

### 4. Upstream Reply Topic · not shown

Required · You fill this

Specify the topic on which the upstream system receives replies.

Specify the topic on which the upstream system receives replies. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Specify the topic on which the upstream system receives replies. |
| Example | synthetic.orders.reply |
| Effect | Names the channel where the upstream system receives the reply. |
| Shown when | Choose Request-reply to see this field. |

[app/templates/kafka_step2_routes.html:386](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L386) · [app/routes/kafka.py:1214](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1214)

<a id="kafka-integration-kafka-route-model--kafka-route-model.downstream-reply"></a>

### 5. Downstream Reply Topic · not shown

Required · You fill this

Specify the topic that supplies downstream replies.

Specify the topic that supplies downstream replies. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Specify the topic that supplies downstream replies. |
| Example | synthetic.results.reply |
| Effect | Names the channel that supplies the downstream reply. |
| Shown when | Choose Request-reply to see this field. |

[app/templates/kafka_step2_routes.html:390](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L390) · [app/routes/kafka.py:1214](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1214)

<a id="kafka-integration-kafka-route-model--kafka-route-model.upstream-reply-schema"></a>

### 6. Upstream Reply Schema (JSON) · not shown

Required · You fill this

Describe the upstream reply payload with JSON Schema.

Describe the upstream reply payload with JSON Schema. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Describe the upstream reply payload with JSON Schema. |
| Example | {"type":"object","properties":{"accepted":{"type":"boolean"}}} |
| Effect | Defines the payload structure sent back upstream. |
| Shown when | Choose Request-reply to see this field. |

[app/templates/kafka_step2_routes.html:396](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L396) · [app/routes/kafka.py:1214](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1214)

<a id="kafka-integration-kafka-route-model--kafka-route-model.downstream-reply-schema"></a>

### 7. Downstream Reply Schema (JSON) · not shown

Required · You fill this

Describe the downstream reply payload with JSON Schema.

Describe the downstream reply payload with JSON Schema. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Describe the downstream reply payload with JSON Schema. |
| Example | {"type":"object","properties":{"accepted":{"type":"boolean"}}} |
| Effect | Defines the payload structure received from downstream. |
| Shown when | Choose Request-reply to see this field. |

[app/templates/kafka_step2_routes.html:400](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L400) · [app/routes/kafka.py:1214](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1214)

<a id="kafka-integration-kafka-route-model--kafka-route-model.correlation-source"></a>

### 8. Correlation Source · not shown

Optional · You fill this

Choose header or payload for the correlation value.

Choose header or payload for the correlation value. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Choose header or payload for the correlation value. |
| Example | header |
| Effect | Selects the header or payload as the location of the correlation identifier. |
| Shown when | Choose Request-reply to see this field. |

[app/templates/kafka_step2_routes.html:406](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L406)

<a id="kafka-integration-kafka-route-model--kafka-route-model.correlation-field"></a>

### 9. Correlation Field · not shown

Required · You fill this

Name the header or field carrying the correlation identifier.

Name the header or field carrying the correlation identifier. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Name the header or field carrying the correlation identifier. |
| Example | syntheticCorrelationId |
| Effect | Names the key used to match a reply with its originating request. |
| Shown when | Choose Request-reply to see this field. |

[app/templates/kafka_step2_routes.html:413](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L413) · [app/routes/kafka.py:1214](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1214)

<a id="kafka-integration-kafka-route-model--kafka-route-model.timeout"></a>

### 10. Reply Timeout (ms) · not shown

Optional · You fill this

Enter the reply timeout in milliseconds, at least 1000.

Enter the reply timeout in milliseconds, at least 1000. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Enter the reply timeout in milliseconds, at least 1000. |
| Example | 5000 |
| Effect | Sets the maximum time the route waits for a response, in milliseconds. |
| Shown when | Choose Request-reply to see this field. |

[app/templates/kafka_step2_routes.html:417](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L417)

<a id="kafka-integration-kafka-route-model--kafka-route-model.save"></a>

### 11. Save & Continue →

Action

Save the route model to make Transform Mappings available.

| Property | Details |
| --- | --- |
| What to do | Save the route model to make Transform Mappings available. |
| Effect | Stores the selected route model and unlocks Transform Mappings. |
| Message and fix | Complete topic ingest first. → Save a named topic pair in Step 2 and return to Route Model. |

[app/templates/kafka_step2_routes.html:23](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L23) · [app/routes/kafka.py:1246](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1246)

## Done when

Saving a route model unlocks Transform Mappings.

## Common mistakes

- Reply topics, schemas, correlation and timeout appear only for request-reply.

[Next screen · Kafka Integration — Step 3: Transform Mappings](kafka-integration-kafka-transform-mappings.md)

[app/routes/kafka.py:1207](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1207) · [app/services/kafka_route_inventory.py:39](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/services/kafka_route_inventory.py#L39) · [app/services/kafka_route_inventory.py:10](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/services/kafka_route_inventory.py#L10) · [app/services/kafka_route_inventory.py:18](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/services/kafka_route_inventory.py#L18) · [app/templates/kafka_step2_routes.html:366](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step2_routes.html#L366)
