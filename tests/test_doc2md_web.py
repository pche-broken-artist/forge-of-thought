"""
A web address as an input of doc2md (POS.1040, SOL.0220): the one
page is downloaded into a directory and converted like a file. What
markitdown makes of the page is not tested, only the download and the
script's own refusals. No test leaves the machine: the page is served
by a server the test starts on 127.0.0.1.
"""
import http.server
import socket
import threading

import pytest

PAGE = b"<html><body><h1>An article</h1><p>Its text.</p></body></html>"


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(PAGE)))
        self.end_headers()
        self.wfile.write(PAGE)

    def log_message(self, *args):
        pass


@pytest.fixture
def site():
    """A server on 127.0.0.1 that answers every address with one page;
    its base address."""
    server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()
    server.server_close()


def test_a_page_is_downloaded_under_the_name_given(tmp_path, load_script, site):
    got = load_script("doc2md").fetch_url(f"{site}/articles/an-article/", "article", tmp_path)
    assert got == tmp_path / "article.html"
    assert got.read_bytes() == PAGE


def test_without_a_name_the_last_part_of_the_address_names_the_file(tmp_path, load_script, site):
    got = load_script("doc2md").fetch_url(f"{site}/articles/an-article/", None, tmp_path)
    assert got == tmp_path / "an-article.html"


def test_an_address_nothing_answers_fails_and_writes_nothing(tmp_path, load_script):
    with socket.socket() as s:      # a port that was free a moment ago
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    got = load_script("doc2md").fetch_url(f"http://127.0.0.1:{port}/page", "page", tmp_path)
    assert got is None
    assert list(tmp_path.iterdir()) == []


def test_a_dry_run_downloads_nothing(tmp_path, run_script):
    r = run_script("doc2md", "http://127.0.0.1:9/page", "--name", "page", "-o", tmp_path / "out", "--dry-run")
    assert r.returncode == 0
    assert "would download" in r.stdout
    assert not (tmp_path / "out").exists()


def test_a_name_with_two_addresses_is_refused(tmp_path, run_script):
    r = run_script("doc2md", "http://127.0.0.1:9/a", "http://127.0.0.1:9/b", "--name", "page", "--dry-run")
    assert r.returncode == 1
    assert "exactly one web address" in r.stderr
