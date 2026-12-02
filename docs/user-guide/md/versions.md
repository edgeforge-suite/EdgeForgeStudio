# Tested setups

[Guide home](../README.md)

These results come from recorded runs. Running a lab yourself does not change them. Your notes stay in your browser.

- **Followed this guide**: someone worked through the lab’s text on these pages, copying its commands.
- **Scripted from the walkthrough**: the maintainers drove the same flow by script from Studio’s walkthrough, before this guide existed. It shows the flow works, not that the guide’s text does.

## Recorded runs

| Setup | Lab 1 | Lab 2 |
| --- | --- | --- |
| macOS 26.7.1 · Chrome 158.0.8127.89 · EdgeForge maintainers | Passed · 1 Dec 2026 · Scripted from the walkthrough | Passed · 1 Dec 2026 · Scripted from the walkthrough |
| Debian 12 in Docker · EdgeForge maintainers | Passed · 1 Dec 2026 · Scripted from the walkthrough | Passed · 1 Dec 2026 · Scripted from the walkthrough |
| Ubuntu 24.04.5 LTS · Independent review run (Claude QA) | Passed · 1 Dec 2026 · Followed this guide | No run recorded |
| macOS 26.7.1 · Chrome 158.0.8127.107 · EdgeForge maintainers | Passed · 1 Dec 2026 · Followed this guide | Passed · 1 Dec 2026 · Followed this guide |

## Tool versions

| Setup | Recorded tools |
| --- | --- |
| macOS 26.7.1 | Architecture: arm64 · Python: 3.11.15 · JDK: Homebrew OpenJDK 17.0.18+0 · Maven: 3.9.12 · Browser: Chrome 158.0.8127.89 · Profile: springboot-legacy-compatible |
| Debian 12 in Docker | Architecture: x86_64 · Python: 3.11.15 · JDK: Debian OpenJDK 17.0.21.1+2-1-deb12u1 · Maven: 3.9.16 · Browser: Chromium 156.0.8078.114 · Profile: springboot-legacy-compatible |
| Ubuntu 24.04.5 LTS | Architecture: x86_64 · Python: 3.11.18 · JDK: OpenJDK 17.0.21.1 · Maven: 3.9.11 · Browser: Headless Chromium 153 · Profile: springboot-legacy-compatible |
| macOS 26.7.1 | Architecture: arm64 · Python: 3.11.15 · JDK: Homebrew OpenJDK 17.0.18+0 · Maven: 3.9.12 · Browser: Chrome 158.0.8127.107 · Profile: springboot-legacy-compatible |

## Setup-only checks

Lab 1 · Steps 1–5 · Debian 12 in Docker (x86_64) · 1 Dec 2026. Copied the setup commands from the guide, installed both release tags, opened Project Kickoff and confirmed the Studio port closed after shutdown.

## Setup versions and guide revision

Python 3.11.15 · Debian OpenJDK 17.0.21.1+2-1-deb12u1 · Maven 3.9.16 · Guide 892595de0028e0706d4c8641609d7eb3a8bd98f6.

## Exact revisions, HTTP results and Stop

### macOS 26.7.1 · Lab 1

Guide revision: Pre-publication walkthrough. Studio was driven from the walkthrough by script before the first guide commit.

Studio 1c19275d2960640105ca28f9a7e17e247833cc61 · Engine 57a59759e968887177e51043a2620ba08bb6858e

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

- Opened the saved sample
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stop and list temporary workspace

### macOS 26.7.1 · Lab 2

Guide revision: Pre-publication walkthrough. Studio was driven from the walkthrough by script before the first guide commit.

Studio 1c19275d2960640105ca28f9a7e17e247833cc61 · Engine 57a59759e968887177e51043a2620ba08bb6858e

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

- Authored from the contract files; reopened Entity Model; saved six rules
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stop and list temporary workspace

### Debian 12 in Docker · Lab 1

Guide revision: Pre-publication walkthrough. Studio was driven from the walkthrough by script before the first guide commit.

Studio 1c19275d2960640105ca28f9a7e17e247833cc61 · Engine 57a59759e968887177e51043a2620ba08bb6858e

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

