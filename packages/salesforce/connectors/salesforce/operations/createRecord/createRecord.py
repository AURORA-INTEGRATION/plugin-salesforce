"""Salesforce connector — Create record."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.salesforce.client import create


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("salesforce", input["salesforce_alias"])
    return create(config, input["sobject"], input["data"])
