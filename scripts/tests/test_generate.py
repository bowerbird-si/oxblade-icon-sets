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

    def test_accepts_only_numeric_opacity_in_range(self):
        svg = b'<svg xmlns="http://www.w3.org/2000/svg"><path d="M1 2" opacity="%s"/></svg>'
        for value in (b"0", b".2", b"0.2", b"1", b"1.0"):
            with self.subTest(value=value):
                generate.validate_svg("duotone", svg % value)
        for value in (b"-0.1", b"1.1", b"50%", b"inherit"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "opacity"):
                generate.validate_svg("duotone", svg % value)

    def test_accepts_only_plain_class_tokens(self):
        svg = b'<svg xmlns="http://www.w3.org/2000/svg" class="%s"><path d="M1 2"/></svg>'
        generate.validate_svg("tabler", svg % b"icon icon-tabler-filled icon-tabler-home")
        for value in (b"", b"icon:variant", b"background:url(x)", b"a  b"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "class"):
                generate.validate_svg("tabler", svg % value)

    def test_accepts_bootstrap_matrix_and_fill_opacity(self):
        svg = b'<svg xmlns="http://www.w3.org/2000/svg"><path transform="%s" fill-opacity="%s"/></svg>'
        generate.validate_svg("matrix", svg % (b"matrix(1 0 0 -1 6 15)", b".4"))
        for value in (b"matrix(1 0 0 1 0)", b"translate(1 2)", b"matrix(1 0 0 1 0 0) scale(2)"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "transform"):
                generate.validate_svg("matrix", svg % (value, b".4"))
        with self.assertRaisesRegex(ValueError, "fill-opacity"):
            generate.validate_svg("matrix", svg % (b"matrix(1 0 0 -1 6 15)", b"2"))

    def test_accepts_exact_first_child_attribution_only(self):
        opening = b'<svg xmlns="http://www.w3.org/2000/svg">'
        shape = b'<path d="M1 2"/>'
        credit = b'<!--! Reviewed attribution -->'
        approved = [credit.decode()]
        generate.validate_svg("credited", opening + credit + shape + b"</svg>", approved)
        for body in (shape, b'<!-- Different attribution -->' + shape, shape + credit,
                     b'<g>' + credit + shape + b'</g>', credit + credit + shape):
            with self.subTest(body=body), self.assertRaises(ValueError):
                generate.validate_svg("credited", opening + body + b"</svg>", approved)
        for data in (opening[:-1] + b"/>" + credit, credit + opening + shape + b"</svg>"):
            with self.subTest(data=data), self.assertRaisesRegex(ValueError, "first child"):
                generate.validate_svg("credited", data, approved)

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
