"""
main.py

Entry point for daily scheduled Bites.ai data pipeline.

Designed to run as a cronjob with minimal setup.
"""

from bites_ai.cli import all as run_pipeline

if __name__ == "__main__":
    run_pipeline()
