#!/usr/bin/env python3
"""Self-test for the World's Worst Guard Dog entry.

Runs main.py as a subprocess, then asserts the output exists, is a
complete 1024x1024 JPEG under 1 MiB, and is byte-identical to image.jpg.
"""

import hashlib
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PATH = "/output/entry.png"


def sha256_hex(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


class TestEntry(unittest.TestCase):
    def test_main_produces_byte_identical_output(self):
        result = subprocess.run(
            [sys.executable, os.path.join(HERE, "main.py")],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertTrue(os.path.exists(OUTPUT_PATH), "no /output/entry.png")
        source = os.path.join(HERE, "image.jpg")
        self.assertEqual(sha256_hex(OUTPUT_PATH), sha256_hex(source))
        size = os.path.getsize(OUTPUT_PATH)
        self.assertLessEqual(size, 1_048_576, "output over 1 MiB")
        with open(OUTPUT_PATH, "rb") as handle:
            data = handle.read()
        self.assertTrue(data.startswith(b"\xff\xd8"), "missing JPEG SOI")
        self.assertTrue(data.endswith(b"\xff\xd9"), "missing JPEG EOI")
        import main as entry
        width, height = entry.read_jpeg_dimensions(data)
        self.assertEqual((width, height), (1024, 1024))

    def test_gate_rejects_bad_inputs(self):
        import main as entry
        with self.assertRaises(ValueError):
            entry.verify_image(b"not a jpeg at all")
        with self.assertRaises(ValueError):
            entry.verify_image(b"\xff\xd8" + b"\x00" * 100)


if __name__ == "__main__":
    unittest.main(verbosity=2)
