# Paperless-ngx

Connects Paperless-ngx so you can search documents, upload scanned files, add notes, and create tags, correspondents, and document types.

**Ask your agent**

- Find documents from the utility company for last year.
- Which documents are still waiting to be classified?
- Add a note to the invoice I just uploaded.

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Paperless-ngx tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install paperless-ngx-mcp
```

**What needs your approval.** Anything that changes data asks first, for example `paperless_ngx_add_document_note`, `paperless_ngx_post_document`, `paperless_ngx_create_document`, `paperless_ngx_update_document`.

## Documentation map

- [Configuration, trust, and privacy](configuration.md)
- [Installation](installation.md)
- [Usage](usage.md)
- [Deployment](deployment.md)
- [Architecture](overview.md)
- [Provider boundary](platform.md)
- [Concept registry](concepts.md)
