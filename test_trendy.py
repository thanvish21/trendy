from trendy import render


def test_render_empty():
    assert "No trending" in render([])


def test_render_items():
    out = render([{
        "full_name": "a/b", "stargazers_count": 42, "language": "Python",
        "description": "x" * 100, "html_url": "https://github.com/a/b",
    }])
    assert "a/b" in out and "42" in out and "..." in out


if __name__ == "__main__":
    test_render_empty()
    test_render_items()
    print("ok")
