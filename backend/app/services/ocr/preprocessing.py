from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from PIL import UnidentifiedImageError
import pypdfium2 as pdfium

from app.schemas.pipeline import PreprocessedPage


class ImagePreprocessor:
    def preprocess(self, file_path: str) -> list[PreprocessedPage]:
        source = Path(file_path)
        output_dir = source.parent / f"{source.stem}_preprocessed"
        output_dir.mkdir(parents=True, exist_ok=True)
        pages = self._load_pages(source)
        results: list[PreprocessedPage] = []

        for index, image in enumerate(pages, start=1):
            array = np.array(image)
            gray = cv2.cvtColor(array, cv2.COLOR_RGB2GRAY)
            denoised = cv2.fastNlMeansDenoising(gray, None, 15, 7, 21)
            contrast = cv2.equalizeHist(denoised)
            thresholded = cv2.adaptiveThreshold(
                contrast,
                255,
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY,
                11,
                2,
            )
            corrected = self._deskew(thresholded)

            output_path = output_dir / f"page-{index}.png"
            cv2.imwrite(str(output_path), corrected)
            height, width = corrected.shape[:2]
            results.append(
                PreprocessedPage(page_number=index, path=str(output_path), width=width, height=height)
            )
        return results

    def _load_pages(self, source: Path) -> list[Image.Image]:
        try:
            if source.suffix.lower() == ".pdf":
                pdf = pdfium.PdfDocument(str(source))
                rendered_pages: list[Image.Image] = []
                for page_index in range(len(pdf)):
                    page = pdf.get_page(page_index)
                    bitmap = page.render(scale=2)
                    pil_image = bitmap.to_pil().convert("RGB")
                    rendered_pages.append(pil_image)
                    page.close()
                pdf.close()
                if not rendered_pages:
                    raise ValueError("The PDF does not contain any renderable pages.")
                return rendered_pages
            return [Image.open(source).convert("RGB")]
        except UnidentifiedImageError as exc:
            raise ValueError("The uploaded image could not be read. Please upload a valid PNG or JPEG.") from exc
        except Exception as exc:
            raise ValueError("The uploaded document could not be processed.") from exc

    def _deskew(self, image: np.ndarray) -> np.ndarray:
        coords = np.column_stack(np.where(image > 0))
        if coords.size == 0:
            return image
        angle = cv2.minAreaRect(coords)[-1]
        if angle < -45:
            angle = -(90 + angle)
        else:
            angle = -angle
        (height, width) = image.shape[:2]
        center = (width // 2, height // 2)
        matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        return cv2.warpAffine(
            image,
            matrix,
            (width, height),
            flags=cv2.INTER_CUBIC,
            borderMode=cv2.BORDER_REPLICATE,
        )
