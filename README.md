# Trendy

Find recently created GitHub projects from the terminal. Trendy ranks up to 15 repositories by total stars and excludes projects with 10 stars or fewer. It measures popularity within a creation window. It does not track daily star growth.

## Try it

Use Python 3.9+ with internet access. No packages, tokens or configuration files are required.

```sh
git clone https://github.com/thanvish21/trendy.git
cd trendy
python3 trendy.py
python3 trendy.py rust 30
python3 trendy.py "" 1
```

The first command after setup searches all languages over seven days. The second looks for Rust projects over 30 days. The empty argument removes the language filter for a one-day search. The cutoff uses a calendar date.

## From query to terminal

[trendy.py](trendy.py) builds a GitHub repository search with creation date, star count and optional language filters. It sends one anonymous request with a 15-second timeout. The renderer prints rank, stars, name, language and URL, shortening descriptions to 80 characters.

If no projects match, widen the window. If GitHub limits requests, wait before retrying. For a network error, check connectivity to api.github.com.

## Development

Run `python3 -B test_trendy.py` offline. The tests cover empty results, long descriptions and missing metadata.

Released under the [MIT license](LICENSE).
