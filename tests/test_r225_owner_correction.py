"""Offline regression checks for the concrete R225 selection correction."""
import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from audit_portfolio_integrity import audit


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


class OwnerCorrection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.decision = read('catalog/decisions/2026-12-09-r225-owner-selection-correction.json')
        cls.paths = cls.decision['canonical_paths']
        cls.catalog = read(cls.paths['catalog'])
        cls.rows = {r['repo_id']: r for r in cls.catalog['items']}

    def test_overlay_replays_without_unrelated_row_changes(self):
        previous = read(self.decision['prior_paths']['catalog'])
        items = copy.deepcopy(previous['items'])
        index = {r['repo_id']: r for r in items}
        overlay = read(self.paths['overlay'])
        for op in overlay['replacement_operations']:
            self.assertEqual(index[op['repo_id']]['portfolio_decision'], op['from_decision'])
            self.assertEqual(index[op['repo_id']]['risk_tier'], op['from_tier'])
            index[op['repo_id']].update(op['set_fields'])
        for op in overlay['metadata_operations']:
            for key, value in op['expected_prior'].items():
                self.assertEqual(index[op['repo_id']][key], value)
            index[op['repo_id']].update(op['set_fields'])
        items.extend(overlay['additions'])
        self.assertEqual(items, self.catalog['items'])
        self.assertEqual((len(items), sum(r['portfolio_decision'] in ('select', 'conditional') for r in items)), (312, 239))

    def test_owner_selected_excluded_and_dependency_scopes(self):
        for rid in self.decision['added_repo_ids']:
            self.assertEqual(self.rows[rid]['portfolio_decision'], 'conditional')
        for rid in self.decision['excluded_repo_ids']:
            self.assertEqual(self.rows[rid]['portfolio_decision'], 'excluded')
            self.assertFalse(self.rows[rid]['physical_file_deletion_authorized'])
        for rid in self.decision['restored_conditional_repo_ids']:
            self.assertEqual(self.rows[rid]['portfolio_decision'], 'conditional')
            self.assertEqual(self.rows[rid]['parameter_gate']['status'], 'UNVERIFIED_BLOCK_FINAL_LOCK')
        for item in self.decision['dependency_only']:
            row = self.rows[item['repo_id']]
            self.assertEqual(row['portfolio_role'], 'dependency_only')
            self.assertIs(row['standalone_selected'], False)
            self.assertEqual(row['required_by'], item['required_by'])

    def test_qwen_full_scope_and_exact_old_parent(self):
        m = read(self.paths['qwen_manifest'])
        q, a = m['qwen'], m['atomic']
        self.assertEqual(len(q['full_original_file_scope']), 55)
        self.assertEqual(sum(f['bytes'] for f in q['full_original_file_scope']), 113675734170)
        self.assertEqual(q['parameter_evidence']['BF16_tensor_elements'], 56823261808)
        self.assertNotEqual(q['revision_sha'], a['primary_edit']['exact_parent_revision_sha'])
        mapping = a['exact_parent_reuse_map']
        self.assertEqual(len(mapping), 55)
        self.assertEqual(sum(f['publisher_identical_to_current_original'] for f in mapping), 51)
        delta = sum(f['bytes'] for f in mapping if not f['publisher_identical_to_current_original'])
        self.assertEqual(delta, 9750081338)
        compact = a['minimal_delta_profile']
        self.assertEqual(sum(f['bytes'] for f in compact['files']), 107321805)
        self.assertEqual(delta + compact['reference_bytes'], 9857403143)
        self.assertFalse(a['primary_edit']['local_reconstruction_verified'])
        self.assertTrue(a['merged_original_alternative']['not_selected_in_addition_by_default'])

    def test_majorana_is_explicit_parent_profile_and_not_lossless_claim(self):
        m = read(self.paths['majorana_manifest'])
        row = self.rows['thinkingmachines/Inkling-2-Mini']
        profile = next(p for p in row['preservation_profiles'] if p['repo_id'] == m['repo_id'])
        self.assertNotIn('SyzygyResearch/Majorana-1', self.rows)
        self.assertEqual(len(m['selected_files']), 43)
        self.assertEqual(sum(f['bytes'] for f in m['selected_files']), 5617936399)
        self.assertEqual(profile['publisher_selected_source_bytes'], m['selected_source_reference_bytes'])
        self.assertIs(profile['independently_trained_state'], False)
        self.assertIs(profile['lossless_original_reconstruction_verified'], False)
        self.assertIs(profile['original_parent_selection_retained'], True)
        parent_manifest = (ROOT / row['source_manifest_path']).read_text(encoding='utf-8')
        self.assertIn(profile['parent_main_weight_sha256'], parent_manifest)
        self.assertIn(profile['parent_mtp_weight_sha256'], parent_manifest)

    def test_specialist_sources_and_no_variant_inflation(self):
        m = read(self.paths['specialist_manifest'])
        models = {r['repo_id']: r for r in m['models']}
        self.assertEqual(len(models), 6)
        for model in models.values():
            self.assertEqual(sum(f['bytes'] for f in model['selected_files']), model['source_reference_bytes'])
            self.assertRegex(model['revision_sha'], r'^[0-9a-f]{40}$')
            for file in model['selected_files']:
                self.assertGreater(file['bytes'], 0)
                self.assertRegex(file['git_blob_sha1'], r'^[0-9a-f]{40}$')
                if file.get('sha256'):
                    self.assertRegex(file['sha256'], r'^[0-9a-f]{64}$')
        dpdf = models['Ceva-IP/DPDFNet']
        self.assertEqual(dpdf['selected_variant'], 'dpdfnet2_48khz_hr')
        weights = [f for f in dpdf['selected_files'] if f['path'].endswith('.pth')]
        self.assertEqual(len(weights), 1)
        self.assertEqual(weights[0]['sha256'], 'f4eb984dc80d66d6e417a8d6ad8855b4fd0b559452db1e68950f028234109d5c')
        self.assertEqual(sum(f['bytes'] for f in dpdf['selected_code_files']), dpdf['code_reference_bytes'])
        self.assertEqual(self.rows['datalab-to/indra-ocr']['parameter_gate']['total_parameters'], None)
        self.assertEqual(self.rows['Qwen/Qwen3-Reranker-0.6B']['portfolio_decision'], 'excluded')

    def test_acquisition_history_and_approvals_not_fabricated(self):
        for path, expected in self.decision['unchanged_file_sha256'].items():
            # These snapshots document this correction; later legitimate receipt or
            # authorization updates should update CURRENT, not rewrite R225 evidence.
            historical_base = read(self.paths['catalog'])['revision_id']
            if read('catalog/CURRENT.json')['revision_id'] == historical_base:
                self.assertEqual(hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), expected)
        self.assertEqual(self.decision['facts']['model_payload_downloaded_bytes'], 0)
        self.assertEqual(self.decision['facts']['physical_files_deleted'], 0)
        for rid in self.decision['facts']['historical_verified_receipts_reconciled_without_new_transfer']:
            self.assertTrue(self.rows[rid]['historical_acquisition_reported_verified'])
            self.assertTrue(self.rows[rid]['no_retransfer_until_owner_local_hash_and_scope_check'])
            self.assertFalse(self.rows[rid]['model_payload_fetched'])

    def test_current_portfolio_and_owner_contract_agree(self):
        self.assertEqual(audit(ROOT)['errors'], [])


if __name__ == '__main__':
    unittest.main()
