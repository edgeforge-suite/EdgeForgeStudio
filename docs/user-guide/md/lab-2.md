# Build the Account project yourself

[Guide home](../README.md) · [Tested setups](versions.md)

Author a CRUD project from the Account contract files and compare its generated behavior with the saved sample.

**Followed from this guide.** EdgeForge maintainers on macOS 26.7.1, 1 Dec 2026. The same flow also passed in the maintainers’ scripted runs on macOS 26.7.1 and Debian 12 in Docker. [How this lab was tested](versions.md)

## Before you start

- Complete Lab 1 through setup. Start a fresh local Studio state folder as in Lab 1 step 5. Use the same tagged checkouts, JDK 17 and Maven.
- Use synthetic or approved content only. Studio retains the uploaded contract and pasted bodies in project state and exports.

## Setup

In the commands below, substitute your own values for the double-braced names. Use the interactive guide to fill and quote these for you.

| Name | Meaning | Default |
| --- | --- | --- |
| PLATFORM | Your platform. Changes the platform-specific fixes. Commands are the same on both. | mac |
| WORKDIR | Folder for your checkouts. Use the checkouts folder prepared in Lab 1. | $HOME/edgeforge |
| STUDIO_PORT | Studio port. Where Studio listens on this machine only. Change it if 8080 is taken. | 8080 |
| STATE_DIR | Studio state folder. Use the new state folder printed when starting the fresh Studio instance. | Set this value |
| APP_PORT | App port. Read the generated app port in Step 8. | Set this value |
| WORKSPACE_NAME | Session folder name. Paste the session folder listed in Lab 2 step 1. | Set this value |

- ENGINE_DIR = your checkouts folder/EdgeForge
- STUDIO_DIR = your checkouts folder/EdgeForgeStudio
- SAMPLE_PROJECT = your Studio checkout/docs/sample-packs/fs-account-servicing/project/fs-account-servicing.edgeforge-project.json
- ACCOUNT_PACK = your Studio checkout/docs/sample-packs/fs-account-servicing
- OUTPUT_DIR = your Studio state folder/workspaces/your session folder name/output

A checkpoint records your own observation.

<a id="step-1"></a>

## 1. Set up a fresh CRUD project

