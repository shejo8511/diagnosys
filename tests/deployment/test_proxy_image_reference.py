"""Command-level fail-closed coverage; unit tests never invoke Docker."""
import importlib.util
import json
from pathlib import Path
import re
import subprocess

import pytest


ROOT = Path(__file__).resolve().parents[2]
EXPECTED = 'docker.io/library/nginx@sha256:dc5069ad14f19660b141b21236140b91656bf89bbc3e2417c70ae650cd66104c'


@pytest.fixture
def proxy(monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(ROOT / 'scripts'))
    monkeypatch.setenv('NGINX_IMAGE_REFERENCE', 'untrusted.invalid/not-approved:latest')
    spec = importlib.util.spec_from_file_location('canonical_proxy_under_test', ROOT / 'scripts/validate_proxy.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    (tmp_path / 'frontend/dist').mkdir(parents=True)
    (tmp_path / 'frontend/dist/index.html').write_text('<html>synthetic build</html>')
    monkeypatch.setattr(module, 'ROOT', tmp_path)
    return module


def image_metadata(repo_digest=EXPECTED):
    return {'RepoDigests': [repo_digest], 'Id': 'sha256:' + '1' * 64,
            'Os': 'linux', 'Architecture': 'amd64'}


def test_executable_reference_is_single_canonical_constant_and_not_environment_override(proxy):
    assert proxy.NGINX_IMAGE_REFERENCE == EXPECTED
    references = []
    for path in (ROOT / 'scripts').rglob('*'):
        if path.suffix not in {'.py', '.sh'}:
            continue
        source = path.read_text()
        references.extend(re.findall(r'(?:[A-Za-z0-9_.-]+/)*nginx@sha256:[a-f0-9]{64}', source))
        assert not re.search(r'(?<![A-Za-z0-9_/])nginx:[A-Za-z0-9_.-]+', source)
    assert references == [EXPECTED]
    assert '"$python_bin" scripts/validate_proxy.py' in (ROOT / 'scripts/preproduction_gate.sh').read_text()


@pytest.mark.parametrize('repo_digest', [EXPECTED, EXPECTED.removeprefix('docker.io/library/')])
def test_inspect_binds_canonical_reference_to_verified_reporegistry_digest(proxy, monkeypatch, repo_digest):
    calls = []
    def execute(command, **kwargs):
        calls.append(command)
        return subprocess.CompletedProcess(command, 0, json.dumps([image_metadata(repo_digest)]), '')
    monkeypatch.setattr(proxy.subprocess, 'run', execute)
    proxy.verify_nginx_image()
    assert calls == [['docker', 'image', 'inspect', EXPECTED]]


def test_missing_canonical_image_fails_before_container_run_without_pull(proxy, monkeypatch):
    calls = []
    def execute(command, **kwargs):
        calls.append(command)
        return subprocess.CompletedProcess(command, 1, '', 'No such image')
    monkeypatch.setattr(proxy.subprocess, 'run', execute)
    with pytest.raises(proxy.SmokeFailure, match='LOCAL_DOCKER_OR_NGINX_COMMAND_FAILED'):
        proxy.main()
    assert calls == [['docker', 'image', 'inspect', EXPECTED]]


@pytest.mark.parametrize('changes', [
    {'RepoDigests': None},
    {'RepoDigests': []},
    {'RepoDigests': ['docker.io/library/nginx@sha256:' + '0' * 64]},
    {'RepoDigests': [EXPECTED.replace('docker.io/', 'untrusted.invalid/')]},
    {'RepoDigests': ['nginx:latest']},
    {'RepoDigests': [None]},
    {'Id': ''},
    {'Id': 'not-an-image-id'},
    {'Os': 'windows'},
    {'Architecture': 'arm64'},
])
def test_invalid_image_identity_fails_closed_before_any_run(proxy, monkeypatch, changes):
    metadata = {**image_metadata(), **changes}
    calls = []
    def execute(command, **kwargs):
        calls.append(command)
        return subprocess.CompletedProcess(command, 0, json.dumps([metadata]), '')
    monkeypatch.setattr(proxy.subprocess, 'run', execute)
    with pytest.raises(proxy.SmokeFailure):
        proxy.main()
    assert calls == [['docker', 'image', 'inspect', EXPECTED]]


@pytest.mark.parametrize('response', ['not-json', '{}', '[]', '[null]', '[{}, {}]'])
def test_malformed_inspection_fails_closed(proxy, monkeypatch, response):
    calls = []
    def execute(command, **kwargs):
        calls.append(command)
        return subprocess.CompletedProcess(command, 0, response, '')
    monkeypatch.setattr(proxy.subprocess, 'run', execute)
    with pytest.raises(proxy.SmokeFailure, match='LOCAL_NGINX_IMAGE_METADATA_INVALID'):
        proxy.main()
    assert calls == [['docker', 'image', 'inspect', EXPECTED]]


def test_both_nginx_runs_use_verified_canonical_constant_and_pull_never(proxy, monkeypatch):
    calls = []
    class StopBeforeStartingRealServer(Exception):
        pass
    def execute(command, **kwargs):
        calls.append(command)
        assert command[0] == 'docker'
        if command[1:3] == ['image', 'inspect']:
            assert command == ['docker', 'image', 'inspect', EXPECTED]
            return subprocess.CompletedProcess(command, 0, json.dumps([image_metadata()]), '')
        assert command[1] == 'run'
        assert calls[0] == ['docker', 'image', 'inspect', EXPECTED]
        assert command.count(EXPECTED) == 1
        assert [part for part in command if part.startswith('--pull')] == ['--pull=never']
        assert '--read-only' in command and '--rm' in command
        if '--detach' in command:
            assert command[-3:] == [EXPECTED, '-g', 'daemon off;']
            raise StopBeforeStartingRealServer
        assert command[-2:] == [EXPECTED, '-t']
        return subprocess.CompletedProcess(command, 0, '', '')
    monkeypatch.setattr(proxy.subprocess, 'run', execute)
    with pytest.raises(StopBeforeStartingRealServer):
        proxy.main()
    assert len(calls) == 3
    assert all('pull' not in command for command in calls)
