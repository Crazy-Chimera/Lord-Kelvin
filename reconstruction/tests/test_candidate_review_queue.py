import unittest
from the_i.candidate_review_queue import build_candidate_review_queue,validate_candidate_review_queue
class CandidateReviewQueueTests(unittest.TestCase):
 def test_all_pairs_have_mechanical_review_sequence(self):
  x=build_candidate_review_queue();v=validate_candidate_review_queue(x)
  self.assertTrue(v["ok"],v["diagnostics"])
  self.assertEqual((x["candidate_pair_count"],x["candidate_source_row_count"],x["primary_registry_count"]),(11,22,490))
  self.assertEqual([r["review_sequence_rank"] for r in x["review_queue"]],list(range(1,12)))
 def test_field_difference_distribution_is_preserved(self):
  x=build_candidate_review_queue()
  self.assertEqual(x["pairwise_difference_count_distribution"],{"2":1,"3":2,"4":5,"5":3})
  self.assertEqual(x["review_tier_counts"],{"T1_MINIMAL_FIELD_DELTA":1,"T2_LOW_FIELD_DELTA":2,"T3_MEDIUM_FIELD_DELTA":5,"T4_HIGH_FIELD_DELTA":3})
 def test_queue_is_ascending_by_literal_difference_count(self):
  x=build_candidate_review_queue();counts=[r["different_field_count"] for r in x["review_queue"]]
  self.assertEqual(counts,sorted(counts))
 def test_all_pairs_remain_unreviewed_and_unmigrated(self):
  x=build_candidate_review_queue()
  self.assertTrue(all(r["review_status"]=="UNREVIEWED" and r["semantic_equivalence"]=="UNKNOWN" and r["canonical_id_decision"]=="UNKNOWN" and r["migration_decision"]=="NOT_AUTHORIZED" for r in x["review_queue"]))
 def test_validator_rejects_reordering(self):
  x=build_candidate_review_queue();x["review_queue"].reverse()
  self.assertFalse(validate_candidate_review_queue(x)["ok"])
 def test_validator_rejects_semantic_promotion(self):
  x=build_candidate_review_queue();x["review_queue"][0]["semantic_equivalence"]="EQUIVALENT"
  self.assertFalse(validate_candidate_review_queue(x)["ok"])
if __name__=="__main__":unittest.main()
