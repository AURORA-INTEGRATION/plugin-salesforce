"""Salesforce connector — SOQL query."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.salesforce.client import query


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("salesforce", input["salesforce_alias"])
    return query(config, input["soql"])
