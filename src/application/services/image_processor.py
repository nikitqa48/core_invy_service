import base64
import re
from io import BytesIO

from PIL import Image

MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5 MB
MAX_DIMENSION = 1024  # px
JPEG_QUALITY = 85


class ImageProcessor:
    """Декодирует base64, валидирует размер, сжимает изображение."""

    @staticmethod
    def process(data: str) -> tuple[bytes, str]:
        """
        Принимает base64 строку (с data URI или без).
        Возвращает (сжатые bytes, content_type).
        """
        raw_bytes, original_content_type = ImageProcessor._decode(data)

        if len(raw_bytes) > MAX_IMAGE_SIZE:
            raise ValueError(
                f"Изображение слишком большое: {len(raw_bytes)} байт. "
                f"Максимум: {MAX_IMAGE_SIZE} байт (5 MB)"
            )

        compressed, content_type = ImageProcessor._compress(raw_bytes)
        return compressed, content_type

    @staticmethod
    def _decode(data: str) -> tuple[bytes, str]:
        content_type = "image/png"

        match = re.match(r"data:([^;]+);base64,(.+)", data, re.DOTALL)
        if match:
            content_type = match.group(1)
            data = match.group(2)

        return base64.b64decode(data), content_type

    @staticmethod
    def _compress(raw_bytes: bytes) -> tuple[bytes, str]:
        img = Image.open(BytesIO(raw_bytes))

        # RGBA → RGB (для JPEG)
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        # Уменьшить если больше MAX_DIMENSION
        if img.width > MAX_DIMENSION or img.height > MAX_DIMENSION:
            img.thumbnail((MAX_DIMENSION, MAX_DIMENSION), Image.LANCZOS)

        buffer = BytesIO()
        img.save(buffer, format="WEBP", quality=JPEG_QUALITY)
        return buffer.getvalue(), "image/webp"
