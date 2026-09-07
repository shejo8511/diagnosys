import ast
import importlib
from pathlib import Path

from company.models import City, Company, Country, Membership, Province
from exam.models import TypeExam
from patient.models import ExamSample, Patient, PatientExam


ROOT = Path(__file__).resolve().parents[2]

EXPECTED_BOUNDARY_MODULES = (
    "company/selectors.py",
    "company/services.py",
    "patient/selectors.py",
    "patient/services.py",
    "exam/selectors.py",
    "exam/reporting.py",
    "exam/services/__init__.py",
    "exam/services/exams.py",
    "exam/services/samples.py",
    "exam/services/capture.py",
    "exam/services/reports.py",
)
SERVICE_MODULES = tuple(
    path for path in EXPECTED_BOUNDARY_MODULES if "/services" in path
)
SELECTOR_MODULES = tuple(
    path for path in EXPECTED_BOUNDARY_MODULES if path.endswith("selectors.py")
)
AUTHORIZATION_MODULES = (
    "company/authorization.py",
    "patient/authorization.py",
)
API_MODULES = (
    "diagnosys_api/exceptions.py",
    "diagnosys_api/pagination.py",
    "diagnosys_api/urls.py",
    "company/api/serializers.py",
    "company/api/views.py",
    "company/api/urls.py",
    "user/api/serializers.py",
    "user/api/views.py",
    "user/api/urls.py",
    "patient/api/serializers.py",
    "patient/api/views.py",
    "patient/api/urls.py",
    "exam/api/serializers.py",
    "exam/api/views.py",
    "exam/api/urls.py",
)


def _tree(relative_path):
    return ast.parse((ROOT / relative_path).read_text(encoding="utf-8"))


def _imported_names(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name, None
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            for alias in node.names:
                yield module, alias.name


def test_expected_modular_boundary_files_exist():
    missing = [path for path in EXPECTED_BOUNDARY_MODULES if not (ROOT / path).is_file()]
    assert missing == []


def test_services_and_selectors_do_not_import_http_or_adapters():
    forbidden_modules = {
        "django.contrib.messages",
        "django.http",
        "django.shortcuts",
        "django.template.loader",
    }
    forbidden_names = {"HttpRequest", "HttpResponse", "render", "redirect"}

    violations = []
    for relative_path in SERVICE_MODULES + SELECTOR_MODULES:
        for module, imported_name in _imported_names(_tree(relative_path)):
            if (
                module in forbidden_modules
                or module.endswith(".views")
                or module.endswith(".forms")
                or imported_name in forbidden_names
            ):
                violations.append((relative_path, module, imported_name))
    assert violations == []


def test_services_do_not_reference_http_request_or_response_types():
    forbidden = {"HttpRequest", "HttpResponse"}
    violations = []
    for relative_path in SERVICE_MODULES:
        for node in ast.walk(_tree(relative_path)):
            if isinstance(node, ast.Name) and node.id in forbidden:
                violations.append((relative_path, node.id, node.lineno))
            if isinstance(node, ast.Attribute) and node.attr in forbidden:
                violations.append((relative_path, node.attr, node.lineno))
    assert violations == []


def test_selectors_contain_no_orm_or_file_mutation_calls():
    mutation_calls = {
        "bulk_create",
        "bulk_update",
        "create",
        "delete",
        "mkdir",
        "open",
        "save",
        "touch",
        "unlink",
        "update",
        "update_or_create",
        "write_bytes",
        "write_text",
    }
    violations = []
    for relative_path in SELECTOR_MODULES:
        for node in ast.walk(_tree(relative_path)):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr in mutation_calls
            ):
                violations.append((relative_path, node.func.attr, node.lineno))
    assert violations == []


def test_authorization_modules_do_not_import_views():
    violations = []
    for relative_path in AUTHORIZATION_MODULES:
        for module, imported_name in _imported_names(_tree(relative_path)):
            if module.endswith(".views") or imported_name == "views":
                violations.append((relative_path, module, imported_name))
    assert violations == []


def test_new_boundary_modules_import_without_cycles():
    module_names = [
        path.removesuffix(".py").replace("/", ".").removesuffix(".__init__")
        for path in EXPECTED_BOUNDARY_MODULES
    ]
    for module_name in module_names:
        importlib.import_module(module_name)


