
# SPDX-FileCopyrightText: 2026 Akito Yamada
# SPDX-License-Identifier: MIT

import unittest
import subprocess
import tempfile
import json
from pathlib import Path


class TestRSA(unittest.TestCase):

    def setUp(self):
        self.command = Path(__file__).resolve().parent / "rsa"
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def run_command(self, mode, data=""):
        return subprocess.run(
            [str(self.command), *mode],
            input=data,
            cwd=self.folder,
            capture_output=True,
            text=True
        )

    # 鍵生成のテスト
    def test_keygen(self):
        result = self.run_command(["keygen"])

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertNotEqual(result.stderr, "")

        self.assertTrue(
            (self.folder / "public.key").is_file()
        )
        self.assertTrue(
            (self.folder / "private.key").is_file()
        )

    # 暗号化のテスト
    def test_encrypt(self):
        key = self.run_command(["keygen"])
        self.assertEqual(key.returncode, 0)

        result = self.run_command(
            ["encrypt"], "Hello World\n"
        )

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")

        cipher = json.loads(result.stdout)

        self.assertIsInstance(cipher, list)
        self.assertEqual(len(cipher), 11)
        self.assertTrue(
            all(isinstance(x, int) for x in cipher)
        )

        self.assertNotEqual(
            cipher, list(map(ord, "Hello World"))
        )

    # 暗号化と復号のテスト
    def test_decrypt(self):
        key = self.run_command(["keygen"])
        self.assertEqual(key.returncode, 0)

        messages = [
            "Hello World",
            "ABC abc 123",
            "Hello!",
            "A B C",
            ""
        ]

        for message in messages:
            with self.subTest(message=message):

                encrypted = self.run_command(
                    ["encrypt"], message + "\n"
                )

                self.assertEqual(
                    encrypted.returncode, 0
                )

                decrypted = self.run_command(
                    ["decrypt"], encrypted.stdout
                )

                self.assertEqual(
                    decrypted.returncode, 0
                )

                self.assertEqual(
                    decrypted.stdout, message + "\n"
                )

                self.assertEqual(decrypted.stderr, "")

    # モード未指定のテスト
    def test_missing_mode(self):
        result = self.run_command([])

        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertNotEqual(result.stderr, "")

    # 不正なモードのテスト
    def test_invalid_mode(self):
        result = self.run_command(["invalid"])

        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertNotEqual(result.stderr, "")

    # 非ASCII文字のテスト
    def test_invalid_text(self):
        key = self.run_command(["keygen"])
        self.assertEqual(key.returncode, 0)

        result = self.run_command(
            ["encrypt"], "こんにちは"
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertNotEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
