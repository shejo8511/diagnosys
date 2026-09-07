from contextlib import contextmanager
from io import StringIO
import json
import logging
from types import SimpleNamespace
from uuid import UUID

import pytest

from exam_core.safe_logging import SafeJsonFormatter, production_logging_config


SENTINELS = ('Synthetic Patient Secret', 'synthetic-id-999', 'secret-password-999',
             'token-csrf-session-999', '/private/clinical/999', 'data:image/secret-999')
FIELDS = {'time', 'level', 'event', 'request_id', 'status'}


@contextmanager
def safe_output():
    output = StringIO()
    handler = logging.StreamHandler(output)
    handler.setFormatter(SafeJsonFormatter())
    originals = []
    for name in ('django.request', 'django.security', 'diagnosys_api.exceptions'):
        logger = logging.getLogger(name)
        originals.append((logger, logger.handlers[:], logger.level, logger.propagate, logger.disabled))
        logger.handlers = [handler]
        logger.setLevel(logging.WARNING)
        logger.propagate = False
        logger.disabled = False
    try:
        yield output
    finally:
        for logger, handlers, level, propagate, disabled in originals:
            logger.handlers, logger.level = handlers, level
            logger.propagate, logger.disabled = propagate, disabled


def assert_private(output):
    raw = output.getvalue()
    assert raw
    for sentinel in SENTINELS:
        assert sentinel not in raw
    records = [json.loads(line) for line in raw.splitlines()]
    assert all(set(record) <= FIELDS for record in records)
    return records


def test_formatter_drops_messages_tracebacks_request_data_and_extra_fields():
    private = ' '.join(SENTINELS)
    record = logging.LogRecord(private, logging.ERROR, private, 1, '%s', (private,),
                               (RuntimeError, RuntimeError(private), None), private, private)
    record.request = SimpleNamespace(request_id=private, body=private, META={'Authorization': private})
    record.patient = private
    record.status_code = private
    output = StringIO(SafeJsonFormatter().format(record))
    parsed = assert_private(output)[0]
    assert parsed['request_id'] is None
    assert 'status' not in parsed


def test_production_has_no_raw_access_traceback_or_email_log_handler():
    config = production_logging_config()
    assert config['disable_existing_loggers'] is True
    assert list(config['handlers']) == ['safe_console']
    assert config['handlers']['safe_console']['formatter'] == 'safe'
    assert all(logger['handlers'] == ['safe_console'] for logger in config['loggers'].values())


@pytest.mark.django_db
@pytest.mark.parametrize('flow', ['login', 'patient', 'capture', 'report'])
def test_synthetic_failure_logs_are_private_and_correlated(client, domain_data, monkeypatch, flow):
    def fail(**kwargs):
        raise RuntimeError(' '.join(SENTINELS))
    if flow != 'login':
        client.force_login(domain_data['user_a'])
    if flow == 'login':
        url, payload, status = '/api/v1/auth/session/', {
            'username': SENTINELS[0], 'password': SENTINELS[2]}, 403
    elif flow == 'patient':
        url, payload, status = '/api/v1/patients/', {
            'full_name': SENTINELS[0], 'identification': SENTINELS[1], 'birthday': 'invalid'}, 400
    elif flow == 'capture':
        monkeypatch.setattr('exam.api.views.capture_exam_sample', fail)
        url, payload, status = f"/api/v1/exams/{domain_data['exam_a'].pk}/capture/", {
            'image': 'data:image/png;base64,aGVsbG8='}, 500
    else:
        monkeypatch.setattr('exam.api.views.generate_exam_report', fail)
        url, payload, status = f"/api/v1/exams/{domain_data['exam_a'].pk}/report/", {}, 500
    with safe_output() as output:
        response = client.post(url, data=payload, content_type='application/json',
                               HTTP_AUTHORIZATION=SENTINELS[3])
    assert response.status_code == status
    records = assert_private(output)
    request_id = str(UUID(response['X-Request-ID']))
    assert any(record['request_id'] == request_id for record in records)
