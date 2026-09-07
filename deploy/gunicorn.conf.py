"""Single-host private HTTP reference; does not solve clinical concurrency."""

from exam_core.safe_logging import production_logging_config

bind = "127.0.0.1:8000"
workers = 1
worker_class = "sync"
timeout = 60
graceful_timeout = 30
accesslog = None
capture_output = False
logconfig_dict = production_logging_config()
