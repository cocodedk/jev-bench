"""Image cases: validation, the request payload, and that results never hold the picture."""
import base64
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from jev_bench import config, providers, runner

PNG = config.PNG_SIGNATURE + b"pixels"
MODEL = {"name": "m", "adapter": config.DECISIONS_ADAPTER, "model": "v"}


class ImageTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "pics").mkdir()
        (self.root / "pics/a.png").write_bytes(PNG)
        self.dataset = {"name": "img", "labels": ["red", "blue"], "instructions": "Name the colour",
                        "cases": [{"id": "1", "image": "pics/a.png", "expected": "red"}]}
        self.settings = {"dataset": "data.json", "models": [MODEL], "warmups": 0}

    def load(self):
        (self.root / "data.json").write_text(json.dumps(self.dataset))
        (self.root / "experiment.json").write_text(json.dumps(self.settings))
        return config.load_experiment(self.root / "experiment.json")

    def test_rejects_bad_image_cases(self):
        bad = [{"id": "1", "image": "pics/a.png", "text": "t", "expected": "red"},
               {"id": "1", "expected": "red"},
               {"id": "1", "image": "../a.png", "expected": "red"},
               {"id": "1", "image": "pics/a.jpg", "expected": "red"}]
        for case in bad:
            with self.subTest(case=case), self.assertRaises(ValueError):
                config.validate_dataset({**self.dataset, "cases": [case]})
        (self.root / "pics/a.png").write_bytes(b"not a png")
        with self.assertRaises(ValueError):
            self.load()
        (self.root / "pics/a.png").write_bytes(PNG)
        self.settings["models"] = [{"name": "c", "adapter": "classifier.dev", "model": "jev"}]
        with self.assertRaises(ValueError):
            self.load()

    def test_payload_sends_the_image_as_the_whole_state(self):
        image = self.load().images["1"]
        self.assertEqual(base64.b64decode(image), PNG)
        payload = providers.make_payload(MODEL, self.dataset, "pics/a.png", image)
        self.assertEqual(payload["state"], providers.IMAGE_REF)
        self.assertEqual(payload["assets"], {providers.IMAGE_REF: {"type": "image", "format": "png", "data_base64": image}})
        for name in ("sanity-image", "decisions-image"):  # the provider reads the name anywhere in the question text
            data = json.loads((Path(__file__).parent.parent / "datasets" / f"{name}.json").read_text())
            self.assertNotIn(providers.IMAGE_REF, json.dumps({k: data[k] for k in ("instructions", "criteria", "labels")}))
        self.assertNotIn("assets", providers.make_payload(MODEL, self.dataset, "text"))

    def test_runner_sends_image_but_never_records_it(self):
        experiment, sent = self.load(), []
        def execute(request, _timeout):
            sent.append((request["text"], request["image"]))
            return {"ok": True, "label": "red", "confidence": 1, "returned_model": None, "latency_ms": 1, "wall_ms": 1}
        with contextlib.redirect_stdout(io.StringIO()):
            runner.run_experiment(experiment, self.root / "out", execute)
        self.assertEqual(sent, [(None, experiment.images["1"])])
        for path in (self.root / "out").iterdir():
            self.assertNotIn(experiment.images["1"], path.read_text(), path.name)
