"""Database naming utilities."""

import os

AHAAPI_DB_TABLE_PREFIX = os.environ.get("AHAAPI_DB_TABLE_PREFIX", "ahas_")


def add_table_prefix(table_name: str) -> str:
    """Add the project prefix to a database table name."""

    if table_name.startswith(AHAAPI_DB_TABLE_PREFIX):
        return table_name

    return f"{AHAAPI_DB_TABLE_PREFIX}{table_name}"
