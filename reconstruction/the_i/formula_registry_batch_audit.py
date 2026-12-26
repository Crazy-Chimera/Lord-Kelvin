"""Apply deterministic resumable batching to the 490-row formula registry v0.3.55."""
from __future__ import annotations
import argparse,hashlib,json,re,tempfile
from pathlib import Path
from .equation_registry import EQUATIONS
from .batch_processing import run_batch,sha256_json
PROCESSOR_ID="agent-omega.formula-registry-lexical-profile/0.3.55"
CHUNK_SIZE=25
def formula_input_records():
 return [{"formula_id":e.equation_id,"layer_id":e.layer_id,"family":e.family,"namespace":e.namespace,
  "source_document":e.source_document,"physical_pdf_page":e.pdf_page,"literal_expression":e.expression} for e in EQUATIONS]
def profile_formula(record):
 expression=record["literal_expression"]
 derivative=len(re.findall(r"(?:d|∂)\s*[^=/]+?\s*/\s*d[tτ]",expression))
 return {"formula_id":record["formula_id"],"layer_id":record["layer_id"],"family":record["family"],"namespace":record["namespace"],
  "source_document":record["source_document"],"physical_pdf_page":record["physical_pdf_page"],
  "expression_sha256":hashlib.sha256(expression.encode("utf-8")).hexdigest(),"expression_char_count":len(expression),
  "integral_symbol_count":expression.count("∫"),"derivative_notation_candidate_count":derivative,
  "logarithm_candidate_count":len(re.findall(r"log(?:₂|_2)?",expression)),
  "limit_candidate_count":len(re.findall(r"lim",expression)),
  "operator_presence":{op:(op in expression) for op in ("=","+","−","·","/","×")},
  "interpretation_status":"LEXICAL_ONLY","mathematical_validity":"NOT_ASSESSED"}
def run_formula_registry_batch(checkpoint_path,*,max_chunks=None,chunk_size=CHUNK_SIZE):
 records=formula_input_records()
 return run_batch(records,profile_formula,processor_id=PROCESSOR_ID,checkpoint_path=checkpoint_path,
  chunk_size=chunk_size,max_chunks=max_chunks)
def self_check():
 records=formula_input_records()
 with tempfile.TemporaryDirectory() as tmp:
  root=Path(tmp);paused=run_formula_registry_batch(root/"resumable.json",max_chunks=7)
  resumed=run_formula_registry_batch(root/"resumable.json")
  single=run_formula_registry_batch(root/"single.json")
  ids=[r["formula_id"] for r in resumed["outputs"]]
  expected=[r["formula_id"] for r in records]
  checks={"input_count":len(records),"output_count":len(resumed["outputs"]),"unique_output_ids":len(ids)==len(set(ids)),
   "ordered_id_match":ids==expected,"source_locator_coverage":all(r["source_document"] and r["physical_pdf_page"]>0 for r in resumed["outputs"]),
   "lexical_only":all(r["interpretation_status"]=="LEXICAL_ONLY" and r["mathematical_validity"]=="NOT_ASSESSED" for r in resumed["outputs"]),
   "pause_resume_equivalent":resumed["outputs"]==single["outputs"],
   "checkpoint_hash_deterministic":resumed["checkpoint_sha256"]==single["checkpoint_sha256"],
   "expected_chunk_count":resumed["completed_chunks"]==(len(records)+CHUNK_SIZE-1)//CHUNK_SIZE}
  return {"ok":all(checks.values()) and not paused["complete"] and resumed["complete"],
   "processor_id":PROCESSOR_ID,"chunk_size":CHUNK_SIZE,"input_count":len(records),"output_count":len(resumed["outputs"]),"pause_after_chunks":7,"pause_index":paused["next_index"],
   "resume_index":resumed["next_index"],"input_count":len(records),"output_count":len(resumed["outputs"]),
   "completed_chunks":resumed["completed_chunks"],
   "plan_sha256":sha256_json(records),"checkpoint_sha256":resumed["checkpoint_sha256"],
   "checks":checks,"interpretation":"LEXICAL_PROFILING_ONLY"}
def validate_formula_registry_batch_result(result=None):
 x=result if result is not None else self_check()
 errors=[]
 if x.get("ok") is not True:errors.append({"code":"BATCH_SELF_CHECK_FAILED"})
 if x.get("processor_id")!=PROCESSOR_ID:errors.append({"code":"PROCESSOR_ID_MISMATCH"})
 if x.get("chunk_size")!=CHUNK_SIZE:errors.append({"code":"CHUNK_SIZE_MISMATCH"})
 if x.get("pause_index")!=min(7*CHUNK_SIZE,len(EQUATIONS)):errors.append({"code":"PAUSE_CURSOR_MISMATCH"})
 if x.get("resume_index")!=len(EQUATIONS):errors.append({"code":"RESUME_CURSOR_MISMATCH"})
 if x.get("completed_chunks")!=(len(EQUATIONS)+CHUNK_SIZE-1)//CHUNK_SIZE:errors.append({"code":"CHUNK_COUNT_MISMATCH"})
 return {"validator":"agent-omega.formula-registry-batch-validation/0.3.55","ok":not errors,"error_count":len(errors),
  "formula_count":len(EQUATIONS),"chunk_count":x.get("completed_chunks"),"pause_index":x.get("pause_index"),
  "resume_index":x.get("resume_index"),"diagnostics":errors,
  "limitations":["The batch processor computes lexical fingerprints and notation counts only.","No formula type, units, derivation, mathematical validity or empirical validity is inferred."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--self-check",action="store_true");a=p.parse_args()
 x=self_check();r=validate_formula_registry_batch_result(x)
 print(json.dumps({**x,"validation":r},ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
