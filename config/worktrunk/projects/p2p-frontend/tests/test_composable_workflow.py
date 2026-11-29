#!/usr/bin/env python3
"""Regression tests for composable review/refactor and delivery stages."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import feature_finalize as f

from verification_receipt import read_receipts, receipt_dir, write_receipt


class ComposableWorkflowTests(unittest.TestCase):
    def test_review_stage_inputs_include_original_owner_context(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            for name in ('review-request.md', 'source.json', 'feature.diff', 'code-rules.md',
                         'review-context.json', 'preflight.json'):
                (run / name).write_text(name)
            paths = f.stage_inputs(run, 'review')
        self.assertEqual([path.name for path in paths[-2:]], ['review-context.json', 'preflight.json'])

    def test_refactor_stage_inputs_include_review_and_original_context(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            for name in ('refactor-request.md', 'source.json', 'feature.diff', 'code-rules.md',
                         'review-context.json', 'preflight.json', 'review.json'):
                (run / name).write_text(name)
            paths = f.stage_inputs(run, 'refactor')
        self.assertEqual([path.name for path in paths[-3:]], ['review-context.json', 'preflight.json', 'review.json'])

    def test_verification_receipt_is_bound_to_source_and_environment(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            log = receipt_dir(root) / 'test.log'
            log.write_text('passed')
            proof = {'command': ['wt', 'test'], 'exit': 0, 'log': str(log),
                     'sha256': __import__('hashlib').sha256(log.read_bytes()).hexdigest()}
            write_receipt(root, 'test', 'source-a', {'NODE_ENV': 'test'},
                          [{'selection': {'name': 'test-0', 'command': ['wt', 'test']},
                            'proof': proof}])
            valid, invalid = read_receipts(root, 'source-a', {'NODE_ENV': 'test'})
            self.assertEqual(len(valid), 1)
            self.assertEqual(invalid, [])
            self.assertEqual(read_receipts(root, 'source-b', {'NODE_ENV': 'test'})[0], [])
            log.write_text('mutated')
            self.assertEqual(read_receipts(root, 'source-a', {'NODE_ENV': 'test'})[0], [])

    def test_model_config_is_selected_per_stage_without_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / 'models.toml'
            config.write_text(
                'schema = 1\n'
                '[defaults]\n'
                'thinking = "high"\n'
                'service_tier = "priority"\n'
                'fallback = false\n'
                '[review]\n'
                'model = "openai-codex/gpt-6.2-sol"\n'
                '[refactor]\n'
                'model = "deepseek/deepseek-coder"\n'
            )
            with patch.object(f, 'MODEL_CONFIG', config):
                self.assertEqual(f.load_model_config('review')['model'], 'openai-codex/gpt-6.2-sol')
                self.assertEqual(f.load_model_config('refactor')['model'], 'deepseek/deepseek-coder')
                self.assertFalse(f.load_model_config('refactor')['fallback'])

    def test_base_finalize_does_not_request_delivery(self):
        self.assertFalse(f.delivery_requested(False, None, None, None))
        self.assertTrue(f.delivery_requested(True, None, None, None))
        self.assertTrue(f.delivery_requested(False, 42, None, None))


if __name__ == '__main__':
    unittest.main()
