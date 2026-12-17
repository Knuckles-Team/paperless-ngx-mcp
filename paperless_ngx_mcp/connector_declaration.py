"""What Paperless-ngx provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration(
    title="Paperless-ngx",
    capabilities=(
        CapabilityClaim(id="docs", tool="paperless_ngx_get_document"),
    ),
    dashboard=DashboardCard(widget_type="paperless_ngx", name="Paperless-ngx", category="Productivity", icon="file-text", env_prefix="PAPERLESS_NGX"),
)
