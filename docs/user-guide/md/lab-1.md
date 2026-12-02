# Run the Account sample

[Guide home](../README.md) · [Tested setups](versions.md)

Get a generated app running on your machine, then create and read an account through it.

**Followed from this guide.** Independent review run (Claude QA) on Ubuntu 24.04.5 LTS, 1 Dec 2026. EdgeForge maintainers on macOS 26.7.1, 1 Dec 2026. The same flow also passed in the maintainers’ scripted runs on macOS 26.7.1 and Debian 12 in Docker. [How this lab was tested](versions.md)

## Before you start

- Python 3.11, JDK 17 and Maven 3.9 or later.
- macOS or Linux. Windows, including WSL, is not yet tested.
- Access to the tagged Studio and Engine repositories and their Python and Maven dependencies.
- Two terminals and one browser session. The in-memory H2 profile needs no separate database service.
- Paste each command box whole. A box marked **stops at the first failure** runs as one command, so a failed line can't leave the rest running in the wrong folder.

## Setup

In the commands below, substitute your own values for the double-braced names. Use the interactive guide to fill and quote these for you.

| Name | Meaning | Default |
| --- | --- | --- |
| PLATFORM | Your platform. Changes the platform-specific fixes. Commands are the same on both. | mac |
| WORKDIR | Folder for your checkouts. Use the suggested folder, a full path, or a path starting with ~/. | $HOME/edgeforge |
| STUDIO_PORT | Studio port. Where Studio listens on this machine only. Change it if 8080 is taken. | 8080 |
| STATE_DIR | Studio state folder. Printed in step 5. Copy it exactly. The guide builds commands from it, never a delete command. | Set this value |
| APP_PORT | App port. Shown by Studio in step 9. This is the generated app's port, not Studio's. | Set this value |
| WORKSPACE_NAME | Session folder name. Paste the single folder name printed by ls in step 7. | Set this value |

- ENGINE_DIR = your checkouts folder/EdgeForge
- STUDIO_DIR = your checkouts folder/EdgeForgeStudio
- SAMPLE_PROJECT = your Studio checkout/docs/sample-packs/fs-account-servicing/project/fs-account-servicing.edgeforge-project.json
- OUTPUT_DIR = your Studio state folder/workspaces/your session folder name/output

A checkpoint records your own observation.

<a id="step-1"></a>

## 1. Check your tools

Run these three checks. Java and Maven must both use JDK 17.

**Any terminal**

```sh
python3.11 --version
java -version
mvn --version
```

**You should see** Three version checks succeed. Sample lines from macOS are `Python 3.11.15`, `openjdk version "17.0.18"` and `Apache Maven 3.9.12`. Maven also reports Java 17.

**If not**

- Maven names a different Java than `java -version` — mac: Point both at the same JDK 17: run `export JAVA_HOME="$(/usr/libexec/java_home -v 17)"` and `export PATH="$JAVA_HOME/bin:$PATH"`, then repeat the checks. · linux: Set `JAVA_HOME` to your JDK 17 folder (often under `/usr/lib/jvm`), run `export PATH="$JAVA_HOME/bin:$PATH"`, then repeat the checks.

- `python3.11: command not found` — Install Python 3.11, open a new terminal and repeat the checks.

- An older Java or Maven — Install JDK 17 and Maven 3.9 or later. Lab 1 uses the Java 17 profile.

[docs/newcomer-journey.md:41](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L41)

<a id="step-2"></a>

## 2. Check your access

Steps 4 and 9 download packages: Python packages from PyPI, and Java libraries through Maven, by default from Maven Central. These two requests check only that this machine can reach those two sites. They download no packages, so they can't show that every download will work; steps 4 and 9 show that.

**Any terminal**

```sh
curl -sSI -o /dev/null -w 'PyPI: HTTP %{http_code}\n' --max-time 20 https://pypi.org/simple/pip/
curl -sSI -o /dev/null -w 'Maven Central: HTTP %{http_code}\n' --max-time 20 https://repo.maven.apache.org/maven2/
```

**You should see** Two lines: `PyPI: HTTP 200` and `Maven Central: HTTP 200`. That means both sites answered, nothing more.

**If not**

- `HTTP 000` after a `curl:` error, such as `Could not resolve host` or `timed out` — The request didn't get through: no network connection, a name lookup problem, or a proxy or firewall in the way. Check your connection, then ask your network team, or set up pip and Maven for your organization's proxy or mirror.

- `HTTP 403` or `HTTP 407` — A proxy refused the request or wants you to sign in. Set up pip and Maven for your organization's proxy or mirror, or ask your network team.

[docs/newcomer-journey.md:20](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L20)

