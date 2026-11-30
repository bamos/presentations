import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError


spec = importlib.util.spec_from_file_location(
    "check_urls", Path(__file__).resolve().parents[1] / "check-urls.py"
)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)
URL = "https://example.com/paper"


def response():
    result = MagicMock()
    result.__enter__.return_value.status = 200
    return result


def http_error(status, headers=None):
    return HTTPError(URL, status, "error", headers or {}, None)


class LinkChecks(unittest.TestCase):
    def test_urls_in_html_markdown_and_plain_text(self):
        cases = [
            (f'<a href="{URL}">Beam model</a>', URL),
            (f"<a href='{URL}'>Beam model</a>", URL),
            (f"[Paper]({URL}).", URL),
            (f"<{URL}>", URL),
            (f"See {URL}.", URL),
            (f'<a href="{URL}?a=1&amp;b=2">Paper</a>', URL + "?a=1&b=2"),
        ]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(checker.extract_urls(text), [expected])

    def test_get_fallback_for_rejected_head(self):
        for status in (403, 404, 405, 503):
            with self.subTest(status=status), patch.object(
                checker.url_request, "urlopen", side_effect=[http_error(status), response()]
            ) as request:
                self.assertEqual(checker.check_url_target(URL), (True, "HTTP 200"))
                self.assertEqual(
                    [call.args[0].method for call in request.call_args_list], ["HEAD", "GET"]
                )

    def test_temporary_errors_and_timeouts_are_retried(self):
        for failure in (http_error(503), http_error(429), TimeoutError()):
            with self.subTest(failure=failure), patch.object(
                checker.url_request, "urlopen", side_effect=[failure, failure, response()]
            ), patch.object(checker.time, "sleep"):
                self.assertEqual(checker.check_url_target(URL), (True, "HTTP 200"))

    def test_persistent_server_errors_still_fail(self):
        with patch.object(
            checker.url_request, "urlopen", side_effect=http_error(503)
        ) as request, patch.object(checker.time, "sleep"):
            self.assertEqual(checker.check_url_target(URL), (False, "HTTP 503"))
            self.assertEqual(request.call_count, 4)

    def test_missing_and_forbidden_urls_still_fail(self):
        for status in (403, 404, 410):
            with self.subTest(status=status), patch.object(
                checker.url_request, "urlopen", side_effect=http_error(status)
            ) as request:
                self.assertEqual(checker.check_url_target(URL), (False, f"HTTP {status}"))
                self.assertEqual(request.call_count, 2)

    def test_browser_challenge_is_unverified(self):
        with patch.object(
            checker.url_request, "urlopen",
            side_effect=http_error(403, {"cf-mitigated": "challenge"}),
        ):
            result, info = checker.check_url_target(URL)
            self.assertIsNone(result)
            self.assertIn("verify manually", info)

    def test_full_check_retains_file_errors_and_reports_unverified_urls(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            presentations = root / "_presentations"
            presentations.mkdir()
            (presentations / "talk.md").write_text(
                f'---\nabstract: >-\n  <a href="{URL}">Paper</a>\npdf: talk.pdf\n---\n'
            )
            with patch.object(checker, "ROOT", root), patch.object(
                checker, "PRESENTATIONS_DIR", presentations
            ), patch.object(checker, "yaml", None), patch.object(
                checker, "check_url_target", return_value=(None, "browser challenge")
            ) as check:
                for pdf_exists in (False, True):
                    if pdf_exists:
                        (presentations / "talk.pdf").touch()
                    stdout, stderr = io.StringIO(), io.StringIO()
                    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                        code = checker.main()
                    self.assertEqual(code, 0 if pdf_exists else 1)
                    self.assertIn("Warning:", stderr.getvalue())
                    if pdf_exists:
                        self.assertIn("1 unverified URLs; no errors", stdout.getvalue())
                    else:
                        self.assertIn("talk.pdf --- not found", stderr.getvalue())
                self.assertEqual([call.args[0] for call in check.call_args_list], [URL, URL])


if __name__ == "__main__":
    unittest.main()
