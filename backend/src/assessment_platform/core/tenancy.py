"""Tenant isolation helpers.

Apply tenant_id at service and repository boundaries. Row-level security is a future
defence-in-depth option in PostgreSQL.
"""

from contextvars import ContextVar

current_tenant_id: ContextVar[str | None] = ContextVar("current_tenant_id", default=None)