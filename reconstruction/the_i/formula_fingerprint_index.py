"""Deterministic literal formula fingerprint index v0.3.55.

Uses resumable batch processing to fingerprint all primary and supplemental
formula records without merging source corpora or asserting semantic identity.
"""
from __future__ import annotations
import argparse,hashlib,json,re,tempfile,unicodedata
from pathlib import Path
from .equation_registry import EQUATIONS
from .supplemental_source_corpus_registry import BASE as SUPPLEMENTAL
from .batch_processing import run_batch
PROCESSOR_ID="formula-fingerprint-index/0.3.55"
CHUNK_SIZE=50
def normalize_expression(expression:str)->str:
 return unicodedata.normalize("NFC",re.sub(r"\s+","",expression))
def source_plan():
 supplemental=json.loads(SUPPLEMENTAL.read_text(encoding="utf-8"))
 records=[]
 for e in EQUATIONS:
  records.append({"record_key":"ELEVEN_LAYER_PDFS:"+e.equation_id,"corpus_id":"ELEVEN_LAYER_PDFS",
   "formula_id":e.equation_id,"layer":e.layer_id,"family":e.family,"namespace":e.namespace,"source_section":e.source_section,"source_document":e.source_document,
   "physical_pdf_pages":[e.pdf_page],"expression":e.expression,"record_kind":"FORMULA"})
 for r in supplemental["records"]:
  if r["record_kind"]!="FORMULA":continue
  records.append({"record_key":r["corpus_id"]+":"+r["source_record_id"],"corpus_id":r["corpus_id"],
   "formula_id":r["source_record_id"],"layer":None,"family":r.get("family"),"namespace":r.get("namespace"),"source_section":r.get("source_section"),"source_document":r["source_document"],
   "physical_pdf_pages":r["physical_pdf_pages"],"expression":r["literal_expression"],"record_kind":"FORMULA"})
 return records,supplemental
def fingerprint_record(record):
 normalized=normalize_expression(record["expression"])
 return {"record_key":record["record_key"],"corpus_id":record["corpus_id"],
  "formula_id":record["formula_id"],"layer":record["layer"],"family":record.get("family"),"namespace":record.get("namespace"),"source_section":record.get("source_section"),
  "source_document":record["source_document"],"physical_pdf_pages":record["physical_pdf_pages"],
  "raw_expression_sha256":hashlib.sha256(record["expression"].encode("utf-8")).hexdigest(),
  "normalized_expression_sha256":hashlib.sha256(normalized.encode("utf-8")).hexdigest(),
  "literal_expression":record["expression"],"normalized_character_count":len(normalized),"semantic_identity":"UNKNOWN"}
def _groups(fingerprints):
 groups={}
 for row in fingerprints:groups.setdefault(row["normalized_expression_sha256"],[]).append(row)
 return [{"normalized_expression_sha256":h,"member_count":len(rows),
  "corpora":sorted({r["corpus_id"] for r in rows}),
  "members":[{"record_key":r["record_key"],"corpus_id":r["corpus_id"],"formula_id":r["formula_id"],"layer":r["layer"],"family":r.get("family"),"namespace":r.get("namespace"),"source_section":r.get("source_section"),"literal_expression":r["literal_expression"],"raw_expression_sha256":r["raw_expression_sha256"],
   "source_document":r["source_document"],"physical_pdf_pages":r["physical_pdf_pages"]} for r in rows]}
  for h,rows in sorted(groups.items()) if len(rows)>1]
def build_formula_fingerprint_index(*,pause_after_chunks=None):
 plan,supplemental=source_plan()
 with tempfile.TemporaryDirectory() as tmp:
  result=run_batch(plan,fingerprint_record,processor_id=PROCESSOR_ID,
   checkpoint_path=Path(tmp)/"fingerprint-checkpoint.json",chunk_size=CHUNK_SIZE,
   max_chunks=pause_after_chunks)
  if pause_after_chunks is not None and not result["complete"]:
   result=run_batch(plan,fingerprint_record,processor_id=PROCESSOR_ID,
    checkpoint_path=Path(tmp)/"fingerprint-checkpoint.json",chunk_size=CHUNK_SIZE)
 fingerprints=result["outputs"];groups=_groups(fingerprints)
 cross=[g for g in groups if len(g["corpora"])>1]
 internal=[g for g in groups if len(g["corpora"])==1 and g["corpora"][0]=="ELEVEN_LAYER_PDFS"]
 return {"schema_version":"agent-omega.formula-fingerprint-index/0.3.55",
  "status":"LITERAL_FINGERPRINTS_ONLY","processor_id":PROCESSOR_ID,"chunk_size":CHUNK_SIZE,
  "primary_formula_count":len(EQUATIONS),"supplemental_formula_count":supplemental["formula_record_count"],
  "state_assertion_excluded_count":supplemental["state_assertion_count"],
  "indexed_formula_count":len(fingerprints),"unique_fingerprint_count":len(set(r["normalized_expression_sha256"] for r in fingerprints)),
  "collision_group_count":len(groups),"collision_record_count":sum(g["member_count"] for g in groups),
  "cross_corpus_collision_group_count":len(cross),"primary_only_collision_group_count":len(internal),
  "batch_completed_chunks":result["completed_chunks"],"batch_checkpoint_sha256":result["checkpoint_sha256"],
  "records":fingerprints,"collision_groups":groups,
  "policy":["NFC normalization and whitespace removal only; mathematical glyphs, operators and expression order remain unchanged.",
   "Fingerprint collisions indicate identical normalized literal strings, not semantic or mathematical equivalence.",
   "Primary and supplemental source corpora remain separate; no record is merged or re-keyed.",
   "STATE_ASSERTION records are excluded from formula fingerprints.",
   "UNKNOWN semantic identity is preserved for every record."]}
