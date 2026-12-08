# One local journey: author, run, change and regenerate

Use the maintained [synthetic Account sample](sample-packs/fs-account-servicing/README.md)
with Studio in **local single-user mode** and Knowledge Assist **off**. This
walkthrough needs only Studio and Engine, each in its own virtual environment.
Studio authors manifest **2.0** and invokes Engine. Saved Studio project **1.4**
is a separate contract. Use synthetic or approved content only. Studio can retain
unsanitized uploads in project state and exports.

## Reference and prerequisites

Use Studio v5.0.1 with Engine v5.0.0. Once the Studio tag is available,
clone the two repositories side by side from your checkouts directory:

```sh
git clone --branch v5.0.1 --depth 1 https://github.com/edgeforge-suite/EdgeForgeStudio.git
git clone --branch v5.0.0 --depth 1 https://github.com/edgeforge-suite/EdgeForge.git
```

Use Python 3.11, JDK 17 and Maven 3.9+, with access to PyPI and Maven
repositories for dependencies. Select `springboot-legacy-compatible` explicitly
in Step 1 to use in-memory H2. The maintained sample defaults to an enterprise
PostgreSQL profile. Use a fresh `.venv` in each checkout. In the Studio checkout:

```sh
python3.11 -m venv --copies .venv
.venv/bin/python -m pip install -c constraints.txt pip setuptools wheel
.venv/bin/python scripts/verify-packaging-toolchain.py
.venv/bin/python -m pip install -r requirements.txt -c constraints.txt
.venv/bin/python -m pip check
```

In the sibling Engine checkout, follow its constrained setup:

```sh
python3.11 -m venv --copies .venv
.venv/bin/python -m pip install -c requirements-lock.txt -r requirements.txt
.venv/bin/python -m pip check
```

Check `java -version` and `mvn --version`: **both must use Java 17**. Set
`JAVA_HOME` and `PATH` to the same installed JDK if they disagree.

## Start and open

From Studio, start an isolated loopback-only server:

```sh
export EDGEFORGE_STUDIO_STATE_DIR="$(mktemp -d)/studio-state"
export EDGEFORGE_STUDIO_SHARED_MODE=false
export EDGEFORGE_STUDIO_REGEN_PREVIEW_ENABLED=true
echo "$EDGEFORGE_STUDIO_STATE_DIR"
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8080
```

The regeneration flag is preview/opt-in; this exercise does not change defaults.
Open `http://127.0.0.1:8080` in one browser session. **Open Project** with
`docs/sample-packs/fs-account-servicing/project/fs-account-servicing.edgeforge-project.json`.
Review Step 1, choose `springboot-legacy-compatible`, and set the Engine path to
your selected Engine checkout. Keep KA off.

For this preview flow, output must be inside the session workspace. In a second
terminal, set `EDGEFORGE_STUDIO_STATE_DIR` to the path printed above; environment
variables are not inherited by a separate terminal. List the newly created
directory under `$EDGEFORGE_STUDIO_STATE_DIR/workspaces`. With this fresh state and one browser session
there is one. Set Step 1 **Output Path** to that directory plus `/output`.
Do not point at another session or a source repository. Save Step 1.

