from app.crawler import fetch_page

def test_fetch_page_basic():
    result = fetch_page("https://example.com")
    assert result is not None
    assert "example" in result["title"].lower()
    assert len(result["content"]) > 0
