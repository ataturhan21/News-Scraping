"""Offline demo: builds a search link, reads 3 sample pages through HTTP, and checks the saved datasets.

It never contacts the news site. The sample pages are made up and served from this computer.
"""
import csv
import http.server
import pathlib
import sys
import threading

from article_content import fetch_article_text
from search_url import build_search_url

ROOT = pathlib.Path(__file__).resolve().parent
PAGES = {
    "/current": '<div class="news-content readingTime"><p>Örnek haber.</p><p>İkinci paragraf.</p></div>',
    "/older": '<div class="news-detail-text"><p>Eski sayfa düzeni.</p></div>',
}


class SamplePages(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        page = PAGES.get(self.path)
        self.send_response(200 if page else 404)
        self.end_headers()
        self.wfile.write((page or "not found").encode("utf-8"))

    def log_message(self, *args):
        pass


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def main():
    csv.field_size_limit(sys.maxsize)
    url = build_search_url(1, ["saldırı", "şiddet", "yaralama"], "or", "01/01/2016", "31/12/2016", "gundem")
    assert "&or=saldırı%20şiddet%20yaralama" in url and "startDate=01/01/2016" in url
    print("1. Search link for the notebook's example, page 1:")
    print("   " + url)

    server = http.server.ThreadingHTTPServer(("localhost", 0), SamplePages)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://localhost:{server.server_port}"
    print("2. Article text from 3 sample pages:")
    current, older = fetch_article_text(base + "/current"), fetch_article_text(base + "/older")
    assert current == "Örnek haber.\nİkinci paragraf." and older == "Eski sayfa düzeni."
    print("   current page layout: " + current.replace("\n", " / "))
    print("   older page layout:   " + older)
    try:
        fetch_article_text(base + "/missing")
    except Exception as error:
        assert "404" in str(error)
        print("   missing page:        refused (HTTP 404), nothing saved")
    else:
        raise AssertionError("a missing page must be refused")
    server.shutdown()

    print("3. Saved datasets (murder news, 1 file per year):")
    total = with_text = 0
    for year in range(2014, 2023):
        found = rows(next((ROOT / "outputs/without detailed content/csv").glob(f"scraped_urls-cinayet-{year}-*.csv")))
        full = rows(next((ROOT / "outputs/with detailed content/csv").glob(f"*-cinayet-{year}-*.csv")))
        assert [row["url"] for row in found] == [row["url"] for row in full], f"{year}: the links must match"
        texts = sum(bool(row["long-content"].strip()) for row in full)
        print(f"   {year}: {len(full):5,} articles, {texts:5,} with full text")
        total, with_text = total + len(full), with_text + texts
    print(f"OK: 3 sample pages handled and {total:,} saved articles checked, {with_text:,} with full text")


if __name__ == "__main__":
    main()