<a id="step-3"></a>

## 3. Get the Engine and Studio at v5.0.0

The commands create the checkouts folder if needed and clone both projects at the `v5.0.0` tag. Keep the default folder or edit it under **Your values**. Check both tags afterward.

**Any terminal**

```sh
mkdir -p {{WORKDIR}} &&
cd {{WORKDIR}} &&
git clone --branch v5.0.0 --depth 1 https://github.com/edgeforge-suite/EdgeForgeStudio.git &&
git clone --branch v5.0.0 --depth 1 https://github.com/edgeforge-suite/EdgeForge.git
```

**Check the tags**

```sh
git -C {{ENGINE_DIR}} describe --tags --exact-match
git -C {{STUDIO_DIR}} describe --tags --exact-match
```

**You should see** The two checks each print `v5.0.0`. Git may say you are in a "detached HEAD" state; that is expected for a tag.

**If not**

- `Repository not found`, or a password prompt — Check the organization and repository spelling in the clone command, then check GitHub access from your terminal.

- Something other than `v5.0.0` — Wrong tag or branch. From your checkouts folder, run `git -C EdgeForge checkout v5.0.0` (or `EdgeForgeStudio`), then check again.

- `destination path ... already exists` — A checkout is already there, and the box stopped at that line. Use it if it is clean and at `v5.0.0`; if only one of the two was there, run the other `git clone` line on its own from your checkouts folder. Or choose another folder in Setup.

- `mkdir` or `cd` fails — The box stopped before cloning anything. In Setup, use a full path to a folder you can write to.

[docs/newcomer-journey.md:16](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L16)

<a id="step-4"></a>

## 4. Set up each checkout in its own environment

Each checkout gets its own `.venv`. In each box, the line after `cd` creates `.venv` only if it is absent, so running the box again reuses the environment this lab made.

Don't reuse an environment from other work. If a checkout already had a `.venv` before this lab, see If not first.

**Studio**

```sh
cd {{STUDIO_DIR}} &&
{ test -d .venv || python3.11 -m venv --copies .venv; } &&
.venv/bin/python -m pip install -c constraints.txt pip setuptools wheel &&
.venv/bin/python scripts/verify-packaging-toolchain.py &&
.venv/bin/python -m pip install -r requirements.txt -c constraints.txt &&
.venv/bin/python -m pip check
```

**Engine**

```sh
cd {{ENGINE_DIR}} &&
{ test -d .venv || python3.11 -m venv --copies .venv; } &&
.venv/bin/python -m pip install -c requirements-lock.txt -r requirements.txt &&
.venv/bin/python -m pip check
```

**You should see** Each `pip check` ends with `No broken requirements found.`

**If not**

- `cd` reports `no such file or directory` — The box stopped before creating anything. Check the checkouts folder in Setup, and that step 3 finished.

- A `.venv` was there before this lab, or an earlier attempt left a broken one (`.venv/bin/python: No such file or directory`) — This lab needs a new environment of its own. Choose a new checkouts folder in Setup and repeat from step 3.

- `pip install` fails while downloading (a timeout, `403` or `407`) — pip can't download from PyPI. Step 2 only checked that PyPI answers. Set pip up for your organization's proxy or mirror, or ask your network team.

- `pip check` lists conflicts — The environment mixes packages. Make sure every command used that checkout's own `.venv/bin/python`. If conflicts remain, choose a new checkouts folder in Setup and repeat from step 3.

- `python3.11 -m venv` fails — mac: Reinstall Python 3.11 from a full installer, then repeat this step. · linux: Install the venv module for Python 3.11 (on Debian and Ubuntu, the `python3.11-venv` package), then repeat this step.

[docs/newcomer-journey.md:26](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L26)

<a id="step-5"></a>

## 5. Start Studio

Start Studio in local mode, on this machine only, with its own new temporary state folder. Leave this terminal running.

The box also keeps the temporary folder's path in `EF_LAB1_TMP` for step 11. The regeneration setting is for Labs 3 and 4. It changes no defaults.

**Terminal 1 (keep it open)**

```sh
cd {{STUDIO_DIR}} &&
EF_LAB1_TMP="$(mktemp -d)" &&
export EDGEFORGE_STUDIO_STATE_DIR="$EF_LAB1_TMP/studio-state" &&
export EDGEFORGE_STUDIO_SHARED_MODE=false &&
export EDGEFORGE_STUDIO_REGEN_PREVIEW_ENABLED=true &&
echo "$EDGEFORGE_STUDIO_STATE_DIR" &&
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port {{STUDIO_PORT}}
```

