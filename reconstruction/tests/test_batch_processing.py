import json, tempfile, unittest
from pathlib import Path
from the_i.batch_processing import run_batch, validate_checkpoint

class ResumableBatchProcessingTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.path=Path(self.tmp.name)/"state"/"checkpoint.json"
        self.records=[{"id":i,"value":i*3} for i in range(11)]
        self.processor=lambda r:{"id":r["id"],"result":r["value"]+7}
    def tearDown(self): self.tmp.cleanup()
    def test_pause_resume_equals_single_pass(self):
        first=run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3,max_chunks=2)
        resumed=run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3)
        single=run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path.parent/"single.json",chunk_size=3)
        self.assertFalse(first["complete"]); self.assertTrue(resumed["complete"])
        self.assertEqual(resumed["outputs"],single["outputs"]); self.assertEqual(resumed["checkpoint_sha256"],single["checkpoint_sha256"])
    def test_zero_chunk_call_reports_zero_new_records(self):
        paused=run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3,max_chunks=0)
        self.assertFalse(paused["complete"]); self.assertEqual(paused["next_index"],0)
        self.assertEqual(paused["processed_this_call"],0)
        done=run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3)
        again=run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3)
        self.assertTrue(done["complete"]); self.assertEqual(again["processed_this_call"],0)
    def test_chunk_boundaries_are_bound_to_chunk_size(self):
        from the_i.batch_processing import seal_checkpoint
        run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3,max_chunks=1)
        state=json.loads(self.path.read_text())
        state["chunks"][0]["end"]=2
        state["outputs"]=state["outputs"][:2]
        state["next_index"]=2
        state["chunks"][0]["output_sha256"]=__import__("the_i.batch_processing",fromlist=["sha256_json"]).sha256_json(state["outputs"])
        state["chunks"][0]["chunk_sha256"]=__import__("the_i.batch_processing",fromlist=["sha256_json"]).sha256_json({k:v for k,v in state["chunks"][0].items() if k!="chunk_sha256"})
        state["chain_head"]=state["chunks"][0]["chunk_sha256"]
        state=seal_checkpoint(state)
        self.assertIn("CHUNK_SIZE_BOUNDARY_INVALID",validate_checkpoint(state,self.records,"unit/1",3)["errors"])
    def test_boolean_sizes_are_rejected(self):
        with self.assertRaises(ValueError): run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=True)
        with self.assertRaises(ValueError): run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=2,max_chunks=True)
    def test_failure_preserves_last_committed_chunk(self):
        calls={"n":0}
        def flaky(record):
            calls["n"]+=1
            if calls["n"]==5: raise RuntimeError("simulated failure")
            return self.processor(record)
        with self.assertRaises(RuntimeError): run_batch(self.records,flaky,processor_id="flaky/1",checkpoint_path=self.path,chunk_size=2)
        saved=json.loads(self.path.read_text()); self.assertEqual(saved["next_index"],4)
        self.assertTrue(validate_checkpoint(saved,self.records,"flaky/1",2)["ok"])
        self.assertTrue(run_batch(self.records,self.processor,processor_id="flaky/1",checkpoint_path=self.path,chunk_size=2)["complete"])
    def test_changed_input_rejected(self):
        run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3,max_chunks=1)
        changed=list(self.records); changed[0]={"id":0,"value":999}
        with self.assertRaisesRegex(ValueError,"INPUT_PLAN_MISMATCH"): run_batch(changed,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3)
    def test_changed_processor_and_chunk_size_rejected(self):
        run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3,max_chunks=1)
        with self.assertRaisesRegex(ValueError,"PROCESSOR_ID_MISMATCH"): run_batch(self.records,self.processor,processor_id="unit/2",checkpoint_path=self.path,chunk_size=3)
        with self.assertRaisesRegex(ValueError,"CHUNK_SIZE_MISMATCH"): run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=4)
    def test_tampering_rejected(self):
        run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3,max_chunks=1)
        state=json.loads(self.path.read_text()); state["outputs"][0]["result"]=-1
        self.assertFalse(validate_checkpoint(state,self.records,"unit/1",3)["ok"])
        self.path.write_text(json.dumps(state))
        with self.assertRaisesRegex(ValueError,"integrity validation failed"): run_batch(self.records,self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3)
    def test_empty_input_is_valid(self):
        result=run_batch([],self.processor,processor_id="unit/1",checkpoint_path=self.path,chunk_size=3)
        self.assertTrue(result["complete"]); self.assertEqual(result["outputs"],[])
if __name__=="__main__": unittest.main()
