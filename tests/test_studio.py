import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from studio.core import Settings, plan_jobs, command, Batch, png_dimensions
import struct
import zlib


class StudioTests(unittest.TestCase):
    def test_batch_unique_and_reproducible_seed(self):
        with tempfile.TemporaryDirectory() as directory:
            settings = Settings(sys.executable, directory, count=3, seed=10)
            a, jobs = plan_jobs(settings)
            b, other = plan_jobs(settings)
            self.assertNotEqual(a, b)
            self.assertEqual([j["seed"] for j in jobs], [10, 11, 12])
            self.assertEqual([j["seed"] for j in jobs], [j["seed"] for j in other])
            self.assertEqual(len(set(j["image"] for j in jobs)), 3)
            self.assertEqual(json.loads((a / "manifest.json").read_text(encoding="utf-8")), jobs)
            args = command(settings, jobs[0])
            self.assertIn("--background", args)
            self.assertIn("--python-exit-code", args)
            self.assertEqual(args[-1], jobs[0]["config"])

    def test_queue_and_cancellation(self):
        with tempfile.TemporaryDirectory() as directory:
            batch = Batch(Settings(sys.executable, directory, count=2))
            batch.cancel()
            with patch.object(batch, "_render") as render:
                batch._run()
            render.assert_not_called()
            events = []
            while not batch.events.empty():
                events.append(batch.events.get_nowait())
            job_events = [j for kind, j in events if kind == "job"]
            self.assertEqual([j["status"] for j in job_events],
                             ["queued", "queued", "cancelled", "cancelled"])

    def test_png_validation(self):
        def chunk(name, data):
            return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "out.png"
            content = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            content += chunk(b"IDAT", zlib.compress(b"\x00\x00\x00\x00"))
            content += chunk(b"IEND", b"")
            path.write_bytes(content)
            self.assertEqual(png_dimensions(path), (1, 1))
            path.write_bytes(content[:-12])
            with self.assertRaises(ValueError):
                png_dimensions(path)

    def test_invalid_settings(self):
        with tempfile.TemporaryDirectory() as directory:
            for options in ({"count": 0}, {"percent": 40}, {"seed": -1}, {"samples": 0}, {"device": "bogus"}):
                with self.subTest(options=options), self.assertRaises(ValueError):
                    Settings(sys.executable, directory, **options).validate()

    def test_success_failure_and_cancelled_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            batch = Batch(Settings(sys.executable, directory, count=3))
            def fake_render(job):
                if job["index"] == 1:
                    Path(job["image"]).write_bytes(b"\x89PNG\r\n\x1a\n")
                    return "completed"
                Path(job["image"]).write_bytes(b"partial")
                batch.cancel()
                return "failed"
            with patch.object(batch, "_render", side_effect=fake_render):
                batch._run()
            manifest = next(Path(directory).glob("*/manifest.json"))
            jobs = json.loads(manifest.read_text(encoding="utf-8"))
            self.assertEqual([j["status"] for j in jobs], ["completed", "failed", "cancelled"])
            self.assertTrue(Path(jobs[0]["image"]).exists())
            self.assertFalse(Path(jobs[1]["image"]).exists())


if __name__ == "__main__":
    unittest.main()
