# Paperless Ngx

[Pages](https://knuckles-team.github.io/paperless-ngx-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=paperless-ngx-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/paperless-ngx-mcp)](https://pypi.org/project/paperless-ngx-mcp/) [![License](https://img.shields.io/pypi/l/paperless-ngx-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/paperless-ngx-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/paperless-ngx-mcp/actions/workflows/connector.yml)

Search, read, upload and organise the documents in your Paperless-ngx archive, with tags, correspondents and document types.

## What you can ask

- Find the invoices from the electricity company that I have not tagged yet.
- Upload this scanned PDF and file it under the correspondent Acme with the tag Taxes.
- How many documents are in my archive, and is the server healthy?

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Paperless Ngx tools")`. Arbora serves this connector as the fleet server `paperless-ngx-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `paperless-ngx-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install paperless-ngx-mcp
PAPERLESS_URL=https://paperless.example.com PAPERLESS_TOKEN=your-api-token paperless-ngx-mcp --transport stdio
```

## Example

Returns one page of documents with their titles and tags; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "paperless-ngx-mcp",
        "tool": "paperless_ngx_list_documents",
        "arguments": {},
    },
)
```

## Tools by purpose

38 tools; 20 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Documents | List, read, upload, update and delete documents, read their metadata and notes, add notes and edit many at once. | `paperless_ngx_add_document_note`, `paperless_ngx_bulk_edit_documents`, `paperless_ngx_create_document`, `paperless_ngx_delete_document`, `paperless_ngx_post_document`, `paperless_ngx_update_document` |
| Search | Search across documents, tags and correspondents, and complete search terms. | none |
| Tags | List, create, update and delete tags. | `paperless_ngx_create_tag`, `paperless_ngx_delete_tag`, `paperless_ngx_update_tag` |
| Correspondents | List, create, update and delete correspondents. | `paperless_ngx_create_correspondent`, `paperless_ngx_delete_correspondent`, `paperless_ngx_update_correspondent` |
| Document types, paths and fields | Manage document types and storage paths, list custom fields and create new ones. | `paperless_ngx_create_custom_field`, `paperless_ngx_create_document_type`, `paperless_ngx_create_storage_path`, `paperless_ngx_delete_document_type` |
| Tasks | List and read background tasks such as document consumption, and dismiss them. | `paperless_ngx_acknowledge_tasks` |
| Server | Read statistics, system status, the newest available version, saved views and interface settings. | none |
| Knowledge graph | Project the archive structure into the knowledge graph. | `paperless_ingest_projection` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `PAPERLESS_URL` | yes | Address of your Paperless-ngx server. |
| `PAPERLESS_TOKEN` | yes | An API token from your Paperless-ngx user profile. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
