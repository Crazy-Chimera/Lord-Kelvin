import unittest
from the_i.cross_formula_dependency_graph import build_dependency_graph, validate_dependency_graph

class CrossFormulaDependencyGraphTests(unittest.TestCase):
    def test_graph_covers_registry_and_validates(self):
        graph=build_dependency_graph(); report=validate_dependency_graph(graph)
        self.assertEqual(graph["node_count"],graph["source_equation_count"])
        self.assertTrue(report["ok"])
        self.assertEqual(report["node_count"],490)
        self.assertLess(graph["edge_count"],5000)
    def test_required_omega2_and_sigma_relations_preserved(self):
        graph=build_dependency_graph()
        pairs={(e["source_formula_id"],e["target_formula_id"],e["edge_kind"]) for e in graph["edges"]}
        self.assertIn(("OMEGA2.MEMORY_INTEGRAL","OMEGA2.MEMORY_ODE","UNSPECIFIED_CROSS_FORMULA_RELATION"),pairs)
        self.assertIn(("OMEGA2.MEMORY_ODE","OMEGA2.LIFE_ACCUMULATION","UNSPECIFIED_CROSS_FORMULA_RELATION"),pairs)
        self.assertIn(("SIGMA.DEF","SIGMA.EVOLUTION","SOURCE_NOTE_TENSION"),pairs)
    def test_no_semantic_resolution_or_conversion(self):
        graph=build_dependency_graph()
        self.assertTrue(all(e["semantic_status"]=="UNRESOLVED_CANDIDATE" for e in graph["edges"]))
        self.assertIn("THE_I_EXTERNAL_R",graph["preserved_cases"])
        self.assertEqual(graph["preserved_cases"]["DEPTH_BASES"],["THETA","RHO","SIGMA"])
    def test_literal_edges_do_not_cross_layer_namespaces(self):
        graph=build_dependency_graph()
        by_id={n["formula_id"]:n for n in graph["nodes"]}
        for edge in graph["edges"]:
            if edge["edge_kind"]=="LITERAL_SYMBOL_REFERENCE":
                self.assertEqual(by_id[edge["source_formula_id"]]["layer_id"],by_id[edge["target_formula_id"]]["layer_id"])
    def test_validator_rejects_dangling_edge(self):
        graph=build_dependency_graph(); graph["edges"].append({"source_formula_id":"NOPE","target_formula_id":"OMEGA.RATE","edge_kind":"LITERAL_SYMBOL_REFERENCE","evidence":"R","semantic_status":"UNRESOLVED_CANDIDATE"})
        self.assertFalse(validate_dependency_graph(graph)["ok"])
    def test_validator_rejects_false_derivation_claim(self):
        graph=build_dependency_graph(); graph["edges"][0]["semantic_status"]="DERIVED"
        self.assertFalse(validate_dependency_graph(graph)["ok"])
    def test_validator_rejects_unknown_edge_kind(self):
        graph=build_dependency_graph(); graph["edges"][0]["edge_kind"]="CAUSAL"
        self.assertFalse(validate_dependency_graph(graph)["ok"])

if __name__=="__main__": unittest.main()
