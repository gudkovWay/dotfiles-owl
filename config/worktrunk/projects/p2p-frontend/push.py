#!/usr/bin/env python3
"""Publish the owned branch only; PSC stand provisioning is wt stand -- --ensure."""
import importlib.machinery
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
loader = importlib.machinery.SourceFileLoader('wt_push_stand', str(HERE / 'stand'))
spec = importlib.util.spec_from_loader(loader.name, loader)
stand = importlib.util.module_from_spec(spec)
loader.exec_module(stand)


if __name__ == '__main__':
    try:
        result = stand.publish(Path.cwd(), sys.argv[1:])
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    except (stand.Refused, stand.batch.Refused, OSError, ValueError, subprocess.SubprocessError) as error:
        print(json.dumps({'status': 'refused', 'reason': str(error),
                          'push_succeeded': getattr(error, 'published', False),
                          'stand_health_verified': False}, ensure_ascii=False))
        raise SystemExit(1)
