# Troubleshooting

[Guide home](../README.md)

## Run the Account sample

| If you see this | What to do | Lab step |
| --- | --- | --- |
| Maven names a different Java than `java -version` | mac: Point both at the same JDK 17: run `export JAVA_HOME="$(/usr/libexec/java_home -v 17)"` and `export PATH="$JAVA_HOME/bin:$PATH"`, then repeat the checks. · linux: Set `JAVA_HOME` to your JDK 17 folder (often under `/usr/lib/jvm`), run `export PATH="$JAVA_HOME/bin:$PATH"`, then repeat the checks. | [Step 1](lab-1.md#step-1) |
| `python3.11: command not found` | Install Python 3.11, open a new terminal and repeat the checks. | [Step 1](lab-1.md#step-1) |
| An older Java or Maven | Install JDK 17 and Maven 3.9 or later. Lab 1 uses the Java 17 profile. | [Step 1](lab-1.md#step-1) |
| `HTTP 000` after a `curl:` error, such as `Could not resolve host` or `timed out` | The request didn't get through: no network connection, a name lookup problem, or a proxy or firewall in the way. Check your connection, then ask your network team, or set up pip and Maven for your organization's proxy or mirror. | [Step 2](lab-1.md#step-2) |
| `HTTP 403` or `HTTP 407` | A proxy refused the request or wants you to sign in. Set up pip and Maven for your organization's proxy or mirror, or ask your network team. | [Step 2](lab-1.md#step-2) |
| `Repository not found`, or a password prompt | Check the organization and repository spelling in the clone command, then check GitHub access from your terminal. | [Step 3](lab-1.md#step-3) |
| A checkout shows an unexpected tag | Use a fresh checkouts folder and repeat the two clone commands to get the correct tag for each project. | [Step 3](lab-1.md#step-3) |
| `destination path ... already exists` | A checkout is already there, and the box stopped at that line. Use it if it is clean and at the expected tag for that repository; if only one of the two was there, run the other `git clone` line on its own from your checkouts folder. Or choose another folder in Setup. | [Step 3](lab-1.md#step-3) |
| `mkdir` or `cd` fails | The box stopped before cloning anything. In Setup, use a full path to a folder you can write to. | [Step 3](lab-1.md#step-3) |
| `cd` reports `no such file or directory` | The box stopped before creating anything. Check the checkouts folder in Setup, and that step 3 finished. | [Step 4](lab-1.md#step-4) |
| A `.venv` was there before this lab, or an earlier attempt left a broken one (`.venv/bin/python: No such file or directory`) | This lab needs a new environment of its own. Choose a new checkouts folder in Setup and repeat from step 3. | [Step 4](lab-1.md#step-4) |
| `pip install` fails while downloading (a timeout, `403` or `407`) | pip can't download from PyPI. Step 2 only checked that PyPI answers. Set pip up for your organization's proxy or mirror, or ask your network team. | [Step 4](lab-1.md#step-4) |
| `pip check` lists conflicts | The environment mixes packages. Make sure every command used that checkout's own `.venv/bin/python`. If conflicts remain, choose a new checkouts folder in Setup and repeat from step 3. | [Step 4](lab-1.md#step-4) |
| `python3.11 -m venv` fails | mac: Reinstall Python 3.11 from a full installer, then repeat this step. · linux: Install the venv module for Python 3.11 (on Debian and Ubuntu, the `python3.11-venv` package), then repeat this step. | [Step 4](lab-1.md#step-4) |
| `Address already in use` | Another program uses your Studio port (8080 unless you changed it). Pick another Studio port in Setup, then run this step again. | [Step 5](lab-1.md#step-5) |
| `no such file or directory: .venv/bin/uvicorn` | Studio's environment was not created. Go back to step 4. | [Step 5](lab-1.md#step-5) |
| `cd` reports `no such file or directory` | The box stopped before starting anything. Check the checkouts folder in Setup, and that step 3 finished. | [Step 5](lab-1.md#step-5) |
| Studio does not open | Check that terminal 1 is still running and that the address uses your Studio port (8080 unless you changed it). | [Step 6](lab-1.md#step-6) |
| A different app name | Another file was chosen. Open the file named above. | [Step 6](lab-1.md#step-6) |
| The Java 21 / PostgreSQL profile is still selected | The sample's default is Java 21 with PostgreSQL. Choose `springboot-legacy-compatible`. | [Step 7](lab-1.md#step-7) |
| The output path is rejected | It must be inside this session's workspace folder: `your Studio state folder/workspaces/<listed folder>/output`. | [Step 7](lab-1.md#step-7) |
| `ls` says `No such file or directory` | Check the folder entered in step 5 against the path printed in terminal 1. | [Step 7](lab-1.md#step-7) |
| Other operations are selected in Step 3 | Clear them. This lab covers `createAccount` only; the sample's other descriptions are not tested behaviour. | [Step 8](lab-1.md#step-8) |
| Generate can't find the Engine | Check the Engine path in Studio's Step 1. It should be `your Engine checkout`. | [Step 9](lab-1.md#step-9) |
| Build fails while downloading | Maven can't download what the build needs. Step 2 only checked that Maven Central answers. Set Maven up for your organization's proxy or mirror, or ask your network team. | [Step 9](lab-1.md#step-9) |
| Build fails with a Java version error | Java and Maven must both use JDK 17, and the profile must be `springboot-legacy-compatible`. See steps 1 and 7. | [Step 9](lab-1.md#step-9) |
| Docker Studio exports must stay under /workspace/data/GeneratedApps. | Restart with fresh state under the configured Docker output root as described in the Start Studio step. Open the saved project and choose the output folder inside that session workspace. | [Step 9](lab-1.md#step-9) |
| `Connection refused` | Nothing listens on your generated app’s port. Check the address in Studio's Step 8 and the App port in Setup. | [Step 10](lab-1.md#step-10) |
| Every request gets an HTML page or 404 | You may be calling Studio (your Studio port (8080 unless you changed it)). Use the app's port from step 9. | [Step 10](lab-1.md#step-10) |
| A `curl` line prints nothing: something still answers on that port | mac: For Studio's port, press Ctrl+C in terminal 1. For the app's port, use **Stop** in Studio's Step 8; if Studio is already stopped, quit the app's Java process in Activity Monitor. Remove nothing until both lines fail to connect. · linux: For Studio's port, press Ctrl+C in terminal 1. For the app's port, use **Stop** in Studio's Step 8; if Studio is already stopped, end the app's Java process in your system monitor. Remove nothing until both lines fail to connect. | [Step 11](lab-1.md#step-11) |
| `EF_LAB1_TMP: is not set in this terminal` | Nothing was listed or removed. Use terminal 1. If you closed it, use the last box, which looks at the Setup state folder instead. | [Step 11](lab-1.md#step-11) |
| The name doesn't start with `tmp.`, the listing shows more than `studio-state`, or you aren't sure | Remove nothing. This isn't only the folder step 5 made, or the Setup value doesn't match it. Leaving it in place is safe. | [Step 11](lab-1.md#step-11) |

## Build the Account project yourself

| If you see this | What to do | Lab step |
| --- | --- | --- |
| The header names an existing project | Use the isolated Studio instance with fresh state and the intended port. | [Step 1](lab-2.md#step-1) |
| Select a file first. | Use the file chooser before clicking Upload & Classify. | [Step 2](lab-2.md#step-2) |
| The persistence identity picker is missing | Save the entity and operation selection first, then reopen Step 3. | [Step 3](lab-2.md#step-3) |
| The primary key is missing from the preview | Paste the complete reviewed SQL into the manual override. Regenerating from columns discards that override. | [Step 4](lab-2.md#step-4) |
| A field starts in the preceding field | Check the width and the following one-based start. The final field starts at 50. | [Step 5](lab-2.md#step-5) |
| The project has only the allowed-status rule | Check whether you opened the saved sample. A fresh project derives rules when first visiting Step 6. | [Step 6](lab-2.md#step-6) |
| Manual Follow-Up lists unresolved decisions | Return to the indicated screen, save the missing contract or mapping, and review again. | [Step 7](lab-2.md#step-7) |
| The create call reaches Studio instead of the generated app | Use the port shown under Local app base URL. H2 starts empty after each restart. | [Step 8](lab-2.md#step-8) |

## Step 2: Upstream Contract

| Studio message | Fix | Control |
| --- | --- | --- |
| Enter a URL first. | Enter the approved specification address or switch to Upload Spec File. | [Spec URL](crud-upstream-ingest.md#crud-upstream-ingest--upstream-ingest.source-url) |
| Select a file first. | Choose the local OpenAPI JSON or YAML file before selecting Upload & Classify. | [OpenAPI JSON or YAML file](crud-upstream-ingest.md#crud-upstream-ingest--upstream-ingest.source-file) |

## Step 3: Entity Model

| Studio message | Fix | Control |
| --- | --- | --- |
| Select at least one entity to continue. | Select Account and save the selection again. | [Account](crud-entity-model.md#crud-entity-model--entity-model.entity) |

## Step 4: Data Handoffs

| Studio message | Fix | Control |
| --- | --- | --- |
| The data handoff could not be saved. | Open the focused handoff, check the highlighted field and effective SQL, and save it again. | [Save](crud-data-handoffs.md#crud-data-handoffs--data-handoffs.save) |

## Step 5: Downstream Interfaces

| Studio message | Fix | Control |
| --- | --- | --- |
| The downstream interface could not be saved. | Review the highlighted contract fields and repair the layout or mapping before saving again. | [Save New & Continue →](crud-downstream-interfaces.md#crud-downstream-interfaces--downstream-interfaces.save-new) |

## Step 6: Rules

| Studio message | Fix | Control |
| --- | --- | --- |
| Rule-set was not saved. | Review the first rule blocker for this entity, correct its field or value and save again. | [Save rule-set](crud-rules-mappings.md#crud-rules-mappings--rules-mappings.save) |
| Legacy notes were not saved. | Check the note slug and retry saving the notes before leaving this step. | [Notes](crud-rules-mappings.md#crud-rules-mappings--rules-mappings.notes) |

## Step 7: Review Checkpoint

| Studio message | Fix | Control |
| --- | --- | --- |
| Review posture could not be updated. | Reload Review and retry marking the current project reviewed. Inspect the separate completeness findings before export. | [Mark reviewed](crud-review.md#crud-review--review.review-posture) |

## Step 8: Export Package & Run Generated App

| Studio message | Fix | Control |
| --- | --- | --- |
| Export the package first. | Choose Write to Disk, wait for the written file count, then choose Validate Package. | [Validate Package](crud-export-build-run.md#crud-export-build-run--export-build-run.validate) |
| ❌ Export failed — fix blockers and try again. | Open Completeness in Review, resolve the listed authoring blockers and repeat Export & Validate. | [Export & Validate](crud-export-build-run.md#crud-export-build-run--export-build-run.pipeline) |
| Generate the app first. | Write and validate the package, generate the app, then choose Build. | [Build](crud-export-build-run.md#crud-export-build-run--export-build-run.build) |
| Build the app successfully first. | Choose Build and inspect the build output before starting the generated app. | [Run](crud-export-build-run.md#crud-export-build-run--export-build-run.run) |

## Step 2: Upstream Contract

| Studio message | Fix | Control |
| --- | --- | --- |
| Enter a URL first. | Enter the approved specification address or switch to Upload Spec File. | [Spec URL](passthrough-router-passthrough-upstream.md#passthrough-router-passthrough-upstream--passthrough-upstream.source-url) |
| Select a file first. | Choose the local OpenAPI JSON or YAML file before selecting Upload & Classify. | [OpenAPI JSON or YAML file](passthrough-router-passthrough-upstream.md#passthrough-router-passthrough-upstream--passthrough-upstream.source-file) |

## Step 3: Route & Transform

| Studio message | Fix | Control |
| --- | --- | --- |
| Ingest the upstream OpenAPI spec first. | Return to Upstream Contract, upload and classify the Claims Intake spec, then choose the inbound operation. | [Selected inbound REST operation](passthrough-router-passthrough-route.md#passthrough-router-passthrough-route--passthrough-route.inbound) |

## Step 6: Rules

| Studio message | Fix | Control |
| --- | --- | --- |
| Legacy notes were not saved. | Check the note slug and retry saving the notes before leaving this step. | [Notes](passthrough-router-rules-mappings.md#passthrough-router-rules-mappings--rules-mappings.notes) |

## Step 7: Review Checkpoint

| Studio message | Fix | Control |
| --- | --- | --- |
| Review posture could not be updated. | Reload Review and retry marking the current project reviewed. Inspect the separate completeness findings before export. | [Mark reviewed](passthrough-router-review.md#passthrough-router-review--review.review-posture) |

## Step 8: Export Package & Run Generated App

| Studio message | Fix | Control |
| --- | --- | --- |
| Export the package first. | Choose Write to Disk, wait for the written file count, then choose Validate Package. | [Validate Package](passthrough-router-export-build-run.md#passthrough-router-export-build-run--export-build-run.validate) |
| ❌ Export failed — fix blockers and try again. | Open Completeness in Review, resolve the listed authoring blockers and repeat Export & Validate. | [Export & Validate](passthrough-router-export-build-run.md#passthrough-router-export-build-run--export-build-run.pipeline) |

## Step 2: Topic Ingest

| Studio message | Fix | Control |
| --- | --- | --- |
| consumer_group is required. | Enter synthetic.orders.group for this illustration. | [Consumer Group](kafka-integration-kafka-topic-ingest.md#kafka-integration-kafka-topic-ingest--kafka-topic-ingest.consumer-group) |
| concurrency must be between 1 and 10. | Use 1 for the illustrative route. | [Concurrency](kafka-integration-kafka-topic-ingest.md#kafka-integration-kafka-topic-ingest--kafka-topic-ingest.concurrency) |
| Each topic pair requires route_name, upstream_topic, and downstream_topic. | Fill in a route name and both topic names. | [Route Name](kafka-integration-kafka-topic-ingest.md#kafka-integration-kafka-topic-ingest--kafka-topic-ingest.route-name) |

## Step 3: Route Model

| Studio message | Fix | Control |
| --- | --- | --- |
| Complete topic ingest first. | Save a named topic pair in Step 2 and return to Route Model. | [Save & Continue →](kafka-integration-kafka-route-model.md#kafka-integration-kafka-route-model--kafka-route-model.save) |

## Kafka Integration — Step 3: Transform Mappings

| Studio message | Fix | Control |
| --- | --- | --- |
| Unable to save transform mappings. | Reopen the saved route in Step 3. Check each request mapping against the input and output schema before retrying. | [Save & Continue →](kafka-integration-kafka-transform-mappings.md#kafka-integration-kafka-transform-mappings--kafka-transform-mappings.save) |
