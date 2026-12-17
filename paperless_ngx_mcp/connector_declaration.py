"""What Paperless Ngx provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence="Search, read, upload and organise the documents in your Paperless-ngx archive, with tags, correspondents and document types.",
    asks=(
        "Find the invoices from the electricity company that I have not tagged yet.",
        "Upload this scanned PDF and file it under the correspondent Acme with the tag Taxes.",
        "How many documents are in my archive, and is the server healthy?",
    ),
    example=ProfileExample(
        tool="paperless_ngx_list_documents",
        arguments={},
        text="Returns one page of documents with their titles and tags; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Documents",
            can_do="List, read, upload, update and delete documents, read their metadata and notes, add notes and edit many at once.",
            tools=(
                "paperless_ngx_list_documents",
                "paperless_ngx_get_document",
                "paperless_ngx_get_document_metadata",
                "paperless_ngx_get_document_notes",
                "paperless_ngx_add_document_note",
                "paperless_ngx_create_document",
                "paperless_ngx_post_document",
                "paperless_ngx_update_document",
                "paperless_ngx_delete_document",
                "paperless_ngx_bulk_edit_documents",
            ),
        ),
        ProfilePurpose(
            purpose="Search",
            can_do="Search across documents, tags and correspondents, and complete search terms.",
            tools=("paperless_ngx_global_search", "paperless_ngx_autocomplete"),
        ),
        ProfilePurpose(
            purpose="Tags",
            can_do="List, create, update and delete tags.",
            tools=("paperless_ngx_*_tag", "paperless_ngx_list_tags"),
        ),
        ProfilePurpose(
            purpose="Correspondents",
            can_do="List, create, update and delete correspondents.",
            tools=("paperless_ngx_*_correspondent", "paperless_ngx_list_correspondents"),
        ),
        ProfilePurpose(
            purpose="Document types, paths and fields",
            can_do="Manage document types and storage paths, list custom fields and create new ones.",
            tools=(
                "paperless_ngx_*_document_type",
                "paperless_ngx_list_document_types",
                "paperless_ngx_create_storage_path",
                "paperless_ngx_list_storage_paths",
                "paperless_ngx_create_custom_field",
                "paperless_ngx_list_custom_fields",
            ),
        ),
        ProfilePurpose(
            purpose="Tasks",
            can_do="List and read background tasks such as document consumption, and dismiss them.",
            tools=(
                "paperless_ngx_list_tasks",
                "paperless_ngx_get_task",
                "paperless_ngx_acknowledge_tasks",
            ),
        ),
        ProfilePurpose(
            purpose="Server",
            can_do="Read statistics, system status, the newest available version, saved views and interface settings.",
            tools=(
                "paperless_ngx_get_statistics",
                "paperless_ngx_get_system_status",
                "paperless_ngx_get_remote_version",
                "paperless_ngx_get_schema",
                "paperless_ngx_get_ui_settings",
                "paperless_ngx_list_saved_views",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Project the archive structure into the knowledge graph.",
            tools=("paperless_ingest*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="PAPERLESS_URL",
            required=True,
            meaning="Address of your Paperless-ngx server.",
            example="https://paperless.example.com",
        ),
        ProfileSetting(
            name="PAPERLESS_TOKEN",
            required=True,
            meaning="An API token from your Paperless-ngx user profile.",
            example="your-api-token",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    profile=PROFILE,
    title="Paperless Ngx",
    capabilities=(
        CapabilityClaim(id="docs", tool="paperless_ngx_get_document"),
    ),
    dashboard=DashboardCard(widget_type="paperless_ngx", name="Paperless-ngx", category="Productivity", icon="file-text", env_prefix="PAPERLESS_NGX"),
)
