"""Original IT Operations catalog for the frozen offline diagnostics."""

import json
from dataclasses import replace
from pathlib import Path

from app.query_engine.domain_pack import DomainPack
from app.query_engine.domain_pack_loader import load_it_operations_domain_pack
from app.query_engine.errors import DomainPackValidationError
from app.query_engine.semantic_catalog_loader import parse_semantic_catalog


ORIGINAL_CATALOG_PATH = Path(__file__).parent / "fixtures/it_operations_semantic_catalog_v3_original.json"
ORIGINAL_CATALOG_DIGEST = "918df0c63288b7ed7ce700f8442c82bc1ffa3f51e1f4eaa63fd66012af82adb4"


def load_historical_domain_pack() -> DomainPack:
    pack = load_it_operations_domain_pack()
    active = pack.semantic_catalog
    catalog = parse_semantic_catalog(
        json.loads(ORIGINAL_CATALOG_PATH.read_text(encoding="utf-8")),
        domain_id=pack.domain_id,
        expected_catalog_id=active.id,
        expected_catalog_version=active.version,
        expected_dataset_id=active.dataset_id,
        tables_by_name=pack.tables_by_name,
        allowed_resource_table_names=pack.allowed_resource_table_names,
    )
    if catalog.digest != ORIGINAL_CATALOG_DIGEST:
        raise DomainPackValidationError("Original diagnostic catalog content changed")
    return replace(pack, semantic_catalog=catalog)