def test_no_celery_or_redis_imports_in_runtime_apps():
    violations = []
    for app in (
        "exam_core",
        "user",
        "company",
        "patient",
        "exam",
        "security_audit",
    ):
        for source in (ROOT / app).rglob("*.py"):
            if "migrations" in source.parts:
                continue
            for module, unused_name in _imported_names(
                ast.parse(source.read_text(encoding="utf-8"))
            ):
                if module == "celery" or module.startswith("celery."):
                    violations.append((source.relative_to(ROOT).as_posix(), module))
                if module == "redis" or module.startswith("redis."):
                    violations.append((source.relative_to(ROOT).as_posix(), module))
                if module == "channels_redis" or module.startswith("channels_redis."):
                    violations.append((source.relative_to(ROOT).as_posix(), module))
    assert violations == []


def test_runtime_settings_have_no_sqlite_backend():
    runtime_settings = (
        ROOT / "exam_core/settings.py",
        ROOT / "exam_core/settings_production.py",
        ROOT / "exam_core/settings_test.py",
    )
    assert all("django.db.backends.sqlite3" not in path.read_text() for path in runtime_settings)


def test_django_app_labels_and_table_names_remain_stable():
    expected = {
        Membership: ("company.membership", "company_membership"),
        Country: ("company.country", "company_country"),
        Province: ("company.province", "company_province"),
        City: ("company.city", "company_city"),
        Company: ("company.company", "company_company"),
        Patient: ("patient.patient", "patient_patient"),
        PatientExam: ("patient.patientexam", "patient_patientexam"),
        ExamSample: ("patient.examsample", "patient_examsample"),
        TypeExam: ("exam.typeexam", "exam_typeexam"),
    }
    actual = {
        model: (model._meta.label_lower, model._meta.db_table) for model in expected
    }
    assert actual == expected


def test_expected_api_modules_exist_and_import_without_cycles():
    for relative_path in API_MODULES:
        assert (ROOT / relative_path).is_file()
        importlib.import_module(relative_path.removesuffix(".py").replace("/", "."))


def test_domain_layers_do_not_import_api_adapters():
    domain_layers = SERVICE_MODULES + SELECTOR_MODULES + AUTHORIZATION_MODULES + (
        "company/models.py",
        "patient/models.py",
        "exam/models.py",
    )
    violations = []
    for relative_path in domain_layers:
        for module, imported_name in _imported_names(_tree(relative_path)):
            if module == "api" or ".api" in module or imported_name == "api":
                violations.append((relative_path, module, imported_name))
    assert violations == []


def test_api_adapters_do_not_import_template_rendering():
    forbidden_modules = {
        "django.shortcuts",
        "django.template",
        "django.template.loader",
    }
    violations = []
    for relative_path in API_MODULES:
        for module, imported_name in _imported_names(_tree(relative_path)):
            if module in forbidden_modules or imported_name in {"render", "redirect"}:
                violations.append((relative_path, module, imported_name))
    assert violations == []


def test_api_serializers_do_not_query_or_mutate_models_directly():
    violations = []
    serializer_paths = [path for path in API_MODULES if path.endswith("serializers.py")]
    forbidden_calls = {"create", "delete", "save", "update", "update_or_create"}
    for relative_path in serializer_paths:
        for node in ast.walk(_tree(relative_path)):
            if isinstance(node, ast.Attribute) and node.attr == "objects":
                violations.append((relative_path, "objects", node.lineno))
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr in forbidden_calls
            ):
                violations.append((relative_path, node.func.attr, node.lineno))
    assert violations == []


def test_api_views_have_no_direct_orm_writes_and_settings_are_explicit():
    violations = []
    forbidden_calls = {"bulk_create", "create", "delete", "save"}
    for relative_path in (path for path in API_MODULES if path.endswith("views.py")):
        for node in ast.walk(_tree(relative_path)):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr in forbidden_calls
            ):
                violations.append((relative_path, node.func.attr, node.lineno))
    assert violations == []

    settings_source = (ROOT / "exam_core/settings.py").read_text()
    for required in (
        "DEFAULT_AUTHENTICATION_CLASSES",
        "DEFAULT_PERMISSION_CLASSES",
        "DEFAULT_RENDERER_CLASSES",
        "DEFAULT_PARSER_CLASSES",
        "EXCEPTION_HANDLER",
        "DEFAULT_PAGINATION_CLASS",
        "PAGE_SIZE",
    ):
        assert required in settings_source
