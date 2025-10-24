"""
monitoring.py

Provides a utility to push Prometheus metrics to a PushGateway.
Intended for use in short-lived jobs like cron-executed pipeline stages.
"""

import os
from prometheus_client import CollectorRegistry, push_to_gateway, REGISTRY
from bites_ai.utils.logging_utils import get_logger

logger = get_logger(__name__)

def push_metrics(job_name: str, gateway_url: str = None) -> None:
    """
    Push all registered Prometheus metrics to a PushGateway.

    Args:
        job_name (str): Identifier for the job (e.g. "fetch", "scrape", "summarize")
        gateway_url (str, optional): URL of the PushGateway. Defaults to env var PUSHGATEWAY_URL.
    """
    gateway = gateway_url or os.getenv("PUSHGATEWAY_URL", "http://localhost:9091")
    try:
        push_to_gateway(gateway, job=job_name, registry=REGISTRY)
    except Exception as e:
        logger.error(f"⚠ Failed to push metrics: {e}", exc_info=True)
