import contextlib
import hashlib
import io
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/chatgpt-visual-archive/scripts"))
import capture


class CaptureTests(unittest.TestCase):
    def test_private_link_rejected_before_browser_launch(self):
        with patch.object(sys, "argv", ["capture.py", "https://chatgpt.com/c/private-test"]), \
                patch.object(capture, "sync_playwright") as launch, \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            capture.main()
        self.assertEqual(error.exception.code, 2)
        launch.assert_not_called()

    def test_full_card_at_double_resolution_and_deduplication(self):
        with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
            browser = p.chromium.launch(channel="chrome")
            page = browser.new_page(device_scale_factor=2, offline=True)
            page.set_content("""
                <style>
                  section > div { width: 450px; height: 240px; border-radius: 10px }
                  .step { background: teal; height: 90px }
                </style>
                <section>
                  <div><pre>Code, not a diagram</pre></div>
                  <div><div class="step">Start</div>
                    <svg width="180" height="30"><path d="M90 0V30" stroke="black"/></svg>
                    <div class="step">Finish</div></div>
                </section>
            """)
            cards = capture.scan(page)
            self.assertEqual(len(cards), 1)
            folder = Path(tmp)
            for _ in range(2):
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    capture.capture(page, cards[0], folder)
                meta = json.loads(output.getvalue())
                self.assertEqual(meta["title"], "Start")
                self.assertIn("Finish", meta["tail"])
            png, = folder.glob("*.png")
            data = png.read_bytes()
            self.assertEqual(struct.unpack(">II", data[16:24]), (900, 480))
            self.assertEqual(png.stem, "chatgpt-" + hashlib.sha256(data).hexdigest()[:16])
            browser.close()
