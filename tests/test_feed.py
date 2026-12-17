import copy
import json
import unittest
from scripts.check_feed import ADDON_ID, RELEASE_ROOT, unique_object, validate


def entry(version='21.0.0'):
    return {'version': version, 'update_link': f'{RELEASE_ROOT}v{version}/News-Optimizer.xpi', 'update_hash': 'sha256:' + 'a'*64}


def feed(*entries):
    return {'addons': {ADDON_ID: {'updates': list(entries)}}}


class FeedTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(validate(feed()), 0)

    def test_valid(self):
        self.assertEqual(validate(feed(entry(), entry('21.0.1'))), 2)

    def test_duplicate_version(self):
        with self.assertRaises(ValueError):
            validate(feed(entry(), entry()))

    def test_downgrade(self):
        with self.assertRaises(ValueError):
            validate(feed(entry('22.0.0'), entry()))

    def test_wrong_id(self):
        with self.assertRaises(ValueError):
            validate({'addons': {'other': {'updates': []}}})

    def test_latest_link(self):
        e = entry(); e['update_link'] = RELEASE_ROOT + 'latest/News-Optimizer.xpi'
        with self.assertRaises(ValueError):
            validate(feed(e))

    def test_wrong_version_url(self):
        e = entry(); e['update_link'] = entry('22.0.0')['update_link']
        with self.assertRaises(ValueError):
            validate(feed(e))

    def test_http(self):
        e = entry(); e['update_link'] = e['update_link'].replace('https:', 'http:')
        with self.assertRaises(ValueError):
            validate(feed(e))

    def test_placeholder(self):
        e = entry(); e['update_hash'] = 'sha256:<SIGNED_XPI_SHA256>'
        with self.assertRaises(ValueError):
            validate(feed(e))

    def test_zero_hash(self):
        e = entry(); e['update_hash'] = 'sha256:' + '0'*64
        with self.assertRaises(ValueError):
            validate(feed(e))

    def test_unexpected_fields(self):
        e = entry(); e['extra'] = 1
        with self.assertRaises(ValueError):
            validate(feed(e))

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError):
            json.loads('{"addons":{},"addons":{}}', object_pairs_hook=unique_object)


if __name__ == '__main__':
    unittest.main()
