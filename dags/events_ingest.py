"""The DAG for this flow.

This file is the whole orchestration code the repo owns. The CI/CD ships it (and
``flow.json``) to the Cloud Composer bucket on GCS; Composer picks it up and the
shared ``dagbuilders`` library — also synced to the environment — turns the config
into the DAG. One repo = one flow = one DAG.
"""
import json
from pathlib import Path

from dagbuilders import IngestionBuilder, IngestionConfig

_raw = json.loads((Path(__file__).resolve().parent.parent / "flow.json").read_text())

# Airflow discovers this module-level `dag`.
dag = IngestionBuilder(IngestionConfig.from_dict(_raw)).build()
