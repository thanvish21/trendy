from trendy import render


def test_render_empty():
    assert "No trending" in render([])


def test_render_items():
    out = render([{
        "full_name": "a/b", "stargazers_count": 42, "language": "Python",
        "description": "x" * 100, "html_url": "https://github.com/a/b",
    }])
    assert "a/b" in out and "42" in out and "..." in out


def test_missing_metadata():
    item = {"full_name": "a/b", "stargazers_count": 11,
            "html_url": "https://github.com/a/b", "description": None}
    output = render([item])
    assert "[-]" in output and item["html_url"] in output


if __name__ == "__main__":
    test_render_empty()
    test_render_items()
    test_missing_metadata()
    print("ok")