Keep the folder path printed before Studio starts. Use it for STATE_DIR in steps 7 and 11.

Inside a Linux Docker container, use a fresh writable state folder under the configured Docker output root. With the default root, create the temporary directory with `mktemp -d /workspace/data/GeneratedApps/guide-XXXXXX` before adding `/studio-state`. Keep the Step 1 Output Path inside the resulting session workspace.

**You should see** Terminal 1 prints the state folder, then `Uvicorn running on http://127.0.0.1:8080 (use your selected Studio port)`. Leave this terminal open.

**If not**

- `Address already in use` — Another program uses your Studio port (8080 unless you changed it). Pick another Studio port in Setup, then run this step again.

- `no such file or directory: .venv/bin/uvicorn` — Studio's environment was not created. Go back to step 4.

- `cd` reports `no such file or directory` — The box stopped before starting anything. Check the checkouts folder in Setup, and that step 3 finished.

[docs/newcomer-journey.md:49](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L49)

<a id="step-6"></a>

## 6. Open the sample project

Open http://127.0.0.1:8080 (use your selected Studio port) in one browser window. Choose **Open Project** and pick this file:

In the file dialog, press ⌘⇧G (macOS) or type the path (Linux), then paste.

**Look for this**

1. **Open Project** — Choose Open Project and select the Account project file.

[Full screenshot 1](../assets/screens/shared-shell-workspace-1.webp)

**File to open**

```text
{{SAMPLE_PROJECT}}
```

**You should see** Studio's Step 1 shows the app name `Synthetic Account Servicing`.

**If not**

- Studio does not open — Check that terminal 1 is still running and that the address uses your Studio port (8080 unless you changed it).

- A different app name — Another file was chosen. Open the file named above.

[Studio workspace](shared-shell.md) · [docs/newcomer-journey.md:57](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L57)

<a id="step-7"></a>

## 7. Set the project paths

In Studio, set Target Profile, EdgeForge Local Repo Path and Output Path. Keep Knowledge Assist off.

**Look for this**

Paths in screenshots come from our capture. Use the values shown in this step.

1. **Target Profile** — Choose **Spring Boot Legacy Compatible (Java 17 + H2)** (`springboot-legacy-compatible`).
2. **EdgeForge Local Repo Path** — Paste the path to your Engine checkout.
3. **Output Path** — Paste the Output Path calculated below, then choose Save & Continue.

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

Use the one folder name printed by ls for WORKSPACE_NAME. Your full Output Path is STATE_DIR/workspaces/WORKSPACE_NAME/output.

Choose **Save & Continue** in Studio.

**You should see** Step 1 saves without an error.

**If not**

- The Java 21 / PostgreSQL profile is still selected — The sample's default is Java 21 with PostgreSQL. Choose `springboot-legacy-compatible`.

- The output path is rejected — It must be inside this session's workspace folder: `your Studio state folder/workspaces/<listed folder>/output`.

- `ls` says `No such file or directory` — Check the folder entered in step 5 against the path printed in terminal 1.

[Step 1: Project Kickoff](crud-project-setup.md) · [docs/newcomer-journey.md:62](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L62)

<a id="step-8"></a>

## 8. Review Steps 2–7

Look through Studio's Steps 2–7: the `Account` entity, the `createAccount` operation, explicit request and response mappings, the staging handoff, the end-of-day file contract and the allowed-status rule.

In Step 3, keep only `createAccount` selected. If you change the selection, choose **Save Selection** before leaving.

**Look for this**

1. **createAccount · operation selection** — Keep only createAccount selected.
2. **Save Selection →** — Save Selection if you changed the selected operations.

[Full screenshot 1](../assets/screens/crud-entity-model-scope-2.webp)

**You should see** Each step shows what is listed above, and Step 3 has only `createAccount` selected.

**If not**

- Other operations are selected in Step 3 — Clear them. This lab covers `createAccount` only; the sample's other descriptions are not tested behaviour.

[Step 2: Upstream Contract](crud-upstream-ingest.md) · [docs/newcomer-journey.md:69](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L69)

<a id="step-9"></a>

## 9. Generate, build and run

Complete the five actions in order. Studio’s Build skips the generated tests.

**Look for this**

1. **Write to Disk** — Write the package to disk.
2. **Validate Package** — Validate the exported package.
3. **Generate App** — Generate the application with the Engine.
4. **Build** — Build the generated application.
5. **Run** — Choose Run and wait for the Local app base URL.

[Full screenshot 1](../assets/screens/crud-export-build-run-package-1.webp) · [Full screenshot 2](../assets/screens/crud-export-build-run-package-2.webp) · [Full screenshot 3](../assets/screens/crud-export-build-run-built-1.webp)