Start a fresh Studio session with the command in [Lab 1 Step 5](lab-1.md#step-5). Use its loopback address and leave Open Project alone.

Choose **CRUD**, enter **Synthetic Account Servicing** and bounded context `account-servicing`. Choose `springboot-legacy-compatible` and leave Knowledge Assist off. Use `your Engine checkout` as the Engine path.

Paste the new state folder below. In Terminal 2, list the session folder and paste its name. Copy the calculated Output Path into Studio, then choose **Save & Continue**.

**Look for this**

1. **Target Profile** — Choose Spring Boot Legacy Compatible (Java 17 + H2).
2. **Output Path** — Use the calculated Output Path for this new session.

[Full screenshot 1](../assets/screens/crud-project-setup-settings-1.webp)

**Engine path for Step 1**

```text
{{ENGINE_DIR}}
```

Open a second terminal. List the workspace that Studio created when you opened the project.

**Terminal 2**

```sh
export EDGEFORGE_STUDIO_STATE_DIR={{STATE_DIR}} &&
ls "$EDGEFORGE_STUDIO_STATE_DIR/workspaces"
```

**Output Path for Step 1**

```text
{{OUTPUT_DIR}}
```

**You should see** Step 2 opens with a new upstream contract form.

**If not**

- The header names an existing project — Use the isolated Studio instance with fresh state and the intended port.

[Step 1: Project Kickoff](crud-project-setup.md) · [docs/newcomer-journey.md:62](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L62)

<a id="step-2"></a>

## 2. Upload the Account contract

Choose **Upload Spec File**. Select the file below, then **Upload & Classify**. Read Classification Results and continue to Entity Model.

In the file dialog, press ⌘⇧G (macOS) or type the path (Linux), then paste.

**Look for this**

1. **OpenAPI JSON or YAML file** — Select the Account OpenAPI file from your checkout.
2. **Upload & Classify** — Upload the file and inspect the classified Account schema.

[Full screenshot 1](../assets/screens/crud-upstream-ingest-before-1.webp)

**OpenAPI file**

```text
{{ACCOUNT_PACK}}/contracts/account-api-spec.json
```

**You should see** The schema table includes Account. Step 3 lists three operations.

**If not**

- Select a file first. — Use the file chooser before clicking Upload & Classify.

[Step 2: Upstream Contract](crud-upstream-ingest.md) · [app/templates/step2_upstream.html:74](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step2_upstream.html#L74)

<a id="step-3"></a>

## 3. Save the selection, then reopen Entity Model

Keep **Account**. Select only `createAccount` and assign it to `Account`. Choose **Save Selection**. Reopen Entity Model from the step rail so the saved entity appears in Identity Role Lens.

Choose `accountId` under **Persistence identity**, then **Save Role Decisions**. Expand `createAccount` under Phase 2. Paste the contents of `your Account sample pack/samples/sample-createaccount-request.json` in Request JSON and the corresponding `sample-createaccount-response.json` in Response JSON.

Expand **Field Mappings**. For request and response, verify `accountId`, `customerId`, `status`, `balance`, `currencyCode`, and `openedAt` each point to `Account.<field>`. Save & Continue to Step 4.

**Look for this**

1. **Save Selection →** — Save Account and createAccount first. Reopen Entity Model from the rail.
2. **Persistence identity** — Select accountId, then save the role decisions.

[Full screenshot 1](../assets/screens/crud-entity-model-scope-2.webp) · [Full screenshot 2](../assets/screens/crud-entity-model-scope-1.webp)

**You should see** The interface is named `account-servicing-account-api`. Six request mappings and six response mappings are saved.

**If not**

- The persistence identity picker is missing — Save the entity and operation selection first, then reopen Step 3.

[Step 3: Entity Model](crud-entity-model.md) · [app/templates/step3_entities.html:310](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L310)

<a id="step-4"></a>

## 4. Author the staging handoff

Choose **+ Add Data Handoff**. Set name `account-staging-table`, version `1.0`, entity `Account` and table `account_staging`. Keep type `staging-table`.

Open **Manual DDL override (advanced)** and paste the entire contents of `your Account sample pack/contracts/account-staging-table.sql`. Preserve the `staging_row_id` primary key.

Add three mappings: `Account.accountId → account_id`, `Account.customerId → customer_id`, and `Account.balance → balance`. Choose **Save New & Continue**.

**Look for this**

1. **Table Name** — Enter account_staging as the staging table name.
2. **Manual DDL override · expand editor** — Expand the override and paste the reviewed staging SQL.

[Full screenshot 1](../assets/screens/crud-data-handoffs-edit-1.webp) · [Full screenshot 2](../assets/screens/crud-data-handoffs-edit-2.webp)

**You should see** The effective SQL contains the primary key and the handoff has three mappings.

**If not**

- The primary key is missing from the preview — Paste the complete reviewed SQL into the manual override. Regenerating from columns discards that override.

[Step 4: Data Handoffs](crud-data-handoffs.md) · [app/templates/step4_handoffs.html:247](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L247)

<a id="step-5"></a>

## 5. Author the end-of-day file

Choose **+ Add Downstream Interface**. Set interface name `account-eod`, version `1.0`, type **Fixed-width file**, and canonical entity `Account`.

Use **+ Add Field** five times. Enter field name, start and length in this order: `account_id 1 12`, `customer_id 13 12`, `status 25 10`, `balance 35 15`, `opened_at 50 8`.

Add five canonical-to-contract mappings: `Account.accountId → account_id`, `Account.customerId → customer_id`, `Account.status → status`, `Account.balance → balance`, `Account.openedAt → opened_at`. Choose **Save New & Continue**.

**Look for this**

1. **Type** — Choose Fixed-width file for account-eod.
2. **Field Name** — Enter each field name alongside its start and length.

[Full screenshot 1](../assets/screens/crud-downstream-interfaces-edit-1.webp) · [Full screenshot 2](../assets/screens/crud-downstream-interfaces-edit-2.webp)

**You should see** The saved downstream layout contains five fields and five mappings.

**If not**

- A field starts in the preceding field — Check the width and the following one-based start. The final field starts at 50.

[Step 5: Downstream Interfaces](crud-downstream-interfaces.md) · [app/templates/step5_downstream.html:427](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step5_downstream.html#L427)

<a id="step-6"></a>

## 6. Keep all six derived rules

Choose **Edit** for Account. Review maximum lengths of 12 for accountId, 12 for customerId and 3 for currencyCode. Status allows OPEN, CLOSED and FROZEN. Balance and openedAt have not-null rules.

Choose **Save rule-set**. Keep these six rules for the runtime comparison.

**Look for this**

1. **Edit** — Open the Account rule set.
2. **Save rule-set** — Save all six contract-derived rules.

[Full screenshot 1](../assets/screens/crud-rules-mappings-board-1.webp) · [Full screenshot 2](../assets/screens/crud-rules-mappings-edit-2.webp)

**You should see** Studio reports Rule-set saved. The fresh project has six rules.

**If not**

- The project has only the allowed-status rule — Check whether you opened the saved sample. A fresh project derives rules when first visiting Step 6.

[Step 6: Rules](crud-rules-mappings.md) · [app/templates/step6_rules.html:1524](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L1524)

<a id="step-7"></a>

## 7. Review the package

Trace Account in the Contract Trace Lens. Open **Toggle Review Drawer** if necessary. Inspect **Completeness**, **Decision History** and **Manifest Diff**. Follow any manual follow-up item to its authoring step.

**Look for this**

1. **Completeness · tab** — Inspect remaining decisions and follow up before export.
2. **Manifest Diff · tab** — Read the package changes for the Account project.

[Full screenshot 1](../assets/screens/crud-review-completeness-1.webp) · [Full screenshot 2](../assets/screens/crud-review-manifest-1.webp)

**You should see** There are no manual follow-up items. The manifest refers to the authored interface, staging table and end-of-day file.

**If not**

- Manual Follow-Up lists unresolved decisions — Return to the indicated screen, save the missing contract or mapping, and review again.

[Step 7: Review Checkpoint](crud-review.md) · [app/templates/step7_review.html:918](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L918)

<a id="step-8"></a>

## 8. Generate, compare and stop

Choose **Write to Disk**, **Validate Package**, **Generate App**, **Build** and **Run**. Paste the Local app base URL below.

Run the three calls below. Compare the exported project against the expected differences below. Choose **Stop**, then stop Studio and list the temporary folder as in Lab 1 step 11.

In the two exported packages, open app-definition.yaml and follow its file references. Compare the Account fields, the selected createAccount operation, the six mappings in each direction, the staging SQL and its three mappings, and the five-field downstream layout and its five mappings. Check the allowed-status rule in both sets. Compare the three HTTP results after running each app.

**Look for this**

1. **Write to Disk** — Write the reviewed package to your session output.
2. **Stop** — After the three calls and package comparison, stop the app.

[Full screenshot 1](../assets/screens/crud-export-build-run-package-1.webp) · [Full screenshot 2](../assets/screens/crud-export-build-run-running-1.webp)

**Terminal 2**

```sh
curl -i -H 'Content-Type: application/json' -d '{"accountId":"ACCT-S8-001","customerId":"CUST-INPUT","status":"OPEN","balance":1250.0,"currencyCode":"USD","openedAt":"2026-01-15"}' http://127.0.0.1:{{APP_PORT}}/accounts
curl -i http://127.0.0.1:{{APP_PORT}}/accounts/ACCT-S8-001
curl -i http://127.0.0.1:{{APP_PORT}}/accounts/ACCT-MISSING
```

**You should see** Create returns **201**, read returns **200** with the same values, and the missing record returns **404**. Studio reports the app stopped.

**If not**

- The create call reaches Studio instead of the generated app — Use the port shown under Local app base URL. H2 starts empty after each restart.

[Step 8: Export Package & Run Generated App](crud-export-build-run.md) · [docs/newcomer-journey.md:82](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L82)

## What you learned

You traced six fields from an OpenAPI contract through identity, mappings, a staging table and an end-of-day file, then exercised the generated app.

## Expected differences from the saved Account sample

| Compare | Fresh project | Saved project | Reason |
| --- | --- | --- | --- |
| Upstream interface | account-servicing-account-api | account-api | Fresh selection derives the name from bounded context and entity. |
| Spec path | upstream/account-api-spec.json | contracts/account-api-spec.json | Studio stores uploaded specs under upstream/. |
| Mapping file | upstream/account-servicing-account-api-mapping.yaml | upstream/account-api-mapping.yaml | The interface name determines the mapping file name. |
| Account rules | Six | One allowed-status rule | Fresh ingest derives rules from the contract. Opening the sample retains its saved set. |
| Upstream version | Omitted | 1.0 | The fresh selection left the optional interface version unset. |