def validate_formula_fingerprint_index(data=None):
 x=data if data is not None else build_formula_fingerprint_index()
 plan,supplemental=source_plan();errors=[];unknown=[];rows=x.get("records",[])
 expected={r["record_key"]:r for r in plan}
 ids=[r.get("record_key") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_FORMULA_RECORD_KEY"})
 if set(ids)!=set(expected):errors.append({"code":"FORMULA_RECORD_COVERAGE_MISMATCH"})
 for i,row in enumerate(rows):
  loc=f"records[{i}]";src=expected.get(row.get("record_key"))
  if not src:errors.append({"code":"UNKNOWN_FORMULA_RECORD","location":loc});continue
  if row.get("corpus_id")!=src["corpus_id"] or row.get("formula_id")!=src["formula_id"] or row.get("layer")!=src["layer"] or row.get("family")!=src.get("family") or row.get("namespace")!=src.get("namespace") or row.get("source_section")!=src.get("source_section") or row.get("source_document")!=src["source_document"] or row.get("physical_pdf_pages")!=src["physical_pdf_pages"]:errors.append({"code":"SOURCE_RECORD_IDENTITY_MISMATCH","location":loc})
  normalized=normalize_expression(src["expression"])
  if row.get("literal_expression")!=src["expression"]:errors.append({"code":"LITERAL_EXPRESSION_MUTATION","location":loc})
  if row.get("raw_expression_sha256")!=hashlib.sha256(src["expression"].encode("utf-8")).hexdigest():errors.append({"code":"RAW_EXPRESSION_HASH_MISMATCH","location":loc})
  if row.get("normalized_expression_sha256")!=hashlib.sha256(normalized.encode("utf-8")).hexdigest():errors.append({"code":"NORMALIZED_EXPRESSION_HASH_MISMATCH","location":loc})
  if row.get("normalized_character_count")!=len(normalized):errors.append({"code":"NORMALIZED_LENGTH_MISMATCH","location":loc})
  if row.get("semantic_identity")!="UNKNOWN":errors.append({"code":"SEMANTIC_IDENTITY_OVERCLAIM","location":loc})
  unknown.append({"code":"FORMULA_SEMANTICS_NOT_ESTABLISHED","location":loc})
 groups=_groups(rows)
 if x.get("collision_groups")!=groups:errors.append({"code":"COLLISION_GROUP_RECONSTRUCTION_MISMATCH"})
 cross=[g for g in groups if len(g["corpora"])>1]
 internal=[g for g in groups if len(g["corpora"])==1 and g["corpora"][0]=="ELEVEN_LAYER_PDFS"]
 expected_counts={"primary_formula_count":len(EQUATIONS),"supplemental_formula_count":supplemental["formula_record_count"],"state_assertion_excluded_count":supplemental["state_assertion_count"],"indexed_formula_count":len(plan),"unique_fingerprint_count":len(set(r["normalized_expression_sha256"] for r in rows)),"collision_group_count":len(groups),"collision_record_count":sum(g["member_count"] for g in groups),"cross_corpus_collision_group_count":len(cross),"primary_only_collision_group_count":len(internal),"batch_completed_chunks":(len(plan)+CHUNK_SIZE-1)//CHUNK_SIZE}
 for key,value in expected_counts.items():
  if x.get(key)!=value:errors.append({"code":"SUMMARY_COUNT_MISMATCH","field":key,"expected":value,"actual":x.get(key)})
 if x.get("processor_id")!=PROCESSOR_ID or x.get("chunk_size")!=CHUNK_SIZE:errors.append({"code":"BATCH_PROCESSOR_CONTRACT_MISMATCH"})
 if not re.fullmatch(r"[0-9a-f]{64}",x.get("batch_checkpoint_sha256","")):errors.append({"code":"BATCH_CHECKPOINT_FINGERPRINT_INVALID"})
 known=next((g for g in groups if {m["formula_id"] for m in g["members"]}>={"OMEGA.RATE","AGENT_OMEGA.OMEGA_PROCESS_RATE"}),None)
 if not known or len(known["corpora"])!=2:errors.append({"code":"KNOWN_CROSS_CORPUS_LITERAL_MATCH_MISSING"})
 if x.get("status")!="LITERAL_FINGERPRINTS_ONLY":errors.append({"code":"FALSE_SEMANTIC_RESOLUTION_STATE"})
 return {"validator":"agent-omega.formula-fingerprint-index-validation/0.3.55","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"indexed_formula_count":len(rows),
  "collision_group_count":len(groups),"cross_corpus_collision_group_count":len(cross),
  "batch_completed_chunks":x.get("batch_completed_chunks"),"diagnostics":errors+unknown,
  "limitations":["Hashes are exact-string fingerprints, not proof of semantic equivalence.","Source PDF hashes are maintained in the source manifest; this index does not re-hash PDF bytes.","No mathematical, dimensional or empirical validation is performed."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");p.add_argument("--collisions",action="store_true");p.add_argument("--pause-after-chunks",type=int);a=p.parse_args()
 x=build_formula_fingerprint_index(pause_after_chunks=a.pause_after_chunks);v=validate_formula_fingerprint_index(x)
 result={k:v for k,v in x.items() if k not in {"records","collision_groups"}}
 result["validation"]=v
 if a.collisions:
  result["collision_groups"]=x["collision_groups"]
 print(json.dumps(result if (a.summary or a.collisions) else {"index":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
