from pathlib import Path


WEB_DIR = Path(__file__).parent / "build" / "web"
INDEX_FILE = WEB_DIR / "index.html"
OLD_BROWSERFS_URL = b"https://pygame-web.github.io/cdn/0.9.3//browserfs.min.js"
NEW_BROWSERFS_URL = b"https://cdn.jsdelivr.net/npm/browserfs@1.4.3/dist/browserfs.min.js"


def main() -> None:
    if not INDEX_FILE.is_file():
        raise FileNotFoundError(f"Web build not found: {INDEX_FILE}")

    html = INDEX_FILE.read_bytes()
    if OLD_BROWSERFS_URL in html:
        INDEX_FILE.write_bytes(html.replace(OLD_BROWSERFS_URL, NEW_BROWSERFS_URL))
    elif NEW_BROWSERFS_URL not in html:
        raise ValueError(f"Expected BrowserFS script URL was not found in {INDEX_FILE}")

    (WEB_DIR / ".nojekyll").touch()


if __name__ == "__main__":
    main()
