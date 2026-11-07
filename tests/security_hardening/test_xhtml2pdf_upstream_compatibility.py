"""Bounded synthetic upstream compatibility; no application behavior overrides."""

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from io import BytesIO
from secrets import token_hex
from types import SimpleNamespace

from PIL import Image
import pytest
from pypdf import PdfReader, PdfWriter
from pypdf.errors import PdfReadError
from reportlab.pdfgen.canvas import Canvas
from xhtml2pdf import pisa
from xhtml2pdf.builders.watermarks import WaterMarks
from xhtml2pdf.config.resources import ResourceAccessError, ResourceAccessPolicy, use_policy
from xhtml2pdf.files import files_tmp, getFile


def synthetic_pdf(*texts):
    output = BytesIO()
    canvas = Canvas(output, pagesize=(144, 144))
    for text in texts:
        canvas.drawString(12, 72, text)
        canvas.showPage()
    canvas.save()
    return output.getvalue()


def render(html, directory, **options):
    output = BytesIO()
    context = pisa.pisaDocument(
        BytesIO(html.encode()), output, encoding="utf-8", path=str(directory / "synthetic.html"),
        resource_policy=ResourceAccessPolicy.server(base_dir=directory, allow_remote=False),
        capacity=128, **options,
    )
    assert context.err == 0
    data = output.getvalue()
    assert data.startswith(b"%PDF-")
    assert len(data) < 256 * 1024
    return PdfReader(BytesIO(data))


def text(page):
    return " ".join(page.extract_text().split())


def image_count(page):
    resources = page["/Resources"].get_object()
    return sum(obj.get_object().get("/Subtype") == "/Image"
               for obj in resources.get("/XObject", {}).get_object().values()) if "/XObject" in resources else 0


def test_writer_owned_background_merge_preserves_input_and_repeats(tmp_path):
    background = tmp_path / "synthetic-background.pdf"
    background.write_bytes(synthetic_pdf("SYNTHETIC BACKGROUND"))
    background_hash = sha256(background.read_bytes()).hexdigest()
    source = PdfReader(BytesIO(synthetic_pdf("SYNTHETIC ONE", "SYNTHETIC TWO")))
    original_contents = [page.get_contents().get_data() for page in source.pages]
    assert all(page.pdf is source for page in source.pages)
    policy = ResourceAccessPolicy.server(base_dir=tmp_path, allow_remote=False)
    with use_policy(policy):
        template = SimpleNamespace(
            pisaBackground=getFile(background, policy=policy), backgroundContext={"step": 1},
            bleed=0, marks=False, pagesize=(144, 144),
        )
        document = SimpleNamespace(pisaTemplateList=[(1, template)], pdfInserts=[], encrypt=None)
        output = BytesIO()
        result, applied = WaterMarks.process_doc(document, source, output)
    assert applied is True and result is output
    reader = PdfReader(BytesIO(output.getvalue()))
    assert len(reader.pages) == 2
    for index, label in enumerate(("SYNTHETIC ONE", "SYNTHETIC TWO")):
        assert label in text(reader.pages[index])
        assert "SYNTHETIC BACKGROUND" in text(reader.pages[index])
        assert "SYNTHETIC BACKGROUND" not in text(source.pages[index])
    assert [page.get_contents().get_data() for page in source.pages] == original_contents
    assert all(page.pdf is source for page in source.pages)
    assert sha256(background.read_bytes()).hexdigest() == background_hash


def test_plain_html_metadata_fonts_and_links(tmp_path):
    reader = render("""<html><head><title>Synthetic title</title>
        <meta name="author" content="Synthetic author"></head><body>
        <p style="font-family: Helvetica">SYNTHETIC PLAIN</p>
        <a href="https://example.invalid/synthetic">Synthetic link</a></body></html>""", tmp_path)
    assert len(reader.pages) == 1 and "SYNTHETIC PLAIN" in text(reader.pages[0])
    assert reader.metadata.title == "Synthetic title"
    assert reader.metadata.author == "Synthetic author"
    fonts = reader.pages[0]["/Resources"]["/Font"].get_object()
    assert any("Helvetica" in str(font.get_object().get("/BaseFont")) for font in fonts.values())
    annotations = [item.get_object() for item in reader.pages[0]["/Annots"]]
    assert any(item.get("/A", {}).get("/URI") == "https://example.invalid/synthetic" for item in annotations)


@pytest.mark.parametrize("kind", ["image", "pdf"])
def test_css_page_background_repeats_on_two_pages(tmp_path, kind):
    if kind == "image":
        asset = tmp_path / "synthetic-background.png"
        Image.new("RGB", (12, 8), (20, 40, 60)).save(asset)
    else:
        asset = tmp_path / "synthetic-background.pdf"
        asset.write_bytes(synthetic_pdf("SYNTHETIC BACKDROP"))
    original = sha256(asset.read_bytes()).hexdigest()
    html = """<style>@page { size: a4; margin: 36pt; background-image: url('%s'); }
        .next { page-break-before: always; }</style>
        <p>SYNTHETIC FIRST</p><p class="next">SYNTHETIC SECOND</p>""" % asset.name
    reader = render(html, tmp_path)
    assert len(reader.pages) == 2
    for page in reader.pages:
        if kind == "image":
            assert image_count(page) >= 1
        else:
            assert "SYNTHETIC BACKDROP" in text(page)
    assert "SYNTHETIC FIRST" in text(reader.pages[0])
    assert "SYNTHETIC SECOND" in text(reader.pages[1])
    assert sha256(asset.read_bytes()).hexdigest() == original


