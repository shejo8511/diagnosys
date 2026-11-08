"""Small synthetic codec fixtures preserve the existing permissive input contract.

No new format allowlist is imposed. Reader-only formats use tiny valid headers;
PhotoCD has a fixed 768x512 decoder size (less than 1 MiB encoded). No real media
or downloaded images are used. Palette inputs remain rejected by JPEG capture.
"""
import base64
from io import BytesIO
import struct
import warnings

from django.core.files.uploadedfile import SimpleUploadedFile
from django.forms import ImageField
from PIL import Image
import pytest

from exam.services.capture import capture_exam_sample


WRITABLE = [
    ("AVIF", "RGB"), ("BLP", "P"), ("BMP", "RGB"), ("DDS", "RGB"),
    ("DIB", "RGB"), ("GIF", "1"), ("ICNS", "RGB"), ("ICO", "RGB"),
    ("IM", "RGB"), ("JPEG", "RGB"), ("JPEG2000", "RGB"), ("MSP", "1"),
    ("PCX", "RGB"), ("PNG", "RGB"), ("PPM", "RGB"), ("QOI", "RGB"),
    ("SGI", "RGB"), ("TGA", "RGB"), ("TIFF", "RGB"), ("WEBP", "RGB"),
    ("XBM", "1"), ("PNG", "RGBA"), ("JPEG", "CMYK"), ("PNG", "L"),
]
READER_ONLY = ["CUR", "DCX", "FITS", "FLI", "FTEX", "GBR", "IMT", "IPTC",
               "MCIDAS", "MPEG", "PCD", "PIXAR", "PSD", "SUN", "XPM", "XVTHUMB"]


def reader_fixture(format):
    if format == "CUR":
        output = BytesIO()
        Image.new("RGB", (32, 32)).save(output, format="ICO", bitmap_format="bmp")
        value = bytearray(output.getvalue())
        value[2:4] = struct.pack("<H", 2)
        return bytes(value)
    if format == "DCX":
        output = BytesIO()
        Image.new("RGB", (2, 2)).save(output, format="PCX")
        return struct.pack("<II", 0x3ADE68B1, 4100) + bytes(4092) + output.getvalue()
    if format == "FITS":
        cards = ["SIMPLE  =                    T", "BITPIX  =                    8",
                 "NAXIS   =                    2", "NAXIS1  =                    1",
                 "NAXIS2  =                    1", "END"]
        return "".join(c.ljust(80) for c in cards).ljust(2880).encode() + bytes(2880)
    if format == "FLI":
        header = bytearray(128)
        struct.pack_into("<IHHHHH", header, 0, 154, 0xAF12, 1, 1, 1, 8)
        return bytes(header) + struct.pack("<IHH", 26, 0xF1FA, 1) + bytes(8) + struct.pack("<IH", 10, 13) + bytes(4)
    if format == "FTEX":
        return b"FTEX" + struct.pack("<8i", 1, 1, 1, 1, 1, 1, 32, 3) + bytes(3)
    if format == "GBR":
        return struct.pack(">5I", 21, 1, 1, 1, 1) + bytes(2)
    if format == "IMT":
        return b"width 1\nheight 1\npixel n8\n\x0c\x00"
    if format == "IPTC":
        fields = [(3, 60, b"\x01\x00"), (3, 120, b"\x01"),
                  (3, 20, b"\x01"), (3, 30, b"\x01"), (8, 10, b"\x00")]
        return b"".join(bytes((28, a, b, 0, len(v))) + v for a, b, v in fields)
    if format == "MCIDAS":
        words = [0] * 65
        words[2] = 4
        words[9] = words[10] = words[11] = words[14] = 1
        words[34] = 256
        return struct.pack("!64i", *words[1:]) + bytes(1)
    if format == "MPEG":
        return b"\x00\x00\x01\xb3\x01\x00\x01"
    if format == "PCD":
        image = bytearray(788480)
        image[2048:2052] = b"PCD_"
        return bytes(image)
    if format == "PIXAR":
        header = bytearray(1024)
        header[:4] = b"\x80\xe8\x00\x00"
        struct.pack_into("<HH", header, 416, 1, 1)
        struct.pack_into("<HH", header, 424, 14, 2)
        return bytes(header) + bytes(3)
    if format == "PSD":
        return b"8BPS" + struct.pack(">H6sHIIHH", 1, bytes(6), 3, 1, 1, 8, 3) + bytes(14) + bytes(3)
    if format == "SUN":
        # Width 3 avoids a 1-pixel header also matching the GBR v1 signature.
        return struct.pack(">8I", 0x59A66A95, 3, 1, 24, 10, 3, 0, 0) + bytes(10)
    if format == "XPM":
        return b'/* XPM */\nstatic char *test[] = {\n"1 1 1 1",\n"a c #000000",\n"a"\n};\n'
    if format == "XVTHUMB":
        return b"P7 332\n1 1 255\n\x00"
    raise AssertionError("UNREVIEWED_SYNTHETIC_FORMAT")


def encoded_fixture(format, mode):
    if mode == "reader":
        return reader_fixture(format)
    output = BytesIO()
    Image.new(mode, (32, 32)).save(output, format=format)
    return output.getvalue()


@pytest.mark.django_db
@pytest.mark.media
@pytest.mark.parametrize("format,mode", WRITABLE + [(f, "reader") for f in READER_ONLY],
                         ids=[f"{f}-{m}" for f, m in WRITABLE + [(f, "reader") for f in READER_ONLY]])
def test_image_decoding_forms_and_capture_contract(format, mode, domain_data):
    with warnings.catch_warnings(record=True) as emitted:
        warnings.simplefilter("always", DeprecationWarning)
        raw = encoded_fixture(format, mode)
        assert len(raw) < 1024 * 1024
        if format == "MPEG":
            # Identification alone is not image decoding; unchanged stub behavior.
            with Image.open(BytesIO(raw)) as image:
                assert image.format == "MPEG"
                with pytest.raises(OSError):
                    image.load()
            return
        with Image.open(BytesIO(raw)) as image:
            image.load()
            decoded_mode = image.mode
            size = image.size
            assert image.format.upper() == format and 0 < size[0] * size[1] <= 1024 * 1024
        # Same ImageField class used for company and examination logos.
        cleaned = ImageField().clean(SimpleUploadedFile("synthetic-image.png", raw))
        assert cleaned.image.format.upper() == format
        args = dict(actor=domain_data["user_a"], exam_id=domain_data["exam_a"].pk,
                    identification=domain_data["patient_a"].identification,
                    type_exam_name=domain_data["exam_type"].name,
                    encoded_image="data:image/" + format.lower() + ";base64," + base64.b64encode(raw).decode())
        if decoded_mode == "P":
            # Capture historically does not convert palette images to RGB.
            with pytest.raises(OSError):
                capture_exam_sample(**args)
        else:
            result = capture_exam_sample(**args)
            with Image.open(result.image_path) as stored:
                stored.load()
                assert stored.format == "JPEG" and stored.size == size
        deprecations = [w for w in emitted if issubclass(w.category, DeprecationWarning)]
        assert all(format == "IM" and "IM image format is deprecated" in str(w.message) for w in deprecations)
