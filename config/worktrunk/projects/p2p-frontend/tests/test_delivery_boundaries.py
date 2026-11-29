#!/usr/bin/env python3
"""Delivery boundary regressions: push publication is not PSC provisioning."""
import importlib.machinery
import importlib.util
import sys
from pathlib import Path
import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader('stand_module', str(ROOT / 'stand'))
spec = importlib.util.spec_from_loader(loader.name, loader)
stand = importlib.util.module_from_spec(spec)
loader.exec_module(stand)

ship_loader = importlib.machinery.SourceFileLoader('ship_module', str(ROOT / 'ship'))
ship_spec = importlib.util.spec_from_loader(ship_loader.name, ship_loader)
ship = importlib.util.module_from_spec(ship_spec)
ship_loader.exec_module(ship)


class PushBoundaryTests(unittest.TestCase):
    def test_branch_push_does_not_call_stand_ensure(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            branch = 'DEV-capitalism-slave-boundary'

            class Worktree:
                def __init__(self):
                    self.marker = root / 'batch-marker'
                    self.root = root
                    self.branch = branch

                def stable(self):
                    pass

                def clean(self):
                    pass

            class Subject:
                def __init__(self):
                    self.worktree = Worktree()
                    self.root = root
                    self.branch = branch
                def plan(self):
                    return {'eligible': True, 'roles': ['admin'], 'branch': branch, 'sha': 'a' * 40}

                def result(self, plan, status, pipeline=None):
                    return {**plan, 'status': status}

                def ensure(self):
                    raise AssertionError('push must not provision PSC stand')

            completed = subprocess.CompletedProcess(['git', 'push'], 0, stdout='', stderr='')
            with patch.object(stand, 'Stand', return_value=Subject()), \
                    patch.object(stand.batch, 'push_args', return_value=('origin', branch, [])), \
                    patch.object(stand.batch, 'git', return_value='git@gitlab.psclp.org:common/frontend/frontend'), \
                    patch.object(stand.subprocess, 'run', return_value=completed):
                result = stand.publish(root, [branch])

        self.assertEqual(result['status'], 'publication-only')
        self.assertEqual(result['stand'], 'not-requested')
        self.assertTrue(result['push_succeeded'])


    def test_stand_cli_requires_explicit_plan_or_ensure(self):
        with patch.object(sys, 'argv', ['stand', 'push']):
            with self.assertRaises(SystemExit):
                stand.main()

    def test_ship_publishes_and_opens_mr_without_stand_or_ci(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(['git', '-C', str(root), 'init', '-q'], check=True)
            subprocess.run(['git', '-C', str(root), 'config', 'user.email', 'test@example.invalid'], check=True)
            subprocess.run(['git', '-C', str(root), 'config', 'user.name', 'Test'], check=True)
            (root / 'a.ts').write_text('feature\n')
            subprocess.run(['git', '-C', str(root), 'add', 'a.ts'], check=True)
            subprocess.run(['git', '-C', str(root), 'commit', '-qm', 'feature'], check=True)
            subprocess.run(['git', '-C', str(root), 'branch', '-m', 'DEV-capitalism-slave-ship'], check=True)
            calls = []
            completed = subprocess.CompletedProcess([], 0, stdout='', stderr='')
            original_run = subprocess.run
            def run(command, **kwargs):
                if command and command[0] == 'git':
                    return original_run(command, **kwargs)
                calls.append(command)
                return completed
            original = os.getcwd()
            try:
                os.chdir(root)
                with patch.object(ship.subprocess, 'run', side_effect=run), \
                        patch('feature_finalize.find_mr', side_effect=[None, {'iid': 42, 'web_url': 'https://forge.invalid/mr/42'}]):
                    with patch.object(sys, 'argv', ['ship']):
                        ship.main()
            finally:
                os.chdir(original)
        flattened = ' '.join(' '.join(command) for command in calls)
        self.assertIn('wt push', flattened)
        self.assertIn('wt mr -- create', flattened)
        self.assertNotIn('stand', flattened)
        self.assertNotIn('wait-ci', flattened)

if __name__ == '__main__':
    unittest.main()
