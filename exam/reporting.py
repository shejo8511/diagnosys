"""Domain-local xhtml2pdf infrastructure without HTTP response concerns."""

from io import BytesIO

from django.template.loader import get_template


def render_pdf_bytes(template_name, context):
    # URL resolution needs this callable, not the PDF/signing stack.
    from xhtml2pdf import pisa

    template = get_template(template_name)
    html = template.render(context)
    result = BytesIO()
    pdf = pisa.pisaDocument(
        BytesIO(html.encode("utf-8")), result, encoding="utf-8"
    )
    if pdf.err:
        return None
    return result.getvalue()