- Created fresh state under /workspace/data/GeneratedApps so the session output satisfied Docker and preview confinement
- Opened the saved sample
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stop and list temporary workspace

### Debian 12 in Docker · Lab 2

Guide revision: Pre-publication walkthrough. Studio was driven from the walkthrough by script before the first guide commit.

Studio 1c19275d2960640105ca28f9a7e17e247833cc61 · Engine 57a59759e968887177e51043a2620ba08bb6858e

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

- Created fresh state under /workspace/data/GeneratedApps so the session output satisfied Docker and preview confinement
- Authored from the contract files; reopened Entity Model; saved six rules
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stop and list temporary workspace

### Ubuntu 24.04.5 LTS · Lab 1

Guide revision: 6c22b02938e0002986e12651060a0ddb089e98c2. Scripted UI following the lab text on native Ubuntu.

Studio 1c19275d2960640105ca28f9a7e17e247833cc61 · Engine 57a59759e968887177e51043a2620ba08bb6858e

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

- Opened the Account sample and followed Lab 1 using the guide.
- Generated, built and ran the app.
- Stopped the app in Step 8. Both ports refused connections after Studio stopped.

### macOS 26.7.1 · Lab 1

Guide revision: 892595de0028e0706d4c8641609d7eb3a8bd98f6. Followed all 11 steps in the built guide using Chrome automation, the page’s Copy buttons and Studio’s normal local interface.

Studio 1c19275d2960640105ca28f9a7e17e247833cc61 · Engine 57a59759e968887177e51043a2620ba08bb6858e

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

- Opened the saved Account sample in fresh state
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stopped the app, stopped Studio, listed the workspace and confirmed both ports refused connections.

### macOS 26.7.1 · Lab 2

Guide revision: 892595de0028e0706d4c8641609d7eb3a8bd98f6. Followed all 8 steps in the built guide using Chrome automation, the page’s Copy buttons and Studio’s normal local interface.

Studio 1c19275d2960640105ca28f9a7e17e247833cc61 · Engine 57a59759e968887177e51043a2620ba08bb6858e

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

- Authored from the supplied contracts, saved the selection, reopened Entity Model, set persistence identity and kept six rules
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stopped the app, stopped Studio, listed the workspace and confirmed both ports refused connections.
- Compared both exported packages, including the identity, Account fields, operation, handoff SQL, downstream layout, field mappings and all five expected differences.

## Still to test

- Native Safari
- Native Firefox
- Human keyboard and screen-reader pass
- Real print pagination
- Windows labs (including WSL)

Studio can save Step 5 without announcing success to someone using VoiceOver. This happened in one Safari test. Three other cases still need testing. Studio tracks this as A11y-01.

## Screen revisions and browser checks

## Browser and capture checks

52 WebP screenshots, 6,016,478 bytes, at 1440 × 900 and device scale 2. Passed before saving all 52 images; all images also visually inspected.

Chrome 158.0.8127.107 · Opened from disk, HTTP sub-path /guide/ · widths 320, 390, 768, 1024, 1440 px.

- Keyboard and pointer hotspot activation
- Visible keyboard focus
- Back, forward, deep links and search
- Copy and blocked-copy fallback
- Storage-blocked mode and checkpoint dependency clearing
- Print styles and page width
- Computed text contrast at 320 and 1440 pixels
- Local image loads and no external requests or policy violations

## Screen reference revisions

Studio main at fb7c49fe937695025c82a24e86281627387e6bb2. The released v5.0.0 screens differ in the A2 brand panel and favicon. Capture revision 4ba50f3de87fb80d55faeb805c5448b46f65908c also adds guide attributes across templates and the Entity Model script.

## Sources for the seven tour pointers

- [Bring your contracts](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/README.md#L93)
- [Shape the model](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step3_entities.html#L309)
- [Hand off to staging](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step4_handoffs.html#L245)
- [Map downstream contracts](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/README.md#L100)
- [Declare the rules](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step6_rules.html#L24)
- [Review every decision](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/app/templates/step7_review.html#L377)
- [Generate and run](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/4ba50f3de87fb80d55faeb805c5448b46f65908c/README.md#L120)
