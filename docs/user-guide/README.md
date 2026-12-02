# From reviewed contracts to a running Spring Boot app.

[Start Lab 1: run the sample →](md/lab-1.md)

Python 3.11 · JDK 17 · Maven 3.9+ · macOS or Linux

## Studio in seven steps

The numbers match Studio’s step rail. Step 1 is [Project Setup](md/crud-project-setup.md).

Step 2. [Bring your contracts](md/crud-upstream-ingest.md) — Find the entities and operations in your OpenAPI contract.

Step 3. [Shape the model](md/crud-entity-model.md) — Choose which records the app stores and how to identify them.

Step 4. [Hand off to staging](md/crud-data-handoffs.md) — Connect Account fields to staging table columns.

Step 5. [Map downstream contracts](md/crud-downstream-interfaces.md) — Map each field to the layout its recipient expects.

Step 6. [Declare the rules](md/crud-rules-mappings.md) — Check required fields, lengths and allowed values.

Step 7. [Review every decision](md/crud-review.md) — Catch missing decisions before you export.

Step 8. [Generate and run](md/crud-export-build-run.md) — Build and start the standalone app locally.

## Studio in 60 seconds

**Bring · Steps 1–2** — Your API contract and sample request and response bodies.

**Review · Steps 3–7** — The fields, mappings and rules in your package.

**Run · Step 8** — The Engine generates a standalone Spring Boot app without an LLM. You add the business logic.

### Glossary

**Contract** — A file that describes the requests, responses or records another system expects.

**Entity** — A type of record your app works with, such as an Account.

**Persistence identity** — The field used to identify a stored record, such as accountId.

**Operation** — One action in a contract, such as creating an account or reading its balance.

**Data handoff** — A description of how entity fields map to columns in a staging table.

**Downstream interface** — The file or service that receives data from your app, together with its expected layout.

**Rule** — A check on a value, such as a required field or an allowed account status.

**Package / manifest** — The package holds the decisions you export. Its manifest lists what the Engine needs to validate and generate the app.

[Compare the two labs](md/labs.md)

## Already in Studio? Find a control

[Find a control in the interactive guide](index.html#search)

[Build your own](md/lab-2.md) — Author the same Account flow from its contracts and compare your result.

[Studio screens](md/screens.md) — Explore the controls, their inputs and the files they affect.

[Troubleshooting](md/troubleshooting.md) — Look up a message or a missing result.

## Related documents

- [Evaluate Studio in an organization](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/fb7c49fe937695025c82a24e86281627387e6bb2/docs/compliance-and-portability.md)
- [Local and shared deployment](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/fb7c49fe937695025c82a24e86281627387e6bb2/docs/deployment-model.md)
- [Contribute to Studio](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/fb7c49fe937695025c82a24e86281627387e6bb2/CONTRIBUTING.md)
- [Account walkthrough](https://github.com/edgeforge-suite/EdgeForgeStudio/blob/fb7c49fe937695025c82a24e86281627387e6bb2/docs/newcomer-journey.md)
- [Engine glossary](https://github.com/edgeforge-suite/EdgeForge/blob/f4f30081eec421552634b86e63ebabaa1d021ab1/docs/glossary.md)
- [Engine quickstart](https://github.com/edgeforge-suite/EdgeForge/blob/f4f30081eec421552634b86e63ebabaa1d021ab1/docs/quickstart.md)

[Tested setups and accessibility](md/versions.md)
