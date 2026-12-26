"""Corroborate candidate formula aliases against source-page excerpts v0.3.47."""
from __future__ import annotations
import argparse,hashlib,json,re
from pathlib import Path
from .equation_registry import EQUATIONS
from .parameter_provenance_audit import _key
from .formula_binding_reconciliation import BASE as BINDING_PROPOSAL
EVIDENCE=Path(__file__).with_name("source_page_binding_evidence_v0.3.47.json")
PARAMS=Path(__file__).with_name("profile_parameter_registry_proposal.json")
def _compact(s): return re.sub(r"\s+","",s)
def build_source_page_binding_audit():
 evidence=json.loads(EVIDENCE.read_text(encoding="utf-8"))
 proposal=json.loads(BINDING_PROPOSAL.read_text(encoding="utf-8"))
 params={_key(r):r for r in json.loads(PARAMS.read_text(encoding="utf-8"))["records"]}
 eqs={e.equation_id:e for e in EQUATIONS}
 rows=[]
 for item in evidence["records"]:
  eq=eqs.get(item["formula_id"])
  linked=[params.get(k) for k in item["parameter_keys"]]
  rows.append({"formula_id":item["formula_id"],"parameter_keys":item["parameter_keys"],
   "source_document":item["source_document"],"physical_pdf_page":item["physical_pdf_page"],
   "pdf_sha256":item["pdf_sha256"],"source_excerpt":item["source_excerpt"],
   "scope_note":item.get("scope_note",""),
   "registry_expression":eq.expression if eq else None,
   "source_locator_match":bool(eq and eq.source_document==item["source_document"] and eq.pdf_page==item["physical_pdf_page"]),
   "excerpt_correspondence":bool(eq and _compact(item["source_excerpt"]) in _compact(eq.expression)),
   "parameter_glyphs":{k:(p.get("glyph") if p else None) for k,p in zip(item["parameter_keys"],linked)},
   "glyphs_present":{k:bool(p and p.get("glyph") and p["glyph"] in (eq.expression if eq else "")) for k,p in zip(item["parameter_keys"],linked)},
   "candidate_alias_status":next((r["status"] for r in proposal["records"] if r["parameter_key"] in item["parameter_keys"]),"MISSING"),
   "approved":False,"semantic_status":"NOT_ESTABLISHED"})
 return {"schema_version":"agent-omega.source-page-binding-audit/0.3.47",
  "status":"SOURCE_EXCERPT_CORROBORATION_ONLY","evidence_record_count":len(rows),
  "parameter_coverage_count":sum(len(r["parameter_keys"]) for r in rows),
  "rows":rows,"limitations":["Recorded SHA-256 values were computed from mounted project-uploaded PDFs; repository CI does not independently hash source PDFs.",
   "Whitespace-insensitive excerpt correspondence does not prove semantic equivalence.",
   "No alias is approved; no mathematical or empirical validation is performed."]}
def validate_source_page_binding_audit(data=None):
 x=data if data is not None else build_source_page_binding_audit()
 errors=[];unknown=[];rows=x.get("rows",[])
 proposal=json.loads(BINDING_PROPOSAL.read_text(encoding="utf-8"))
 expected={r["parameter_key"] for r in proposal["records"] if r["status"]=="CANDIDATE_ALIAS_REQUIRES_REVIEW"}
 covered=[]
 for i,r in enumerate(rows):
  loc=f"rows[{i}]";covered.extend(r.get("parameter_keys",[]))
  if not re.fullmatch(r"[0-9a-f]{64}",r.get("pdf_sha256","")):errors.append({"code":"INVALID_PDF_SHA256","location":loc})
  if not r.get("source_locator_match"):errors.append({"code":"SOURCE_LOCATOR_NOT_CORROBORATED","location":loc})
  if not r.get("excerpt_correspondence"):errors.append({"code":"SOURCE_EXCERPT_NOT_IN_REGISTRY_EXPRESSION","location":loc})
  if r.get("candidate_alias_status")!="CANDIDATE_ALIAS_REQUIRES_REVIEW":errors.append({"code":"CANDIDATE_ALIAS_STATUS_MISMATCH","location":loc})
  if r.get("approved") is not False or r.get("semantic_status")!="NOT_ESTABLISHED":errors.append({"code":"UNSUPPORTED_SEMANTIC_APPROVAL","location":loc})
  if not all(r.get("glyphs_present",{}).values()):errors.append({"code":"PARAMETER_GLYPH_NOT_PRESENT","location":loc})
  unknown.append({"code":"SEMANTIC_BINDING_REMAINS_UNRESOLVED","location":loc})
 if len(covered)!=len(set(covered)):errors.append({"code":"DUPLICATE_PARAMETER_COVERAGE"})
 if set(covered)!=expected:errors.append({"code":"CANDIDATE_PARAMETER_COVERAGE_MISMATCH"})
 if x.get("evidence_record_count")!=len(rows):errors.append({"code":"EVIDENCE_COUNT_MISMATCH"})
 if x.get("parameter_coverage_count")!=len(covered):errors.append({"code":"PARAMETER_COVERAGE_COUNT_MISMATCH"})
 return {"validator":"agent-omega-source-page-binding-validation/0.3.47","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"evidence_record_count":len(rows),
  "parameter_coverage_count":len(covered),"diagnostics":errors+unknown,
  "limitations":["Source excerpts corroborate transcription only; UNKNOWN is not PASS."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_source_page_binding_audit();v=validate_source_page_binding_audit(x)
 print(json.dumps({k:v for k,v in x.items() if k!="rows"} if a.summary else v,ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
