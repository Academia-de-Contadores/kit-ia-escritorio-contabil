import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from scripts import publicar_chatgpt as pub


def archive(body, compression=zipfile.ZIP_STORED):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", compression) as z:
        z.writestr("skills/exemplo/SKILL.md", body)
    return out.getvalue()


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / pub.NAME
        self.data = archive("novo")
        self.path.write_bytes(self.data)
        self.checksum = pub.digest(self.data)
        self.path.with_suffix(".zip.json").write_text(json.dumps({"zip_sha256": self.checksum}))
        self.sha = "a" * 40
        self.tag = "chatgpt-" + self.sha[:12]
        self.asset = {"state": "uploaded", "name": pub.NAME, "digest": "sha256:" + self.checksum}
        self.draft = {"draft": True, "assets": [self.asset], "tag_name": self.tag,
                      "target_commitish": self.sha}
        self.latest = {"tag_name": "old", "assets": [{"name": pub.NAME, "browser_download_url": "old"}]}
        for name in ("api", "download", "gh", "verify_public"):
            mock = patch.object(pub, name)
            setattr(self, name, mock.start())
            self.addCleanup(mock.stop)
        self.head = {"sha": self.sha}
        self.api.side_effect = [self.head, self.latest, self.draft, self.head, {}]
        self.download.return_value = archive("anterior")
        self.gh.side_effect = ["[]", "", "123"]

    def run_publish(self):
        pub.publish(self.sha, self.path)

    def test_unchanged_contents_ignore_compression(self):
        previous = archive("novo", zipfile.ZIP_DEFLATED)
        self.download.return_value = previous
        self.run_publish()
        self.gh.assert_not_called()
        self.verify_public.assert_called_once_with(pub.digest(previous))

    def test_new_content_promotes_verified_draft(self):
        self.run_publish()
        self.assertIn("--draft", self.gh.call_args_list[1].args)
        self.assertEqual(self.api.call_args.args[0], "releases/123")
        self.assertIn("make_latest=true", self.api.call_args.args)
        self.verify_public.assert_called_once_with(self.checksum)

    def test_resume_draft(self):
        self.gh.side_effect = [json.dumps([{"tagName": self.tag, "isDraft": True}]),
                               json.dumps({"targetCommitish": self.sha}), "", "123"]
        self.run_publish()
        self.assertIn("upload", self.gh.call_args_list[2].args)
        self.verify_public.assert_called_once_with(self.checksum)

    def test_invalid_digest_blocks_promotion(self):
        self.asset["digest"] = "sha256:bad"
        with self.assertRaisesRegex(RuntimeError, "integridade"):
            self.run_publish()
        self.assertEqual(self.api.call_count, 3)
        self.verify_public.assert_not_called()

    def test_bad_receipt_stops_before_upload(self):
        self.path.write_bytes(b"bad")
        with self.assertRaisesRegex(ValueError, "recibo"):
            self.run_publish()
        self.gh.assert_not_called()

    def test_newer_commit_blocks_promotion(self):
        self.api.side_effect = [self.head, self.latest, self.draft, {"sha": "newer"}]
        self.run_publish()
        self.verify_public.assert_not_called()
        self.assertEqual(self.api.call_count, 4)

    def test_non_current_commit_stops_early(self):
        self.api.side_effect = [{"sha": "newer"}]
        self.run_publish()
        self.gh.assert_not_called()
        self.download.assert_not_called()
