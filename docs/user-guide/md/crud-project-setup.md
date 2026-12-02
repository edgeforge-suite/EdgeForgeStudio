# Step 1: Project Kickoff

[Guide home](../README.md)

Choose the project identity, runtime and output location.

## Before you start

Use a fresh local state folder or open your synthetic project.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)

![Account project settings, view 1](../assets/screens/crud-project-setup-settings-1.webp)

## Controls on this screen

<a id="crud-project-setup--project-setup.app-type"></a>

### 1. App Type / Archetype

Required · You fill this

Choose the authoring flow. Changing it resets later wizard state.

Choose the authoring flow. Changing it resets later wizard state. Each matching row uses this control.

| Property | Details |
| --- | --- |
| What to enter | Choose CRUD for Account, Passthrough Router for Claims, or Kafka Integration for topic-based routing. |
| Example | crud |
| Effect | Sets project identity and runtime configuration for app-definition.yaml. |

[app/templates/step1_project.html:34](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L34)

<a id="crud-project-setup--project-setup.name"></a>

### 2. App Name

Required · You fill this

Give the application a recognizable display name.

| Property | Details |
| --- | --- |
| What to enter | Enter the human-readable application name. |
| Example | Synthetic Account Servicing |
| Effect | Sets the application display name in app-definition.yaml. |

[app/templates/step1_project.html:56](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L56)

<a id="crud-project-setup--project-setup.context"></a>

### 3. Bounded Context

Required · You fill this

Choose the name used in the package root and output folder.

| Property | Details |
| --- | --- |
| What to enter | Enter the bounded context used for this application. |
| Example | account-servicing |
| Effect | Sets bounded_context and the default generated Java package root. |

[app/templates/step1_project.html:61](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L61)

<a id="crud-project-setup--project-setup.runtime-profile"></a>

### 4. Target Profile

Required · You fill this

Choose the runtime profile used by the Engine to generate the application.

Use the Java 17 H2 profile to run both Account labs locally.

| Property | Details |
| --- | --- |
| What to enter | Select Spring Boot Legacy Compatible (Java 17 + H2) for both labs. |
| Example | springboot-legacy-compatible |
| Effect | Sets target_profile in app-definition.yaml. |

[app/templates/step1_project.html:67](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L67)

<a id="crud-project-setup--project-setup.output"></a>

### 5. Output Path

Optional in Studio · required in Labs 1 and 2 · You fill this

Set the directory where Studio writes the exported manifest package.

Use a writable directory for the exported package. With regeneration preview enabled, Studio confines the path to this session’s workspace.

| Property | Details |
| --- | --- |
| What to enter | Choose the output folder inside your session workspace. |
| Example | /tmp/guide-demo/workspaces/SESSION/output |
| Effect | Sets the local destination for the package and generated app. |

[app/templates/step1_project.html:77](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L77)

<a id="crud-project-setup--project-setup.engine"></a>

### 6. EdgeForge Local Repo Path

Optional · You fill this

Point Studio at the Engine checkout with its own installed Python environment.

| Property | Details |
| --- | --- |
| What to enter | Local directory path |
| Example | /tmp/guide-demo/EdgeForge |
| Effect | Used to invoke the Engine. This machine-specific path is not a runtime setting of the generated app. |

[app/templates/step1_project.html:84](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L84)

<a id="crud-project-setup--project-setup.knowledge-assist"></a>

### 7. Knowledge Assist switch (shows “Off”)

Optional · You fill this

Enable local Knowledge Assist for this project, or leave it off to author without it.

The switch shows “Off” in the Account walkthrough.

| Property | Details |
| --- | --- |
| Studio label | Off |
| What to enter | Leave the switch showing “Off” for the Account labs. |
| Example | Off |
| Effect | Stores the project capability. Off keeps Knowledge Assist out of the authoring workflow. |

[app/templates/step1_project.html:109](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L109)

<a id="crud-project-setup--project-setup.save"></a>

### 8. Save & Continue →

Action

Save the project settings and open the first contract screen.

| Property | Details |
| --- | --- |
| What to do | Choose Save & Continue when the project settings are ready. |
| Effect | Saves Step 1 and opens the first contract screen. |

[app/templates/step1_project.html:193](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L193)

## Done when

Save & Continue opens the upstream contract screen for the chosen app type.

## Common mistakes

- The Account sample opens with an enterprise PostgreSQL profile. Select the Java 17 H2 profile for these labs.

## Related lab steps

- [Lab 2 · Step 1](lab-2.md#step-1)
- [Lab 1 · Step 7](lab-1.md#step-7)

[Next screen · Step 2: Upstream Contract](crud-upstream-ingest.md)

[app/templates/step1_project.html:34](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L34)
