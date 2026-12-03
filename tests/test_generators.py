import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from common import rust_type
from generate_methods import method_file


class GeneratorTests(unittest.TestCase):
    def test_union_accepts_each_schema_type(self):
        self.assertEqual(rust_type(['Integer', 'String'], True), 'serde_json::Value')
        self.assertEqual(rust_type(['Integer', 'String'], False), 'Option<serde_json::Value>')
        generated = method_file({'name': 'sendMessage', 'fields': [
            {'name': 'chat_id', 'types': ['Integer', 'String'], 'required': True},
        ]})
        self.assertIn('pub chat_id: serde_json::Value', generated)

    def test_single_type_remains_typed(self):
        self.assertEqual(rust_type(['Array of Integer'], True), 'Vec<i64>')
        self.assertEqual(rust_type(['String'], False), 'Option<String>')


if __name__ == '__main__':
    unittest.main()