Review Steps 2-7: `Account`, selected `createAccount`, explicit request/response
mappings, the staging handoff, end-of-day file contract and allowed-status rule.
Keep only `createAccount` selected in Step 3 for this exercise. Do not interpret
the sample's unselected list/filter or computed-read descriptions as tested
behavior. The existing A11y-01 [spoken-save limitation](studio-ux-refresh/pr24a-a11y-walkthrough.md#a11y-01-v5-deferral-evidence)
remains open; this journey supplies no native accessibility observation.

## Generate, build and exercise

In Step 8 choose **Export**, **Validate**, **Generate**, **Build**, then **Run**.
Wait for the running URL. Use its loopback port below, not Studio's port:

```sh
curl -i -H 'Content-Type: application/json' -d '{"accountId":"ACCT-S8-001","customerId":"CUST-INPUT","status":"OPEN","balance":1250.0,"currencyCode":"USD","openedAt":"2026-01-15"}' http://127.0.0.1:APP_PORT/accounts
curl -i http://127.0.0.1:APP_PORT/accounts/ACCT-S8-001
curl -i http://127.0.0.1:APP_PORT/accounts/ACCT-MISSING
```

Expect **201** with the supplied synthetic fields, **200** with the persisted
values, and **404** for the missing ID. A health response alone is not success.
Stop the app using Step 8 **Stop**.

## Add developer-owned behavior

The preview flow captures a **managed copy**. **Save Project** downloads a
JSON file. Open that downloaded file and read its
`last_generated_package_ref`; resolve this relative to the session workspace found above.
Call that directory `MANAGED_APP`. Do not edit baseline hashes or manifests.
Studio's Step 8 Build & Run still targets the original `output/.../generated-app`,
not the managed copy used by preview/apply. The remaining build/run steps below
therefore deliberately use Maven/Java in `MANAGED_APP`; do not mistake a rebuild
of the original output for post-regeneration proof.

In `MANAGED_APP/src/main/java/com/appbuilder/account_servicing/service/AccountService.java`,
which is marked `EdgeForge-ownership: developer`, replace only the body of
`beforeCreate(Account account)` with:

```java
account.setCustomerId("CUST-S8-HOOK");
```

This synthetic witness demonstrates the declared service hook, not a suggested
customer-ID policy. Do **not** edit `AccountServiceBase` or another generated-owned
file. Keep the entire developer file's bytes/hash for comparison after apply.

In `MANAGED_APP`, run `mvn -B -ntp clean verify`. Confirm Surefire reports show
tests executed, with zero failures/errors/skips. Studio's Build button uses
`-DskipTests`, so it does not establish this proof. Start the built application
with `java -jar target/account-servicing-0.0.1-SNAPSHOT.jar --server.address=127.0.0.1 --server.port=18090`.
Repeat create/read: `customerId` must now be `CUST-S8-HOOK`. Stop this Java process
before preview/apply. H2 is in memory, so every process starts with a fresh database.

## Author one additive change

1. Copy the sample's `contracts/account-api-spec.json` outside the repository.
   Add `nickname` to `components.schemas.Account.properties` with
   `{"type":"string","maxLength":40,"default":"UNNAMED"}`. Keep all other contracts.
2. Upload that copy in Step 2. In Step 3 select `Account` and `createAccount` again.
3. Add `"nickname":"SYNTHETIC-NICKNAME"` to the create request and response samples.
   Save both. Add `nickname` to `Account.nickname` in **both** mapping directions
   and save mappings.
4. In Step 6 add a **Default** rule for `nickname`, value `UNNAMED`, preserving
   the existing rules. Save the rule set. The historical reference Engine emitted a **nullable**
   `nickname VARCHAR(255) DEFAULT 'UNNAMED'` column and a Java field initializer.
   Keep the explicit default: the journey below verifies that a client omitting
   the new field receives and persists `UNNAMED`. Do not infer a non-null constraint
   or enforcement of the OpenAPI length from this migration.
5. Export again in Step 8, then open **Regeneration preview**. Review the additive
   `Account.nickname` change and migration. If anything is unsafe/destructive,
   **stop**; do not edit approved hashes or remove a blocker to force success.
6. Approve/apply the displayed fresh plan. If files changed after preview, refresh
   and review again: stale approval is deliberately refused.

## Verify preservation and changed behavior

Save Project again and open the newly downloaded JSON file:
apply refreshes `last_generated_package_ref` to a new managed directory. Resolve
it against the same session workspace to find the **new** `MANAGED_APP`, not the removed previous path.
Verify `AccountService.java` is byte-identical to your customized file, generated
`AccountServiceBase.java` changed, and a new additive migration adds `nickname`
with default `UNNAMED`. This is preservation of the documented seam, **not** a
promise to retain arbitrary generated-file edits.

Run `mvn -B -ntp clean verify` again in the new directory; require executed tests
and zero failures/errors/skips. Start its JAR on loopback and repeat create/read,
adding `"nickname":"SYNTHETIC-NICKNAME"` to the request. Both responses must
retain `customerId: CUST-S8-HOOK` **and** return the new nickname. Also create a
second account with ID `ACCT-S8-DEFAULT`, omitting `nickname` entirely. Expect
201, then read it by that ID and expect 200; both responses must contain
`nickname: UNNAMED` and `customerId: CUST-S8-HOOK`. This proves the default for
clients that omit the field, not explicit-null behavior. Stop the app.
This exercises create and read-by-ID, not filtered lists, computed reads, EOD
delivery, authorization policies or persistent-database upgrade continuity.

## Repeatable proof and cleanup

The [October 9, 2026 S8 receipt](test-results/newcomer-journey-2026-10-09.md) and
`scripts/newcomer_journey.py` describe a historical macOS/ARM64 run with in-memory
H2, its recorded Studio source and fixed Engine
`64f51d0bac92b4c70f26c8f5f067888717df7b14`. The original source pair is
available to authorized private-archive readers.
The helper enforces that Engine pin and records the Studio SHA it actually runs.
It supplies historical HTTP evidence. Run it from the recorded Studio checkout
with its own installed environment and JDK 17:

```sh
.venv/bin/python scripts/newcomer_journey.py \
  --engine-repo /path/to/pinned/EdgeForge \
  --work-dir /tmp/studio-newcomer-proof-UNIQUE
```

The output directory must not exist. The runner starts its own loopback Studio
server, uses real HTTP routes without injected sessions, invokes the real Engine,
and performs the explicit developer-file and terminal steps above. It also
confirms an actual stale plan is refused after a temporary developer-file edit.
It uses fresh state and a separate Maven cache. It does **not** observe a browser.
`receipt.json` records actual source pins, environment, requests/responses,
executed test counts and preservation hashes. Missing prerequisites, skipped
tests or an incomplete journey do not produce a pass. Raw logs and HTML may
contain local paths/session tokens: retain them locally, not in a public issue.

Troubleshooting: check the applicable Engine `.venv`, Java/Maven agreement, the selected
profile, output-under-workspace and the latest managed reference. A refused plan
is a safety result, not success. Preserve its diagnostics; do not bypass it.
Flyway may warn that this H2 minor is newer than its verified range; retain the
warning rather than interpreting passing tests as universal compatibility.

The runner stops its child apps and Studio server on completion/failure. For a
manual run, stop both Java and Studio. Remove only your own temporary proof/state
directories when no process uses them. Do not remove the source checkouts or
another session's data. The [published Studio v5.0.0 Release](https://github.com/edgeforge-suite/EdgeForgeStudio/releases/tag/v5.0.0)
links to the accepted Account walkthrough outcome and its evidence-reuse limits.
