# Step 1: Project Kickoff

[Guide home](../README.md)

Choose the project identity, runtime and output location.

## Before you start

Use a fresh local state folder or open your synthetic project.

> **Data handling** Use synthetic or approved content only. Studio does not sanitize uploaded or pasted content. Project state and exported packages can retain the original content.

## Screen tour

Studio main at fb7c49fe9376. Captured with guide anchors at 4ba50f3de87f.

![Account project settings, view 1](../assets/screens/crud-project-setup-settings-1.webp)

## Elements in tour order

<a id="crud-project-setup--project-setup.app-type"></a>

### 1. App Type / Archetype

Required · You fill this

Choose the authoring flow. Changing it resets later wizard state. Each matching row uses this control.

| Property | Details |
| --- | --- |
| Control | choice |
| What to enter | Select the displayed option |
| Example | crud |
| Effect | Sets project identity and runtime configuration for app-definition.yaml. |

[app/templates/step1_project.html:34](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L34)

<a id="crud-project-setup--project-setup.name"></a>

### 2. App Name

Required · You fill this

Give the application a recognizable display name.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | Synthetic Account Servicing |
| Effect | Sets the application display name in app-definition.yaml. |

[app/templates/step1_project.html:56](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L56)

<a id="crud-project-setup--project-setup.context"></a>

### 3. Bounded Context

Required · You fill this

Choose the name used in the package root and output folder.

| Property | Details |
| --- | --- |
| Control | field |
| What to enter | Text |
| Example | account-servicing |
| Effect | Sets bounded_context and the default generated Java package root. |

[app/templates/step1_project.html:61](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L61)

<a id="crud-project-setup--project-setup.runtime-profile"></a>

### 4. Target Profile

Required · You fill this

Use the Java 17 H2 profile to run both Account labs locally.

| Property | Details |
| --- | --- |
| Control | select |
| What to enter | Choose an available option |
| Example | springboot-legacy-compatible |
| Effect | Sets target_profile in app-definition.yaml. |

[app/templates/step1_project.html:67](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L67)

<a id="crud-project-setup--project-setup.output"></a>

### 5. Output Path

Optional in Studio · required in Labs 1 and 2 · You fill this

Use a writable directory for the exported package. With regeneration preview enabled, Studio confines the path to this session’s workspace.

| Property | Details |
| --- | --- |
| Control | field |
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
| Control | field |
| What to enter | Local directory path |
| Example | /tmp/guide-demo/EdgeForge |
| Effect | Used to invoke the Engine. This machine-specific path is not a runtime setting of the generated app. |

[app/templates/step1_project.html:84](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L84)

<a id="crud-project-setup--project-setup.knowledge-assist"></a>

### 7. Knowledge Assist switch (shows “Off”)

Optional · You fill this

The switch shows “Off” in the Account walkthrough.

| Property | Details |
| --- | --- |
| Control | choice |
| What to enter | Select the displayed option |
| Example | Off |
| Effect | Stores the project capability. Off keeps Knowledge Assist out of the authoring workflow. |

[app/templates/step1_project.html:109](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L109)

<a id="crud-project-setup--project-setup.save"></a>

### 8. Save & Continue →

Optional · You fill this

Save the project settings and open the first contract screen.

| Property | Details |
| --- | --- |
| Control | button |
| What to enter | Choose Save & Continue when the project settings are ready. |
| Example | — |
| Effect | Saves Step 1 and opens the first contract screen. |

[app/templates/step1_project.html:193](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L193)

## Done when

Save & Continue opens the upstream contract screen for the chosen app type.

## Common mistakes

- The Account sample opens with an enterprise PostgreSQL profile. Select the Java 17 H2 profile for these labs.

## Related lab steps

- [Lab 2 · step 1](lab-2.md#step-1)
- [Lab 1 · step 7](lab-1.md#step-7)

[Next screen · Step 2: Upstream Contract](crud-upstream-ingest.md)

[app/templates/step1_project.html:34](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step1_project.html#L34)
