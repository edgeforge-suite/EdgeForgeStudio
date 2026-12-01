# Step 2: Topic Ingest

[Guide home](../README.md)

Describe the consumer and one topic pair.

## Before you start

Create a new Kafka Integration project through Step 1.

> **Kafka reference** No maintained sample; not lab-tested; values are illustrative.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Empty Kafka project, view 1](../assets/screens/kafka-integration-kafka-topic-ingest-empty-1.webp)

![One illustrative topic pair entered, view 1](../assets/screens/kafka-integration-kafka-topic-ingest-pair-1.webp)

![One illustrative topic pair entered, view 2](../assets/screens/kafka-integration-kafka-topic-ingest-pair-2.webp)

## Elements in tour order

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.consumer-group"></a>

### 1. Consumer Group

Required · You fill this

Set the consumer group for the Kafka integration.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | synthetic.orders.group |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |
| Message and fix | consumer_group is required. → Enter synthetic.orders.group for this illustration. |

[app/templates/kafka_step1_topics.html:30](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L30) · [app/routes/kafka.py:822](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L822)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.concurrency"></a>

### 2. Concurrency

Required · You fill this

Choose a consumer concurrency from 1 through 10.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Whole number from 1 through 10. |
| Example | 1 |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |
| Message and fix | concurrency must be between 1 and 10. → Use 1 for the illustrative route. |

[app/templates/kafka_step1_topics.html:34](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L34) · [app/routes/kafka.py:1127](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1127)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.add-route"></a>

### 3. + Add Route

Optional · You fill this

Add a topic pair to describe a synthetic inbound and outbound channel.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/kafka_step1_topics.html:134](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L134)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.route-name"></a>

### 4. Route Name

Required · You fill this

Name this fixed topic pair before moving to the route model. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | synthetic-orders |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |
| Message and fix | Each topic pair requires route_name, upstream_topic, and downstream_topic. → Fill in a route name and both topic names. |

[app/templates/kafka_step1_topics.html:170](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L170) · [app/routes/kafka.py:1155](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/routes/kafka.py#L1155)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.upstream-topic"></a>

### 5. Upstream Topic

Required · You fill this

Enter the illustrative input topic. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | synthetic.orders.in |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |

[app/templates/kafka_step1_topics.html:174](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L174)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.upstream-system"></a>

### 6. Upstream System

Optional · You fill this

Name the illustrative sending system. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | SyntheticInput |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |

[app/templates/kafka_step1_topics.html:178](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L178)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.downstream-topic"></a>

### 7. Downstream Topic

Required · You fill this

Enter the illustrative output topic. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | synthetic.orders.out |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |

[app/templates/kafka_step1_topics.html:184](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L184)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.downstream-system"></a>

### 8. Downstream System

Optional · You fill this

Name the illustrative receiving system. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | SyntheticOutput |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |

[app/templates/kafka_step1_topics.html:188](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L188)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.schemas"></a>

### 9. Schema payloads

Optional · You fill this

Expand the pair’s schema fields to describe both JSON payloads. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | disclosure |
| What to enter | Activate this control. |
| Example | — |
| Effect | Inspect or navigate the current project. Viewing this control does not write a package. |

[app/templates/kafka_step1_topics.html:192](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L192)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.input-schema"></a>

### 10. Upstream Schema (JSON)

Optional · You fill this

Provide the JSON schema for the input event. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | JSON text |
| Example | {"type":"object","properties":{"orderId":{"type":"string"}}} |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |

[app/templates/kafka_step1_topics.html:196](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L196)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.output-schema"></a>

### 11. Downstream Schema (JSON)

Optional · You fill this

Provide the JSON schema for the output event. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | JSON text |
| Example | {"type":"object","properties":{"orderId":{"type":"string"}}} |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |

[app/templates/kafka_step1_topics.html:200](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L200)

<a id="kafka-integration-kafka-topic-ingest--kafka-topic-ingest.save"></a>

### 12. Save & Continue →

Optional · You fill this

Save the topic pair to make its route model available.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Activate this control. |
| Example | — |
| Effect | Saves consumer settings and topic-pair contract inputs for a future Kafka package. |

[app/templates/kafka_step1_topics.html:142](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L142)

## Done when

Save a named pair with its input and output topics to open Step 3. The route guard also accepts a named router-pattern model with router configuration.

## Common mistakes

- A consumer group, a route name and both topic names are required.

[Next screen · Step 3: Route Model](kafka-integration-kafka-route-model.md)

[app/templates/kafka_step1_topics.html:30](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/kafka_step1_topics.html#L30)
