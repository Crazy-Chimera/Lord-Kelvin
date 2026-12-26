"""Evidence-reference integrity audit for v0.3.92.

Checks evidence package structure, referential integrity, digest syntax and
declared validator independence. It does not retrieve artifacts, recompute
hashes, authenticate issuers, or establish that evidence is truthful.
"""
from __future__ import annotations
import re
from typing import Any

SCHEMA_VERSION = "agent-omega.execution-evidence-integrity-audit/0.3.92"
HEX64 = re.compile(r"^[0-9a-f]{64}$")
KINDS = {"FIT", "AUTHORIZATION", "IMPLEMENTATION", "EXECUTION", "OUTPUT",
         "INDEPENDENT_VALIDATION", "FAILURE_ROLLBACK", "FALLBACK"}
LINK_FIELDS = {
    "fit_evidence_refs": "FIT",
    "authorization_ref": "AUTHORIZATION",
    "implementation_ref": "IMPLEMENTATION",
    "execution_evidence_ref": "EXECUTION",
    "output_artifact_ref": "OUTPUT",
    "validation_evidence_ref": "INDEPENDENT_VALIDATION",
    "failure_evidence_ref": "FAILURE_ROLLBACK",
    "fallback_authorization_ref": "AUTHORIZATION",
}

def _s(v: Any) -> bool:
    return isinstance(v, str) and bool(v.strip())

def audit_evidence_package(package: Any) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(package, dict):
        return {"ok": False, "errors": ["PACKAGE_MUST_BE_OBJECT"], "warnings": [],
                "schema_version": SCHEMA_VERSION, "hash_verification": "NOT_PERFORMED"}
    for key in ("contract_id", "evidence_items", "contract_links"):
        if key not in package:
            errors.append(f"MISSING:{key}")
    if not _s(package.get("contract_id")):
        errors.append("INVALID_CONTRACT_ID")
    items = package.get("evidence_items")
    if not isinstance(items, list):
        errors.append("EVIDENCE_ITEMS_MUST_BE_LIST")
        items = []
    by_id: dict[str, dict[str, Any]] = {}
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            errors.append(f"EVIDENCE_ITEM_NOT_OBJECT:{i}")
            continue
        required = ("evidence_id", "kind", "subject_ref", "artifact_ref",
                    "sha256", "collected_at", "producer_id", "independence_group")
        for key in required:
            if key not in item:
                errors.append(f"EVIDENCE_ITEM_MISSING:{i}:{key}")
        eid = item.get("evidence_id")
        if not _s(eid):
            errors.append(f"INVALID_EVIDENCE_ID:{i}")
            continue
        if eid in by_id:
            errors.append(f"DUPLICATE_EVIDENCE_ID:{eid}")
        by_id[eid] = item
        if item.get("kind") not in KINDS:
            errors.append(f"INVALID_EVIDENCE_KIND:{eid}")
        for key in ("subject_ref", "artifact_ref", "collected_at", "producer_id", "independence_group"):
            if not _s(item.get(key)):
                errors.append(f"INVALID_EVIDENCE_FIELD:{eid}:{key}")
        if not isinstance(item.get("sha256"), str) or not HEX64.fullmatch(item["sha256"]):
            errors.append(f"INVALID_SHA256_SYNTAX:{eid}")
    links = package.get("contract_links")
    if not isinstance(links, dict):
        errors.append("CONTRACT_LINKS_MUST_BE_OBJECT")
        links = {}
    referenced: set[str] = set()
    for field, expected_kind in LINK_FIELDS.items():
        value = links.get(field)
        if value is None:
            continue
        refs = value if isinstance(value, list) else [value]
        for ref in refs:
            if not _s(ref):
                errors.append(f"INVALID_EVIDENCE_REFERENCE:{field}")
                continue
            referenced.add(ref)
            item = by_id.get(ref)
            if item is None:
                errors.append(f"DANGLING_EVIDENCE_REFERENCE:{field}:{ref}")
            elif item.get("kind") != expected_kind:
                errors.append(f"EVIDENCE_KIND_MISMATCH:{field}:{ref}:{expected_kind}")
    unused = sorted(set(by_id) - referenced)
    if unused:
        warnings.append("UNREFERENCED_EVIDENCE_ITEMS:" + ",".join(unused))
    exec_ref = links.get("execution_evidence_ref")
    validation_ref = links.get("validation_evidence_ref")
    if exec_ref and validation_ref and exec_ref in by_id and validation_ref in by_id:
        ex, val = by_id[exec_ref], by_id[validation_ref]
        if ex.get("producer_id") == val.get("producer_id"):
            errors.append("VALIDATION_PRODUCER_NOT_INDEPENDENT")
        if ex.get("independence_group") == val.get("independence_group"):
            errors.append("VALIDATION_INDEPENDENCE_GROUP_COLLISION")
    if not items:
        warnings.append("NO_EVIDENCE_ITEMS_SUPPLIED")
    return {
        "ok": not errors, "schema_version": SCHEMA_VERSION,
        "contract_id": package.get("contract_id"), "errors": errors,
        "warnings": warnings, "referenced_evidence_count": len(referenced),
        "registered_evidence_count": len(by_id),
        "hash_verification": "NOT_PERFORMED",
        "issuer_authentication": "NOT_PERFORMED",
        "artifact_retrieval": "NOT_PERFORMED",
        "truth_or_sufficiency_validation": "NOT_PERFORMED",
        "scope": "STRUCTURAL_REFERENTIAL_AND_DECLARED_INDEPENDENCE_CHECKS",
    }

if __name__ == "__main__":
    print({"schema_version": SCHEMA_VERSION, "status": "AUDITOR_READY",
           "hash_verification": "NOT_PERFORMED"})
