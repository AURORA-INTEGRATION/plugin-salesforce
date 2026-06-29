"""Shared client for the `salesforce` connector (simple-salesforce)."""
from __future__ import annotations

from typing import Any

from simple_salesforce import Salesforce


def _sf(config: dict[str, Any]) -> Salesforce:
    if config.get("access_token") and config.get("instance_url"):
        return Salesforce(instance_url=config["instance_url"], session_id=config["access_token"])
    return Salesforce(
        username=config.get("username"),
        password=config.get("password"),
        security_token=config.get("security_token", ""),
        domain=config.get("domain", "login"),
    )


def query(config: dict[str, Any], soql: str) -> dict[str, Any]:
    res = _sf(config).query_all(soql)
    return {"totalSize": res.get("totalSize"), "records": res.get("records", [])}


def create(config: dict[str, Any], sobject: str, data: dict[str, Any]) -> dict[str, Any]:
    return getattr(_sf(config), sobject).create(data)


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    try:
        _sf(config).query("SELECT Id FROM Organization LIMIT 1")
        return {"ok": True}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}
