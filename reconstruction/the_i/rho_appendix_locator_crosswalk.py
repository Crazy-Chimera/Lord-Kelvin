"""RHO Appendix B numeric-index to named source-section locator crosswalk v0.3.62."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path
ROOT=Path(__file__).parent
OVERLAP=ROOT/"formula_registry_input_overlap_audit_v0.3.59.json"
OCCURRENCE=ROOT/"formula_source_occurrence_audit_v0.3.58.json"
# Manual transcription of numbered Appendix B headings from the RHO PDF, physical page 22.
# The locator topic is intentionally separate from the source heading.
APPENDIX_ITEMS={
 5:("Relational Damping","DAMPING"),
 7:("Relational Spectrum","SPECTRUM"),
 8:("Fundamental Frequency","FREQUENCY"),
 9:("Information-Relational","INFORMATION"),
 10:("Consciousness","CONSCIOUSNESS"),
 11:("Dark Energy","DARK_ENERGY"),
 12:("Expansion","EXPANSION"),
 13:("Bell Violation","BELL"),
 14:("Coherence Time","COHERENCE"),
 15:("Consciousness Effect","MEASUREMENT_EFFECT")}
def _slug(value):
 return re.sub(r"[^A-Z0-9]+","_",value.upper()).strip("_")
def build_rho_appendix_locator_crosswalk():
 overlap=json.loads(OVERLAP.read_text(encoding="utf-8"))
 occurrence=json.loads(OCCURRENCE.read_text(encoding="utf-8"))
 occ={r["cluster_id"]:r for r in occurrence["records"]}
 rows=[]
 for c in overlap["records"]:
  if not c["cluster_id"].startswith("RHO-P22-"):continue
  a,b=c["formula_origins"]
  numeric=next((o for o in (a,b) if o["source_section"].rsplit("/",1)[-1].strip().isdigit()),None)
  named=next((o for o in (a,b) if not o["source_section"].rsplit("/",1)[-1].strip().isdigit()),None)
  if numeric is None or named is None:continue
  n=int(numeric["source_section"].rsplit("/",1)[-1].strip())
  heading,topic=APPENDIX_ITEMS[n]
  heading_slug=_slug(heading)
  page=occ[c["cluster_id"]]
  topic_match=topic in heading_slug
  rows.append({"cluster_id":c["cluster_id"],"formula_ids":[a["formula_id"],b["formula_id"]],
   "literal_expression":c["literal_expression"],"source_document":c["source_document"],
   "physical_pdf_page":c["physical_pdf_page"],"source_page_occurrence_count":c["source_page_occurrence_count"],
   "numeric_source_section":numeric["source_section"],"named_source_section":named["source_section"],
   "appendix_item_number":n,"appendix_item_heading":heading,"source_heading_slug":heading_slug,
   "named_locator_topic":topic,"named_locator_matches_heading":topic_match,
   "source_page_raw_sha256":page["source_page_raw_sha256"],
   "source_page_normalized_sha256":page["source_page_normalized_sha256"],
   "source_pdf_sha256":page["source_pdf_sha256"],
   "locator_alignment":"SAME_NUMBERED_APPENDIX_ITEM_AND_LITERAL_EXPRESSION",
   "topic_label_status":"TOPIC_LABEL_MATCH" if topic_match else "TOPIC_LABEL_VARIANT",
   "semantic_equivalence":"UNKNOWN","review_status":"UNREVIEWED","merge_decision":"NO_MERGE"})
 rows.sort(key=lambda r:r["appendix_item_number"])
 counts={}
 for r in rows:counts[r["topic_label_status"]]=counts.get(r["topic_label_status"],0)+1
 return {"schema_version":"agent-omega.rho-appendix-locator-crosswalk/0.3.62",
  "status":"SOURCE_LOCATOR_CROSSWALK_ONLY","source_document":"9. P -  RELATIONAL CO-DEFINITION (1).pdf",
  "physical_pdf_page":22,"crosswalk_count":len(rows),
  "source_registry_record_count":sum(len(r["formula_ids"]) for r in rows),
  "source_page_occurrence_count":sum(r["source_page_occurrence_count"] for r in rows),
  "topic_label_status_counts":dict(sorted(counts.items())),"records":rows,
  "policy":["Numeric Appendix B labels are matched to the numbered source-page item headings by the exact literal expression and page index.",
   "Named section labels are preserved exactly as present in registry modules.",
   "Topic-label correspondence is locator metadata, not semantic equivalence or proof of intended canonical ID.",
   "All formula IDs remain distinct; no registry mutation is authorized."]}
def validate_rho_appendix_locator_crosswalk(data=None):
 x=data if data is not None else build_rho_appendix_locator_crosswalk()
 expected=build_rho_appendix_locator_crosswalk();errors=[];unknown=[];rows=x.get("records",[])
 exp={r["cluster_id"]:r for r in expected["records"]}
 ids=[r.get("cluster_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_CLUSTER_ID"})
 if set(ids)!=set(exp):errors.append({"code":"RHO_APPENDIX_CLUSTER_COVERAGE_MISMATCH"})
 for i,r in enumerate(rows):
  loc=f"records[{i}]";src=exp.get(r.get("cluster_id"))
  if not src:errors.append({"code":"UNKNOWN_RHO_APPENDIX_CLUSTER","location":loc});continue
  for key in ("formula_ids","literal_expression","source_document","physical_pdf_page","source_page_occurrence_count",
              "numeric_source_section","named_source_section","appendix_item_number","appendix_item_heading",
              "source_heading_slug","named_locator_topic","named_locator_matches_heading","source_page_raw_sha256",
              "source_page_normalized_sha256","source_pdf_sha256","locator_alignment","topic_label_status"):
   if r.get(key)!=src.get(key):errors.append({"code":"APPENDIX_LOCATOR_CROSSWALK_MISMATCH","location":loc,"field":key})
  if r.get("source_page_occurrence_count")!=1 or r.get("physical_pdf_page")!=22:
   errors.append({"code":"SOURCE_PAGE_OCCURRENCE_MISMATCH","location":loc})
  if r.get("semantic_equivalence")!="UNKNOWN" or r.get("review_status")!="UNREVIEWED" or r.get("merge_decision")!="NO_MERGE":
   errors.append({"code":"SEMANTIC_OR_MERGE_OVERCLAIM","location":loc})
  unknown.append({"code":"CANONICAL_FORMULA_ID_REMAINS_UNKNOWN","location":loc})
 counts={}
 for r in rows:counts[r["topic_label_status"]]=counts.get(r["topic_label_status"],0)+1
 counts=dict(sorted(counts.items()))
 if (x.get("crosswalk_count")!=len(rows) or
     x.get("source_registry_record_count")!=sum(len(r.get("formula_ids",[])) for r in rows) or
     x.get("source_page_occurrence_count")!=sum(r.get("source_page_occurrence_count",0) for r in rows)):
  errors.append({"code":"CROSSWALK_SUMMARY_COUNT_MISMATCH"})
 if x.get("topic_label_status_counts")!=counts:errors.append({"code":"TOPIC_LABEL_COUNT_MISMATCH"})
 if x.get("status")!="SOURCE_LOCATOR_CROSSWALK_ONLY":errors.append({"code":"FALSE_SEMANTIC_RESOLUTION_STATE"})
 return {"validator":"agent-omega.rho-appendix-locator-crosswalk-validation/0.3.62","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"crosswalk_count":len(rows),
  "source_registry_record_count":sum(len(r.get("formula_ids",[])) for r in rows),
  "source_page_occurrence_count":sum(r.get("source_page_occurrence_count",0) for r in rows),
  "topic_label_status_counts":counts,"diagnostics":errors+unknown,
  "limitations":["The source page is locally extracted and manually inspected; CI validates stored hashes and metadata, not PDF bytes.",
   "The crosswalk resolves numeric-vs-named locator correspondence only; it does not resolve family/namespace distinctions or author intent.",
   "No equation, formula ID or registry row is changed."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_rho_appendix_locator_crosswalk();v=validate_rho_appendix_locator_crosswalk(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="records"},"validation":v} if a.summary else {"crosswalk":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
