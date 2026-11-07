"""Domain-local xhtml2pdf infrastructure without HTTP response concerns."""

from io import BytesIO
from pathlib import Path

from django.conf import settings
from django.template.loader import get_template


def report_resource_policy():
    """Authorize only the configured media directory at report execution."""
    from xhtml2pdf.config.resources import ResourceAccessPolicy

    configured = settings.MEDIA_ROOT
    if not configured:
        raise ValueError("Report media directory is not configured.")
    path = Path(configured)
    if not path.is_absolute() or path.is_symlink():
        raise ValueError("Report media directory must be a dedicated absolute directory.")
    root = path.resolve(strict=True)
    protected = (
        Path(settings.BASE_DIR).resolve(),
        Path(__file__).resolve().parents[1],
        Path.home().resolve(),
    )
    if not root.is_dir() or any(anchor == root or anchor.is_relative_to(root) for anchor in protected):
        raise ValueError("Report media directory must be a dedicated directory.")
    return ResourceAccessPolicy.server(
        base_dir=root,
        allow_remote=False,
        allow_private_networks=False,
        allow_local_outside_base=False,
        allow_remote_pdf_backgrounds=False,
    )


def render_pdf_bytes(template_name, context):
    # URL resolution needs this callable, not the PDF/signing stack.
    from xhtml2pdf import pisa
    from xhtml2pdf.config.resources import RenderLimitError

    try:
        policy = report_resource_policy()
    except (OSError, ValueError):
        return None

    template = get_template(template_name)
    html = template.render(context)
    result = BytesIO()
    try:
        pdf = pisa.pisaDocument(
            BytesIO(html.encode("utf-8")), result, encoding="utf-8",
            resource_policy=policy,
        )
    except RenderLimitError:
        return None
    if pdf.err:
        return None
    return result.getvalue()
