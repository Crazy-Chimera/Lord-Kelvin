import unittest

from the_i.contract_validation_engine import (
    ValidationReport,
    validate_agent_event,
    validate_dependency_graph,
    validate_evidence_envelope,
    validate_lifecycle,
    validate_prime_transition,
    validate_profile_manifest,
    validate_the_i_candidate,
    validate_repository,
)


class ContractValidationEngineTests(unittest.TestCase):
    def test_repository_proposal_baseline_has_no_structural_errors(self):
        from pathlib import Path
        repository_root = Path(__file__).resolve().parents[2]
        report = validate_repository(repository_root)
        self.assertEqual(report.errors, 0)
        self.assertEqual(report.warnings, 10)

    def test_manifest_rejects_duplicate_profile_ids(self):
        manifest = {"status": "PROPOSAL_ONLY", "profiles": [
            {"profile_id": "alpha"}, {"profile_id": "alpha"}
        ]}
        report = ValidationReport()
        validate_profile_manifest(manifest, report)
        self.assertIn("PROFILE_DUPLICATE", {d.code for d in report.diagnostics})

    def test_graph_rejects_dangling_and_duplicate_edges(self):
        graph = {
            "nodes": [{"node_id": "a", "node_kind": "profile"}],
            "edges": [
                {"from": "a", "to": "missing", "relation": "x", "conversion_allowed": False},
                {"from": "a", "to": "missing", "relation": "x", "conversion_allowed": False},
            ],
        }
        report = ValidationReport()
        validate_dependency_graph(graph, {"profiles": [{"profile_id": "a"}]}, report)
        codes = {d.code for d in report.diagnostics}
        self.assertIn("GRAPH_EDGE_REFERENCE", codes)
        self.assertIn("GRAPH_DUPLICATE_EDGE", codes)

    def test_lifecycle_rejects_unknown_transition_target(self):
        lifecycle = {
            "status": "PROPOSAL_ONLY",
            "states": [{"state": "DRAFT", "may_transition_to": ["GHOST"]}],
            "artifact_identity": {}, "transition_record_required": [],
            "validation_levels": [], "special_lifecycles": {},
        }
        report = ValidationReport()
        validate_lifecycle(lifecycle, report)
        self.assertIn("LIFECYCLE_UNKNOWN_TARGET", {d.code for d in report.diagnostics})

    def test_envelope_checks_timestamp_and_provenance(self):
        envelope = {
            "artifact_id": "a1", "profile_id": "agent_omega",
            "source_ref": {"source_id": "s1", "locator": None, "authority": "PROPOSAL"},
            "content_hash": "abc", "created_at": "not-a-date",
            "validation_state": "UNREVIEWED", "payload_schema": "x",
            "payload": {}, "uncertainties": [],
        }
        report = ValidationReport()
        validate_evidence_envelope(envelope, report)
        codes = {d.code for d in report.diagnostics}
        self.assertIn("ENV_TIMESTAMP", codes)
        self.assertIn("ENV_HASH_FORMAT_UNRESOLVED", codes)

    def test_candidate_requires_positive_D_and_external_R_provenance(self):
        candidate = {
            "path_id": "p1", "L": 1, "D": 0, "E_total": 2,
            "R_evidence": {"value": 3},
            "depth_basis_evidence": {"theta": [], "rho": [], "sigma": []},
        }
        report = ValidationReport()
        validate_the_i_candidate(candidate, report)
        codes = {d.code for d in report.diagnostics}
        self.assertIn("THEI_D_NONPOSITIVE", codes)
        self.assertIn("THEI_R_PROVENANCE_MISSING", codes)

    def test_candidate_keeps_empty_depth_sets_valid_and_separate(self):
        candidate = {
            "path_id": "p1", "L": "unknown", "D": 1, "E_total": "unknown",
            "R_evidence": {
                "value": "external",
                "source_ref": {"source_id": "r-source", "locator": "chat", "authority": "PROJECT_CHAT_SNAPSHOT"},
            },
            "depth_basis_evidence": {"theta": [], "rho": [], "sigma": []},
        }
        report = ValidationReport()
        validate_the_i_candidate(candidate, report)
        self.assertNotIn("THEI_D_NONPOSITIVE", {d.code for d in report.diagnostics})
        self.assertNotIn("THEI_DEPTH_COLLECTION", {d.code for d in report.diagnostics})

    def test_agent_execution_requires_approval_version_and_authorization(self):
        event = {
            "event_id": "e1", "profile_id": "agent_omega",
            "event_type": "execution_record", "occurred_at": "2026-12-26T00:00:00Z",
            "input_artifact_ids": [], "payload": {}, "provenance": {},
            "approval_state": "APPROVED",
        }
        report = ValidationReport()
        validate_agent_event(event, report)
        codes = {d.code for d in report.diagnostics}
        self.assertIn("AGENT_EXECUTION_VERSION", codes)
        self.assertIn("AGENT_EXECUTION_AUTHORIZATION", codes)

    def test_prime_transition_must_advance_one_phase(self):
        transition = {
            "phase_from": "P", "phase_to": "I", "input_artifact_ids": ["a"],
            "output_artifact_ids": ["b"],
            "source_ref": {"source_id": "s", "locator": None, "authority": "PROPOSAL"},
            "transition_reason": "test",
        }
        report = ValidationReport()
        validate_prime_transition(transition, report)
        self.assertIn("PRIME_PHASE_ORDER", {d.code for d in report.diagnostics})


if __name__ == "__main__":
    unittest.main()
