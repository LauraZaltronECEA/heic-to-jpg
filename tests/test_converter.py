import os
import tempfile
import unittest
from unittest.mock import patch, MagicMock

from heic_converter.converter import HeicConverter


class TestHeicConverter(unittest.TestCase):

    @patch("heic_converter.converter.Image")
    def test_convert_calls_save_with_jpeg_format(self, mock_image):
        mock_img = MagicMock()
        mock_rgb = MagicMock()
        mock_image.open.return_value = mock_img
        mock_img.convert.return_value = mock_rgb

        converter = HeicConverter()
        result = converter.convert("input.heic", "output.jpg")

        mock_image.open.assert_called_once_with("input.heic")
        mock_img.convert.assert_called_once_with("RGB")
        mock_rgb.save.assert_called_once_with("output.jpg", "JPEG", quality=100)
        self.assertEqual(result, "output.jpg")

    @patch("heic_converter.converter.Image")
    def test_convert_returns_output_path(self, mock_image):
        mock_img = MagicMock()
        mock_rgb = MagicMock()
        mock_image.open.return_value = mock_img
        mock_img.convert.return_value = mock_rgb

        converter = HeicConverter()
        result = converter.convert("photo.heic", "photo.jpg")

        self.assertEqual(result, "photo.jpg")


if __name__ == "__main__":
    unittest.main()
