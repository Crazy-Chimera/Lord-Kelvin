"""Repository-wide reference impact audit for duplicate registry candidates v0.3.62."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
BASE=Path(__file__).with_name("formula_registry_input_overlap_audit_v0.3.59.json")
EXTENSIONS={".py",".json",".md",".yml",".yaml",".txt",".toml",".sh"}
EXCLUDED={".git","__pycache__",".venv","venv","node_modules"}
def _category(rel):
 p=Path(rel);name=p.name.lower()
 if p.parts[:2]==("reconstruction","tests"):return "TEST_FIXTURE"
 if p.parts[:2]==("reconstruction","the_i") and (name.startswith("appendix_b_") or name=="equation_registry.py"):return "SOURCE_DEFINITION"
 if "profile_parameter_registry" in name or "runtime" in p.parts:return "PROFILE_OR_RUNTIME_BINDING"
 if "reports" in p.parts or any(t in name for t in ("audit","matrix","proposal","crosswalk","collision")):return "AUDIT_ARTIFACT"
 if p.suffix==".md":return "DOCUMENTATION"
 return "OTHER"
def build_candidate_reference_impact_audit():
 source=json.loads(BASE.read_text(encoding="utf-8"))
 candidate_ids=sorted({fid for r in source["records"] for a in r["formula_origins"] for fid in [a["formula_id"]]})
 refs={fid:[] for fid in candidate_ids};file_hashes={}
 for path in sorted(ROOT.rglob("*")):
  if not path.is_file() or path.suffix.lower() not in EXTENSIONS:continue
  rel=path.relative_to(ROOT)
  if any(part in EXCLUDED for part in rel.parts):continue
  try:raw=path.read_bytes();text=raw.decode("utf-8")
  except (OSError,UnicodeDecodeError):continue
  digest=hashlib.sha256(raw).hexdigest();file_hashes[rel.as_posix()]=digest
  for line_no,line in enumerate(text.splitlines(),1):
   for fid in candidate_ids:
    count=line.count(fid)
    if count:
     refs[fid].append({"path":rel.as_posix(),"line":line_no,"occurrence_count":count,
      "category":_category(rel.as_posix()),"reference_kind":"FULL_FORMULA_ID_LITERAL","matched_token":fid,
      "file_sha256":digest,"snippet":line.strip()[:400]})
 for cluster in source["records"]:
  for origin in cluster["formula_origins"]:
   fid=origin["formula_id"];module=Path(origin["source_module"])
   module_path=(ROOT/module if module.parts and module.parts[0]=="reconstruction" else ROOT/"reconstruction"/"the_i"/module.name)
   if not module_path.is_file():continue
   raw=module_path.read_bytes();module_text=raw.decode("utf-8");digest=hashlib.sha256(raw).hexdigest()
   local_id=fid.split(".",1)[-1]
   import re
   pattern=re.compile(r"(?<![A-Za-z0-9_])"+re.escape(local_id)+r"(?![A-Za-z0-9_])")
   for line_no,line in enumerate(module_text.splitlines(),1):
    count=len(pattern.findall(line))
    if count:
     refs[fid].append({"path":module_path.relative_to(ROOT).as_posix(),"line":line_no,"occurrence_count":count,
      "category":"SOURCE_DEFINITION","reference_kind":"SOURCE_MODULE_LOCAL_ID","matched_token":local_id,
      "file_sha256":digest,"snippet":line.strip()[:400]})
 rows=[]
 for fid in candidate_ids:
  occurrences=refs[fid];categories={}
  for o in occurrences:categories[o["category"]]=categories.get(o["category"],0)+o["occurrence_count"]
  rows.append({"formula_id":fid,"reference_occurrence_count":sum(o["occurrence_count"] for o in occurrences),
   "reference_file_count":len({o["path"] for o in occurrences}),
   "category_occurrence_counts":dict(sorted(categories.items())),
   "references":occurrences,"reference_status":"REFERENCES_INDEXED",
   "removal_impact":"NOT_DECIDED"})
 return {"schema_version":"agent-omega.candidate-reference-impact-audit/0.3.62",
  "status":"REFERENCE_IMPACT_ONLY","repository_root":"REPOSITORY_ROOT",
  "candidate_formula_count":len(candidate_ids),"scanned_file_count":len(file_hashes),\n  "referenced_file_count":len({o["path"] for refs_for_id in refs.values() for o in refs_for_id}),
  "reference_occurrence_count":sum(r["reference_occurrence_count"] for r in rows),
  "category_occurrence_counts":{k:sum(r["category_occurrence_counts"].get(k,0) for r in rows) for k in sorted({c for r in rows for c in r["category_occurrence_counts"]})},
  "candidates":rows,"policy":["Literal text references are not necessarily executable dependencies.","SOURCE_DEFINITION, TEST_FIXTURE, AUDIT_ARTIFACT and DOCUMENTATION references are distinguished from profile/runtime references.",
   "No formula ID is removed, renamed, aliased or re-keyed.","Removal impact remains NOT_DECIDED pending human review."]}
def validate_candidate_reference_impact_audit(data=None):
 x=data if data is not None else build_candidate_reference_impact_audit()
 expected=build_candidate_reference_impact_audit();errors=[];unknown=[];rows=x.get("candidates",[])
 exp={r["formula_id"]:r for r in expected["candidates"]};ids=[r.get("formula_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_CANDIDATE_FORMULA_ID"})
 if set(ids)!=set(exp):errors.append({"code":"CANDIDATE_FORMULA_COVERAGE_MISMATCH"})
 for i,r in enumerate(rows):
  loc=f"candidates[{i}]";src=exp.get(r.get("formula_id"))
  if not src:errors.append({"code":"UNKNOWN_CANDIDATE_FORMULA","location":loc});continue
  for key in ("reference_occurrence_count","reference_file_count","category_occurrence_counts","references"):
   if r.get(key)!=src.get(key):errors.append({"code":"REFERENCE_IMPACT_MISMATCH","location":loc,"field":key})
  if r.get("reference_status")!="REFERENCES_INDEXED" or r.get("removal_impact")!="NOT_DECIDED":errors.append({"code":"REMOVAL_DECISION_OVERCLAIM","location":loc})
  for j,ref in enumerate(r.get("references",[])):
   path=ROOT/ref["path"]
   if not path.is_file():errors.append({"code":"REFERENCE_FILE_MISSING","location":f"{loc}.references[{j}]"})
   if ref.get("line",0)<1 or ref.get("occurrence_count",0)<1:errors.append({"code":"REFERENCE_LOCATOR_INVALID","location":f"{loc}.references[{j}]"})
   if ref.get("matched_token") not in ref.get("snippet",""):errors.append({"code":"REFERENCE_SNIPPET_MISSING_MATCHED_TOKEN","location":f"{loc}.references[{j}]"})
   if not isinstance(ref.get("file_sha256"),str) or len(ref["file_sha256"])!=64:errors.append({"code":"REFERENCE_FILE_HASH_INVALID","location":f"{loc}.references[{j}]"})
  unknown.append({"code":"REMOVAL_IMPACT_REQUIRES_HUMAN_REVIEW","location":loc})
 cats={k:sum(r["category_occurrence_counts"].get(k,0) for r in rows) for k in sorted({c for r in rows for c in r["category_occurrence_counts"]})}
 if x.get("candidate_formula_count")!=len(rows) or x.get("reference_occurrence_count")!=sum(r["reference_occurrence_count"] for r in rows) or x.get("scanned_file_count")!=expected["scanned_file_count"] or x.get("referenced_file_count")!=expected["referenced_file_count"]:errors.append({"code":"REFERENCE_IMPACT_SUMMARY_MISMATCH"})
 if x.get("category_occurrence_counts")!=cats:errors.append({"code":"CATEGORY_OCCURRENCE_COUNT_MISMATCH"})
 if x.get("status")!="REFERENCE_IMPACT_ONLY":errors.append({"code":"FALSE_REMEDIATION_STATE"})
 return {"validator":"agent-omega.candidate-reference-impact-validation/0.3.62","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"candidate_formula_count":len(rows),
  "scanned_file_count":x.get("scanned_file_count"),"referenced_file_count":x.get("referenced_file_count"),"reference_occurrence_count":sum(r.get("reference_occurrence_count",0) for r in rows),
  "category_occurrence_counts":cats,"diagnostics":errors+unknown,
  "limitations":["Textual reference counts are not dependency-graph reachability.","A path/snippet match does not establish that the referenced ID is loaded at runtime.","No deletion or canonicalization decision is made."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_candidate_reference_impact_audit();v=validate_candidate_reference_impact_audit(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="candidates"},"validation":v} if a.summary else {"audit":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
