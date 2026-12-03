import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch


class ExampleTests(unittest.TestCase):
    def test_examples_import_without_starting_network(self):
        folder = Path(__file__).resolve().parents[1] / 'example'
        with patch.dict(os.environ, {'BOT_TOKEN': 'test-token', 'WEBHOOK_SECRET': 'test-secret'}):
            for path in folder.glob('*.py'):
                with self.subTest(example=path.name):
                    runpy.run_path(str(path), run_name='example_smoke_test')
