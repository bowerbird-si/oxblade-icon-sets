"""Tests for the importer's strict byte-preserving SVG gate."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location("generate", Path(__file__).parents[1] / "generate.py")
generate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(generate)


class SvgTests(unittest.TestCase):
    def test_accepts_svg_path(self):
        data = b'<svg xmlns="http://www.w3.org/2000/svg"><path d="M1 2"/></svg>\r\n'
        generate.validate_svg("dot", data)

    def test_rejects_features_outside_data_contract(self):
        for inner in (b"<script/>", b"<foreignObject/>", b"<path style='color:red'/>",
                      b"<image href='external.svg'/>", b"<path fill='url(#gradient)'/>",
                      b"<!-- unexpected comment -->", b"<path onload=''/>"):
            with self.subTest(inner=inner), self.assertRaises(ValueError):
                generate.validate_svg("dot", b'<svg xmlns="http://www.w3.org/2000/svg">' + inner + b'</svg>')

    def test_changed_license_or_archive_checksum_fails(self):
        with self.assertRaisesRegex(ValueError, "SHA-256 differs"):
            generate.checked(b"changed content", generate.sha(b"original"), "example licence")


    def test_refuses_symlinked_destination(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "destination").symlink_to(root, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "symlinked output path"):
                generate.output_path(root, "destination/NOTICE")
