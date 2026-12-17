# CONN-PAPERLESS-NGX-MCP-SDK — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-PAPERLESS-NGX-MCP-SDK-R001` | `tests/test_api_client.py::test_client_is_governed_with_token_auth` | A unit test shows the API client holds a governed client with redirects off and token auth |
| T-002 | `CONN-PAPERLESS-NGX-MCP-SDK-R002` | `tests/test_api_client.py::test_transient_status_is_retried_by_the_sdk_client` | A unit test sends 503 then 200 through a mock transport and sees one result |
| T-003 | `CONN-PAPERLESS-NGX-MCP-SDK-R003` | `tests/test_api_client.py::test_dependencies_carry_sdk_floor_and_no_requests_pin` | pyproject.toml shows the floor and no requests pin |
| T-004 | `CONN-PAPERLESS-NGX-MCP-SDK-R004` | `tests/test_api_client.py::test_client_is_governed_with_token_auth` | A test enters at the production entry point and reaches the wired call site. |
| T-005 | `CONN-PAPERLESS-NGX-MCP-SDK-R005` | `tests/test_api_client.py::test_transient_status_is_retried_by_the_sdk_client` | The named integration test passes. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Adoption of scion-sdk 0.10.0 (`CONN-PAPERLESS-NGX-MCP-SDK-R006`)

| Requirement | Test | Observation |
|---|---|---|
| `CONN-PAPERLESS-NGX-MCP-SDK-R006` | `tests/test_scion_sdk_0_10_imports.py::test_every_scion_sdk_import_resolves_on_the_pinned_release` | Every `scion_sdk` import resolves on the pinned release; a removed path fails the test. |

## Row test entries

- `CONN-PAPERLESS-NGX-MCP-SDK-R007`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.
- `CONN-PAPERLESS-NGX-MCP-SDK-R008`: `tests/test_tool_effects.py::test_every_served_tool_states_read_only_destructive_or_an_effect` — builds the real server and asserts every tool states its effect.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-PAPERLESS-NGX-MCP-SDK-R007` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-PAPERLESS-NGX-MCP-SDK-R007` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-PAPERLESS-NGX-MCP-SDK-R008` | `CONN-PAPERLESS-NGX-MCP-SDK-R008` (a served tool that states no effect fails the proving test) | n/a: the row declares a static table; it holds no runtime state | n/a: the row declares a static table; it holds no runtime state | n/a: the declaration and the served tools are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-PAPERLESS-NGX-MCP-SDK-R008` (the effect declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration |
