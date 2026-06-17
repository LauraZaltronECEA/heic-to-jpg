from pillow_heif import register_heif_opener
from PIL import Image

register_heif_opener()


class HeicConverter:

    def convert(self, input_path: str, output_path: str) -> str:
        image = Image.open(input_path)
        rgb_image = image.convert("RGB")
        rgb_image.save(output_path, "JPEG", quality=100)
        return output_path
