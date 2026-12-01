# Versions and test status

[Guide home](../README.md)

## Lab 1 · Passed

| Tested | Value |
| --- | --- |
| Date | 2026-12-01 |
| Platform | macOS 26.7.1 (25G241) |
| Architecture | arm64 |
| Python | 3.11.15 |
| Jdk | Homebrew OpenJDK 17.0.18+0 |
| Maven | 3.9.12 |
| Browser | Chrome 158.0.8127.89 |
| Studio | 1c19275d2960640105ca28f9a7e17e247833cc61 |
| Engine | 57a59759e968887177e51043a2620ba08bb6858e |
| Profile | springboot-legacy-compatible |

- Opened the saved sample
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stop and list temporary workspace

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

## Lab 2 · Passed

| Tested | Value |
| --- | --- |
| Date | 2026-12-01 |
| Platform | macOS 26.7.1 (25G241) |
| Architecture | arm64 |
| Python | 3.11.15 |
| Jdk | Homebrew OpenJDK 17.0.18+0 |
| Maven | 3.9.12 |
| Browser | Chrome 158.0.8127.89 |
| Studio | 1c19275d2960640105ca28f9a7e17e247833cc61 |
| Engine | 57a59759e968887177e51043a2620ba08bb6858e |
| Profile | springboot-legacy-compatible |

- Authored from the contract files; reopened Entity Model; saved six rules
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stop and list temporary workspace

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

## Lab 1 · Passed

| Tested | Value |
| --- | --- |
| Date | 2026-12-01 |
| Platform | Debian GNU/Linux 12 (bookworm), Docker, kernel 6.12.76-linuxkit |
| Architecture | x86_64 |
| Python | 3.11.15 |
| Jdk | Debian OpenJDK 17.0.21.1+2-1-deb12u1 |
| Maven | 3.9.16 |
| Browser | Chromium 156.0.8078.114 |
| Studio | 1c19275d2960640105ca28f9a7e17e247833cc61 |
| Engine | 57a59759e968887177e51043a2620ba08bb6858e |
| Profile | springboot-legacy-compatible |

- Created fresh state under /workspace/data/GeneratedApps so the session output satisfied Docker and preview confinement
- Opened the saved sample
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stop and list temporary workspace

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

## Lab 2 · Passed

| Tested | Value |
| --- | --- |
| Date | 2026-12-01 |
| Platform | Debian GNU/Linux 12 (bookworm), Docker, kernel 6.12.76-linuxkit |
| Architecture | x86_64 |
| Python | 3.11.15 |
| Jdk | Debian OpenJDK 17.0.21.1+2-1-deb12u1 |
| Maven | 3.9.16 |
| Browser | Chromium 156.0.8078.114 |
| Studio | 1c19275d2960640105ca28f9a7e17e247833cc61 |
| Engine | 57a59759e968887177e51043a2620ba08bb6858e |
| Profile | springboot-legacy-compatible |

- Created fresh state under /workspace/data/GeneratedApps so the session output satisfied Docker and preview confinement
- Authored from the contract files; reopened Entity Model; saved six rules
- Write to Disk
- Validate Package
- Generate App
- Build (generated tests skipped)
- Run
- Checked the returned Account fields
- Stop and list temporary workspace

| Method | Path | HTTP |
| --- | --- | --- |
| POST | /accounts | 201 |
| GET | /accounts/ACCT-S8-001 | 200 |
| GET | /accounts/ACCT-MISSING | 404 |

## Browser and capture checks

52 WebP screenshots, 6,016,478 bytes, at 1440 × 900 and device scale 2. Passed before saving all 52 images; all images also visually inspected.

Chrome 158.0.8127.89 · Opened from disk, HTTP sub-path /guide/ · widths 320, 390, 768, 1024, 1440 px.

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

## Not yet tested

- Native Safari
- Native Firefox
- Human keyboard and screen-reader pass
- Real print pagination
- Windows labs (including WSL)

A11y-01 remains open. In one native Safari and VoiceOver observation, a successful Step 5 save completed visually without a spoken outcome. Three required cases remain untested. This guide makes no claim of complete accessibility.