Read APP_PORT from the Local app base URL and use it in steps 10 and 11.

**You should see** Studio displays the Local app base URL. You will use its port to call the generated app.

**If not**

- Generate can't find the Engine — Check the Engine path in Studio's Step 1. It should be `your Engine checkout`.

- Build fails while downloading — Maven can't download what the build needs. Step 2 only checked that Maven Central answers. Set Maven up for your organization's proxy or mirror, or ask your network team.

- Build fails with a Java version error — Java and Maven must both use JDK 17, and the profile must be `springboot-legacy-compatible`. See steps 1 and 7.

- Docker Studio exports must stay under /workspace/data/GeneratedApps. — Restart with fresh state under the configured Docker output root as described in the Start Studio step. Open the saved project and choose the output folder inside that session workspace.

[Step 8: Export Package & Run Generated App](crud-export-build-run.md) · [docs/newcomer-journey.md:78](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L78)

<a id="step-10"></a>

## 10. Call the app

Create an account, read it back, then read one that doesn't exist. Use the app's port.

**Terminal 2**

```sh
curl -i -H 'Content-Type: application/json' -d '{"accountId":"ACCT-S8-001","customerId":"CUST-INPUT","status":"OPEN","balance":1250.0,"currencyCode":"USD","openedAt":"2026-01-15"}' http://127.0.0.1:{{APP_PORT}}/accounts
curl -i http://127.0.0.1:{{APP_PORT}}/accounts/ACCT-S8-001
curl -i http://127.0.0.1:{{APP_PORT}}/accounts/ACCT-MISSING
```

**You should see** Look for `HTTP/1.1 201` on create, `HTTP/1.1 200` on read, and `HTTP/1.1 404` for the missing account. The create response showed a balance of `1250.0`; the stored record showed `1250.0000` on read.

**If not**

- `Connection refused` — Nothing listens on your generated app’s port. Check the address in Studio's Step 8 and the App port in Setup.

- Every request gets an HTML page or 404 — You may be calling Studio (your Studio port (8080 unless you changed it)). Use the app's port from step 9.

[docs/newcomer-journey.md:82](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L82)

<a id="step-11"></a>

## 11. Clean up

Choose **Stop** in Studio’s Step 8. After the app stops, press Ctrl+C in terminal 1 to stop Studio. Check both loopback ports and list your temporary folder.

**Look for this**

1. **Stop** — Stop the generated app before closing Studio.

[Full screenshot 1](../assets/screens/crud-export-build-run-running-1.webp)

**Any terminal**

```sh
curl -sS -o /dev/null http://127.0.0.1:{{APP_PORT}}/
curl -sS -o /dev/null http://127.0.0.1:{{STUDIO_PORT}}/
```

Next, find the temporary folder that step 5 made. This box only looks; it removes nothing.

**Terminal 1, after Studio stops**

```sh
echo "${EF_LAB1_TMP:?is not set in this terminal, use terminal 1}" &&
ls -la -- "$EF_LAB1_TMP"
```

If you closed terminal 1, look at the folder above the Studio state folder from Setup instead. This also only looks.

**Only if terminal 1 was closed**

```sh
ls -la -- {{STATE_DIR}}/..
```

Keep the listed folder and your two checkouts for inspection. This is the end of Lab 1.

**You should see** Both `curl` lines report `Failed to connect`, so nothing from this lab still answers, and the listing shows only `studio-state`. Your checkouts are kept.

**If not**

- A `curl` line prints nothing: something still answers on that port — mac: For Studio's port, press Ctrl+C in terminal 1. For the app's port, use **Stop** in Studio's Step 8; if Studio is already stopped, quit the app's Java process in Activity Monitor. Remove nothing until both lines fail to connect. · linux: For Studio's port, press Ctrl+C in terminal 1. For the app's port, use **Stop** in Studio's Step 8; if Studio is already stopped, end the app's Java process in your system monitor. Remove nothing until both lines fail to connect.

- `EF_LAB1_TMP: is not set in this terminal` — Nothing was listed or removed. Use terminal 1. If you closed it, use the last box, which looks at the Setup state folder instead.

- The name doesn't start with `tmp.`, the listing shows more than `studio-state`, or you aren't sure — Remove nothing. This isn't only the folder step 5 made, or the Setup value doesn't match it. Leaving it in place is safe.

[Step 8: Export Package & Run Generated App](crud-export-build-run.md) · [docs/newcomer-journey.md:89](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/docs/newcomer-journey.md#L89)

## What you learned

You opened a saved Studio project, used the Engine to generate an H2 application, and checked it with create and read requests.
