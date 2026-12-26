import unittest
from the_i.profile_parameter_validation_engine import validate_registry

def record(**overrides):
    row={"profile_id":"the_i","namespace":"THE_I","parameter_id":"R","glyph":"R","formula_id":"J","version":"v1","source_ref":{"source_id":"src","locator":"p.1","authority":"PRIMARY_PROJECT_SOURCE"},"value":None,"value_class":"UNKNOWN","units":None,"domain":None,"codomain":None,"normalization":None,"calibration":None,"allowed_consumer_profiles":["the_i"],"derivation_dependencies":[],"missing_policy":"UNKNOWN","zero_policy":"UNKNOWN","negative_policy":"UNKNOWN","non_finite_policy":"UNKNOWN","conversion":{"approved":False,"evidence_refs":[]},"validation_state":"UNKNOWN","semantic_status":"UNKNOWN"}
    row.update(overrides); return row

class ParameterRegistryTests(unittest.TestCase):
    def test_unknown_contract_is_not_pass(self):
        r=validate_registry({"records":[record()]})
        self.assertTrue(r["ok"])
        self.assertGreater(r["unknown_count"],0)
    def test_same_glyph_in_different_namespaces_is_distinct(self):
        a=record(namespace="THETA_DEPTH",parameter_id="R_theta")
        b=record(namespace="RHO_DEPTH",parameter_id="R_rho")
        self.assertEqual(validate_registry({"records":[a,b]})["error_count"],0)
    def test_duplicate_composite_key_rejected(self):
        a=record()
        r=validate_registry({"records":[a,a]})
        self.assertIn("DUPLICATE_KEY",{x["code"] for x in r["diagnostics"]})
    def test_approved_conversion_requires_evidence(self):
        r=validate_registry({"records":[record(conversion={"approved":True,"evidence_refs":[]})]})
        self.assertIn("CONVERSION_EVIDENCE_MISSING",{x["code"] for x in r["diagnostics"]})
    def test_target_value_is_not_runtime_source_value(self):
        row=record(profile_id="prime_omega",namespace="PRIME_TARGETS",parameter_id="omega_target",value=0.88,value_class="TARGET",semantic_status="TARGET_ONLY")
        r=validate_registry({"records":[row]})
        self.assertTrue(r["ok"])
        self.assertTrue(any(x["severity"]=="UNKNOWN" for x in r["diagnostics"]))
    def test_missing_locator_is_unknown_not_pass(self):
        r=validate_registry({"records":[record(source_ref={"source_id":"src","locator":None,"authority":"PROJECT_CHAT_SNAPSHOT"})]})
        self.assertIn("SOURCE_LOCATOR_UNKNOWN",{x["code"] for x in r["diagnostics"]})
    def test_version_is_part_of_key(self):
        a=record(version="v1"); b=record(version="v2")
        self.assertEqual(validate_registry({"records":[a,b]})["error_count"],0)
    def test_repository_registry_has_no_structural_errors_or_scope_warnings(self):
        import json
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        registry=json.loads((root/"the_i"/"profile_parameter_registry_proposal.json").read_text(encoding="utf-8"))
        r=validate_registry(registry)
        self.assertEqual(r["error_count"],0)
        self.assertEqual(r["warning_count"],0)
        self.assertGreater(r["unknown_count"],0)

    def test_bad_record_shape_is_error(self):
        r=validate_registry({"records":[{"profile_id":"the_i"}]})
        self.assertGreater(r["error_count"],0)

if __name__=="__main__": unittest.main()
