import importlib.util

import pytest

from covgen.io import ROOT, digest, read_json, write_json
from test_analysis import _fixture


def test_evidence_can_be_reaggregated_without_copying_secrets(tmp_path):
    spec = importlib.util.spec_from_file_location('export_evidence', ROOT / 'scripts/export_evidence.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    source, destination = tmp_path / 'runs', tmp_path / 'evidence'
    _fixture(source, 'direct')
    _fixture(source, 'guided')
    (source / '.env').write_text('TEST_SECRET=must-stay-private')
    write_json(source / 'api-usage.json', {'not': 'part of the evidence allowlist'})
    module.export(source, destination)
    manifest = read_json(destination / 'evidence_manifest.json')
    assert all(digest(destination / name) == value for name, value in manifest['files'].items())
    assert not (destination / '.env').exists()
    assert not (destination / 'api-usage.json').exists()
    assert read_json(destination / 'analysis/summary.json')['paired_deltas'][0]['branch_coverage_delta'] == 50
    with pytest.raises(ValueError, match='never overwritten'):
        module.export(source, destination)
