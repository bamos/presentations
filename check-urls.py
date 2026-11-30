#!/usr/bin/env python3
"""Validate file references inside post front matter."""
from __future__ import annotations

from collections import defaultdict
from html import unescape
import re
import socket
import sys
import time
from pathlib import Path
from typing import Iterable, Tuple
from urllib.parse import urlparse
from urllib import error as url_error
from urllib import request as url_request

try:  # Prefer PyYAML when available, fall back otherwise.
    import yaml  # type: ignore
except ModuleNotFoundError:  # pragma: no cover - PyYAML optional
    yaml = None

ROOT = Path(__file__).resolve().parent
PRESENTATIONS_DIR = ROOT / "_presentations"
FRONT_MATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*", re.DOTALL)
URL_PATTERN = re.compile(r"https?://[^\s)\]<>\"']+", re.IGNORECASE)
URL_TIMEOUT = 10
RETRYABLE_STATUSES = {429, 500, 502, 503, 504}
DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:133.0) "
        "Gecko/20100101 Firefox/133.0"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}


def looks_like_url(value: str) -> bool:
    parsed = urlparse(value)
    return bool(parsed.scheme and parsed.netloc)


def looks_like_file(value: str) -> bool:
    candidate = value.strip()
    if not candidate:
        return False
    if any(ch.isspace() for ch in candidate):
        return False
    if looks_like_url(candidate):
        return False
    if candidate.startswith("#"):
        return False
    return "." in candidate or "/" in candidate


def iter_strings(value) -> Iterable[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, (list, tuple, set)):
        for item in value:
            yield from iter_strings(item)


def parse_front_matter(path: Path):
    text = path.read_text(encoding="utf-8")
    match = FRONT_MATTER_RE.match(text)
    if not match:
        raise ValueError("missing YAML front matter")
    raw = match.group(1)

    if yaml is not None:
        data = yaml.safe_load(raw) or {}
        if not isinstance(data, dict):
            raise ValueError("front matter is not a mapping")
        return data

    return _parse_simple_yaml(raw)


def extract_urls(value: str) -> list[str]:
    urls = []
    for match in URL_PATTERN.findall(unescape(value)):
        cleaned = match.rstrip(".,);]")
        urls.append(cleaned)
    return urls


def check_url_target(url: str) -> Tuple[bool | None, str]:
    """Return True for reachable, False for broken, or None for a browser challenge."""
    for attempt, method in enumerate(("HEAD", "GET", "GET", "GET")):
        try:
            req = url_request.Request(url, method=method, headers=DEFAULT_HEADERS)
            with url_request.urlopen(req, timeout=URL_TIMEOUT) as resp:
                status = getattr(resp, "status", getattr(resp, "code", None))
                if status is None:
                    return True, "reachable"
                if 200 <= status < 400:
                    return True, f"HTTP {status}"
                return False, f"HTTP {status}"
        except url_error.HTTPError as exc:
            exc.close()
            info = f"HTTP {exc.code}"
            if (
                method == "GET" and exc.code == 403
                and exc.headers.get("cf-mitigated") == "challenge"
            ):
                return None, "HTTP 403 browser challenge; verify manually"
            retry = exc.code in RETRYABLE_STATUSES
        except (url_error.URLError, TimeoutError) as exc:
            reason = getattr(exc, "reason", exc)
            retry = isinstance(reason, socket.timeout)
            if isinstance(reason, socket.timeout):
                info = "timeout"
            elif isinstance(reason, socket.gaierror):
                info = "DNS lookup failed"
            else:
                info = str(reason)
        if method == "HEAD":
            continue  # Some sites reject HEAD even when GET works.
        if retry and attempt < 3:
            time.sleep(attempt)
            continue
        return False, info
    return False, "unknown error"


def _parse_simple_yaml(raw: str):
    data = {}
    lines = raw.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.lstrip() != line:
            # Continuation line without a preceding block indicator.
            raise ValueError("unexpected indentation without block indicator")
        if ':' not in line:
            raise ValueError(f"unable to parse line: {line}")
        key, raw_value = line.split(':', 1)
        key = key.strip()
        value = raw_value.lstrip()

        if value in {'>-', '>|', '>', '|', '|-', '>-' }:
            block_lines = []
            i += 1
            while i < len(lines):
                next_line = lines[i]
                if not next_line.strip():
                    block_lines.append('')
                    i += 1
                    continue
                if next_line.startswith(' '):
                    block_lines.append(next_line.lstrip())
                    i += 1
                    continue
                break
            data[key] = '\n'.join(block_lines).strip()
            continue

        if value.startswith('[') and value.endswith(']'):
            inner = value[1:-1].strip()
            data[key] = [item.strip().strip("'\"") for item in inner.split(',') if item.strip()]
        elif (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
            data[key] = value[1:-1]
        else:
            data[key] = value
        i += 1

    return data


def main() -> int:
    errors = defaultdict(list)
    warnings = []
    checked = 0
    items_checked = 0

    for presentation in sorted(PRESENTATIONS_DIR.glob("*")):
        if not presentation.is_file() or presentation.suffix.lower() != ".md":
            continue
        items_checked += 1
        rel_post = presentation.relative_to(ROOT)
        try:
            data = parse_front_matter(presentation)
        except Exception as exc:  # pylint: disable=broad-except
            errors[str(rel_post)].append(f"front-matter --- {exc}")
            continue

        for key, value in data.items():
            for entry in iter_strings(value):
                if not isinstance(entry, str):
                    continue
                clean_entry = entry.strip()

                url_targets = set(extract_urls(clean_entry))
                if looks_like_url(clean_entry):
                    url_targets.add(clean_entry)

                for target_url in url_targets:
                    ok, info = check_url_target(target_url)
                    if ok is None:
                        warnings.append(f"{rel_post}: {key}: {target_url} --- {info}")
                    elif not ok:
                        errors[str(rel_post)].append(
                            f"{key}: {target_url} --- {info}"
                        )
                    checked += 1

                if looks_like_file(clean_entry):
                    candidates = [
                        ROOT / clean_entry,
                        PRESENTATIONS_DIR / clean_entry.lstrip("/"),
                    ]
                    found = False
                    outside_repo = False
                    for candidate in candidates:
                        target = candidate.resolve()
                        # ensure the path stays within repo root
                        try:
                            target.relative_to(ROOT)
                        except ValueError:
                            outside_repo = True
                            continue
                        if target.exists():
                            found = True
                            break
                    if not found:
                        reason = (
                            "outside repository" if outside_repo else "not found"
                        )
                        errors[str(rel_post)].append(
                            f"{key}: {clean_entry} --- {reason}"
                        )
                    checked += 1

    for warning in warnings:
        print(f"Warning: {warning}", file=sys.stderr)

    if errors:
        total_posts = len(errors)
        total_issues = sum(len(items) for items in errors.values())
        lines = []
        for post in sorted(errors):
            lines.append(f"=== {post}")
            for issue in errors[post]:
                lines.append(issue)
        print("\n".join(lines), file=sys.stderr)
        return 1

    result = f"{len(warnings)} unverified URLs; no errors" if warnings else "all exist"
    print(f"Checked {checked} references across {items_checked} presentations; {result}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