def test_headers_footers_page_number_and_page_count(tmp_path):
    html = """<style>@page { size: a4; margin: 50pt;
        @frame header { -pdf-frame-content: header; left: 36pt; top: 12pt; width: 500pt; height: 20pt; }
        @frame footer { -pdf-frame-content: footer; left: 36pt; bottom: 12pt; width: 500pt; height: 20pt; }}
        .next { page-break-before: always; }</style>
        <div id="header">SYNTHETIC HEADER</div>
        <div id="footer">Page <pdf:pagenumber/> of <pdf:pagecount/></div>
        <p>SYNTHETIC FIRST</p><p class="next">SYNTHETIC SECOND</p>"""
    reader = render(html, tmp_path)
    assert len(reader.pages) == 2
    for number, page in enumerate(reader.pages, 1):
        assert "SYNTHETIC HEADER" in text(page)
        assert f"Page {number} of 2" in text(page)


def test_table_breaks_across_pages_without_losing_rows(tmp_path):
    rows = "".join(f"<tr><td>SYNTHETIC ROW {n:03d}</td></tr>" for n in range(100))
    reader = render("<style>@page {size:a4;margin:50pt} td,th{font-size:10pt;padding:4pt}</style>"
                    '<table repeat="1"><tr><th>SYNTHETIC TABLE HEADER</th></tr>' + rows + "</table>", tmp_path)
    assert 2 <= len(reader.pages) <= 5
    combined = " ".join(text(page) for page in reader.pages)
    assert all(f"SYNTHETIC ROW {n:03d}" in combined for n in range(100))
    assert all("SYNTHETIC TABLE HEADER" in text(page) for page in reader.pages)


def test_image_link_callback_and_temporary_cleanup(tmp_path):
    image = tmp_path / "synthetic-inline.png"
    Image.new("RGB", (12, 8), (40, 80, 120)).save(image)
    calls = []

    def callback(uri, base):
        calls.append(uri)
        assert uri == "synthetic-image-token"
        return str(image)

    reader = render('<p>SYNTHETIC IMAGE</p><img src="synthetic-image-token"/>', tmp_path, link_callback=callback)
    assert calls and image_count(reader.pages[0]) >= 1
    assert files_tmp.files == [] and files_tmp.directory is None
    assert image.is_file()


def test_concurrent_rendering_isolates_documents_and_cleans_temporary_files(tmp_path):
    image = tmp_path / "synthetic-thread.png"
    Image.new("RGB", (12, 8), (60, 90, 120)).save(image)

    def one(index):
        reader = render(f'<p>SYNTHETIC THREAD {index}</p><img src="{image.name}"/>', tmp_path)
        assert files_tmp.files == [] and files_tmp.directory is None
        assert image_count(reader.pages[0]) >= 1
        return text(reader.pages[0])

    with ThreadPoolExecutor(max_workers=2) as pool:
        outputs = list(pool.map(one, range(4)))
    for index, output in enumerate(outputs):
        assert f"SYNTHETIC THREAD {index}" in output
        assert all(f"SYNTHETIC THREAD {other}" not in output for other in range(4) if other != index)


def test_resource_policy_blocks_network_outside_paths_and_small_limits(tmp_path):
    policy = ResourceAccessPolicy.server(base_dir=tmp_path, allow_remote=False, max_resource_bytes=32,
                                  max_local_bytes=32, max_image_pixels=64)
    with pytest.raises(ResourceAccessError):
        policy.check_url("https://example.invalid/never-requested")
    with pytest.raises(ResourceAccessError):
        policy.check_path(tmp_path.parent / "outside-synthetic-root")
    with pytest.raises(ResourceAccessError):
        policy.check_size(33, "synthetic")
    with pytest.raises(ResourceAccessError):
        policy.check_local_size(33, "synthetic")
    with pytest.raises(ResourceAccessError):
        policy.check_image_pixels(9, 8, "synthetic")


def test_pypdf_writer_clone_and_pyhanko_reader_interoperate():
    from pyhanko.pdf_utils.reader import PdfFileReader

    writer = PdfWriter(clone_from=BytesIO(synthetic_pdf("SYNTHETIC CLONE")))
    writer.add_metadata({"/Title": "Synthetic compatibility"})
    output = BytesIO()
    writer.write(output)
    reader = PdfReader(BytesIO(output.getvalue()))
    assert len(reader.pages) == 1 and "SYNTHETIC CLONE" in text(reader.pages[0])
    assert reader.metadata.title == "Synthetic compatibility"
    assert int(PdfFileReader(BytesIO(output.getvalue())).root["/Pages"]["/Count"]) == 1


def test_pypdf_synthetic_aes_encryption_round_trip():
    password = token_hex(16)
    writer = PdfWriter(clone_from=BytesIO(synthetic_pdf("SYNTHETIC ENCRYPTED")))
    writer.encrypt(password, algorithm="AES-256")
    output = BytesIO()
    writer.write(output)
    reader = PdfReader(BytesIO(output.getvalue()))
    assert reader.is_encrypted and reader.decrypt(password)
    assert "SYNTHETIC ENCRYPTED" in text(reader.pages[0])


@pytest.mark.parametrize("payload", [b"", b"%PDF-1.4\n%%EOF\n"])
def test_truncated_synthetic_pdf_is_rejected(payload):
    with pytest.raises(PdfReadError):
        PdfReader(BytesIO(payload))
