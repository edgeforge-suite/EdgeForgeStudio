# Step 2: Topic Ingest

[Guide home](../README.md)

Describe the consumer and one topic pair.

## Before you start

Create a new Kafka Integration project through Step 1.

> **Kafka reference** No maintained sample; not lab-tested; values are illustrative.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Empty Kafka project, view 1](../assets/screens/kafka-integration-kafka-topic-ingest-empty-1.webp)

![One illustrative topic pair entered, view 1](../assets/screens/kafka-integration-kafka-topic-ingest-pair-1.webp)

![One illustrative topic pair entered, view 2](../assets/screens/kafka-integration-kafka-topic-ingest-pair-2.webp)

## Controls on this screen

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.consumer-group"></a>

### 1. Consumer Group

Required · You fill this

Set the consumer group for the Kafka integration.

| Property | Details |
| --- | --- |
| What to enter | Set the consumer group for the Kafka integration. |
| Example | synthetic.orders.group |
| Effect | Sets the consumer group used by this Kafka integration. |
| Message and fix | consumer_group is required. → Enter synthetic.orders.group for this illustration. |

[app/templates/kafka_step1_topics.html:30](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L30) · [app/routes/kafka.py:822](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L822)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.concurrency"></a>

### 2. Concurrency

Required · You fill this

Choose a consumer concurrency from 1 through 10.

| Property | Details |
| --- | --- |
| What to enter | Choose a consumer concurrency from 1 through 10. |
| Example | 1 |
| Effect | Sets the number of concurrent consumers for the route. |
| Message and fix | concurrency must be between 1 and 10. → Use 1 for the illustrative route. |

[app/templates/kafka_step1_topics.html:34](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L34) · [app/routes/kafka.py:1127](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1127)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.add-route"></a>

### 3. + Add Route

Action

Add a topic pair describing the inbound and outbound channels.

Add a topic pair to describe a synthetic inbound and outbound channel.

| Property | Details |
| --- | --- |
| What to do | Add a topic pair describing the inbound and outbound channels. |
| Effect | Adds an editable topic-pair row. |

[app/templates/kafka_step1_topics.html:134](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L134)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.route-name"></a>

### 4. Route Name

Required · You fill this

Name this fixed topic pair before moving to the route model.

Name this fixed topic pair before moving to the route model. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Name this fixed topic pair before moving to the route model. |
| Example | synthetic-orders |
| Effect | Identifies the saved pair when configuring its route model. |
| Message and fix | Each topic pair requires route_name, upstream_topic, and downstream_topic. → Fill in a route name and both topic names. |

[app/templates/kafka_step1_topics.html:170](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L170) · [app/routes/kafka.py:1155](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1155)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.upstream-topic"></a>

### 5. Upstream Topic

Required · You fill this

Name the topic from which the generated integration consumes events.

Enter the illustrative input topic. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Name the topic from which the generated integration consumes events. |
| Example | synthetic.orders.in |
| Effect | Names the input channel from which the route consumes events. |

[app/templates/kafka_step1_topics.html:174](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L174)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.upstream-system"></a>

### 6. Upstream System

Optional · You fill this

Name the system that sends the input event.

Name the illustrative sending system. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Name the system that sends the input event. |
| Example | SyntheticInput |
| Effect | Identifies the system supplying inbound events. |

[app/templates/kafka_step1_topics.html:178](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L178)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.downstream-topic"></a>

### 7. Downstream Topic

Required · You fill this

Name the topic to which the generated integration sends events.

Enter the illustrative output topic. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Name the topic to which the generated integration sends events. |
| Example | synthetic.orders.out |
| Effect | Names the destination channel for outgoing events. |

[app/templates/kafka_step1_topics.html:184](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L184)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.downstream-system"></a>

### 8. Downstream System

Optional · You fill this

Name the system that receives the output event.

Name the illustrative receiving system. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Name the system that receives the output event. |
| Example | SyntheticOutput |
| Effect | Identifies the system receiving outbound events. |

[app/templates/kafka_step1_topics.html:188](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L188)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.schemas"></a>

### 9. Schema payloads

Action

Expand the pair’s schema fields to describe both JSON payloads.

Expand the pair’s schema fields to describe both JSON payloads. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to do | Expand the pair’s schema fields to describe both JSON payloads. |
| Effect | Shows the input and output schema editors for this pair. |

[app/templates/kafka_step1_topics.html:192](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L192)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.input-schema"></a>

### 10. Upstream Schema (JSON)

Optional · You fill this

Provide the JSON schema for the input event.

Provide the JSON schema for the input event. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Provide the JSON schema for the input event. |
| Example | {"type":"object","properties":{"orderId":{"type":"string"}}} |
| Effect | Describes the structure of the event read from the upstream topic. |

[app/templates/kafka_step1_topics.html:196](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L196)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.output-schema"></a>

### 11. Downstream Schema (JSON)

Optional · You fill this

Provide the JSON schema for the output event.

Provide the JSON schema for the output event. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Provide the JSON schema for the output event. |
| Example | {"type":"object","properties":{"orderId":{"type":"string"}}} |
| Effect | Describes the structure written to the downstream topic. |

[app/templates/kafka_step1_topics.html:200](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L200)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.save"></a>

### 12. Save & Continue →

Action

Save the topic pair to make its route model available.

| Property | Details |
| --- | --- |
| What to do | Save the topic pair to make its route model available. |
| Effect | Stores the configured pair and makes its route model available. |

[app/templates/kafka_step1_topics.html:142](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L142)

## Done when

Save a named pair with its input and output topics to open Step 3. The route guard also accepts a named router-pattern model with router configuration.

## Common mistakes

- A consumer group, a route name and both topic names are required.

[Next screen · Step 3: Route Model](kafka-integration-kafka-route-model.md)

[app/templates/kafka_step1_topics.html:30](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L30)
