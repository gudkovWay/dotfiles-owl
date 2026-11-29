"""Source-bound local verification receipts shared by wt test/typecheck/finalize."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import time

SCHEMA = 1


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def receipt_dir(root: Path) -> Path:
    root = Path(root).resolve()
    directory = root / '.superpowers/verification'
    for path in (root / '.superpowers', directory):
        if path.is_symlink():
            raise RuntimeError('verification receipt directory must not be a symlink')
    directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    return directory



def command_identity(command: list[str], root: Path) -> list[str]:
    root = str(Path(root).resolve())
    return ['<report>' if item.startswith('--outputFile=') else item for item in command]

def environment_key(environment: dict[str, str]) -> str:
    return hashlib.sha256(json.dumps(dict(sorted(environment.items())), ensure_ascii=False).encode()).hexdigest()


def artifact_ok(root: Path, value: str, digest: str) -> bool:
    try:
        path = Path(value).resolve()
        allowed = path.is_relative_to(Path(root).resolve() / '.superpowers')
        return allowed and not Path(value).is_symlink() and sha256(Path(value)) == digest
    except (OSError, ValueError, TypeError):
        return False


def validate_proof(root: Path, proof: dict) -> bool:
    if not isinstance(proof, dict) or proof.get('exit') != 0:
        return False
    log, digest = proof.get('log'), proof.get('sha256')
    if not isinstance(log, str) or not isinstance(digest, str) or not artifact_ok(root, log, digest):
        return False
    report = proof.get('report')
    if report is None:
        return True
    report_digest = proof.get('report_sha256')
    return (isinstance(report, str) and isinstance(report_digest, str)
            and artifact_ok(root, report, report_digest))


def write_receipt(root: Path, kind: str, source_key: str, environment: dict[str, str],
                  checks: list[dict], policy: str | None = None) -> Path:
    if kind not in {'test', 'typecheck'} or not isinstance(source_key, str) or not checks:
        raise RuntimeError('verification receipt needs a kind, source key and checks')
    root = Path(root).resolve()
    normalized = []
    for item in checks:
        if (not isinstance(item, dict) or not isinstance(item.get('selection'), dict)
                or not validate_proof(root, item.get('proof', {}))):
            raise RuntimeError('verification receipt contains invalid check evidence')
        selection = dict(item['selection'])
        if isinstance(selection.get('command'), list):
            selection['command'] = command_identity(selection['command'], root)
        normalized.append({'selection': selection, 'proof': item['proof']})
    directory = receipt_dir(root)
    path = directory / f'{kind}-{time.time_ns()}.json'
    value = {'schema': SCHEMA, 'kind': kind, 'root': str(root), 'source_key': source_key,
             'policy': policy, 'environment_sha256': environment_key(environment),
             'status': 'passed', 'checks': normalized}
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    path.chmod(0o600)
    return path


def read_receipts(root: Path, source_key: str, environment: dict[str, str] | None = None,
                  policy: str | None = None) -> tuple[list[dict], list[str]]:
    root = Path(root).resolve()
    directory = root / '.superpowers/verification'
    if not directory.exists():
        return [], []
    if directory.is_symlink():
        raise RuntimeError('verification receipt directory must not be a symlink')
    expected_environment = environment_key(environment) if environment is not None else None
    valid, invalid = [], []
    for path in sorted(directory.glob('*.json')):
        if path.is_symlink():
            invalid.append(str(path))
            continue
        try:
            value = json.loads(path.read_text())
            if (value.get('schema') != SCHEMA or value.get('root') != str(root)
                    or value.get('source_key') != source_key or value.get('status') != 'passed'
                    or policy is not None and value.get('policy') != policy
                    or expected_environment is not None and value.get('environment_sha256') != expected_environment
                    or not isinstance(value.get('checks'), list) or not value['checks']):
                invalid.append(str(path))
                continue
            if any(not isinstance(item, dict) or not isinstance(item.get('selection'), dict)
                   or not validate_proof(root, item.get('proof', {})) for item in value['checks']):
                invalid.append(str(path))
                continue
            valid.append(value)
        except (OSError, ValueError, TypeError, KeyError):
            invalid.append(str(path))
    return valid, invalid


def flatten_checks(receipts: list[dict]) -> list[dict]:
    return [item for receipt in receipts for item in receipt['checks']]
