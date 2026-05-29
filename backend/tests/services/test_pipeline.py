from io import BytesIO
from pathlib import Path

from PIL import Image

from app.services.ocr.preprocessing import ImagePreprocessor


def test_preprocessor_outputs_page(tmp_path: Path) -> None:
    source = tmp_path / "sample.png"
    image = Image.new("RGB", (200, 100), color="white")
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    source.write_bytes(buffer.getvalue())

    pages = ImagePreprocessor().preprocess(str(source))

    assert len(pages) == 1
    assert Path(pages[0].path).exists()
