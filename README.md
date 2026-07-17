# trendy 🔥

Trending GitHub repos in your terminal. Zero dependencies — Python stdlib only.

Finds the most-starred repos **created recently**, so you see what's blowing up *right now*, not what was hot in 2015.

## Install

```bash
curl -O https://raw.githubusercontent.com/thanvish21/trendy/main/trendy.py
chmod +x trendy.py
```

Or clone and alias it:

```bash
git clone https://github.com/thanvish21/trendy
echo 'alias trendy="python3 ~/trendy/trendy.py"' >> ~/.zshrc
```

## Usage

```bash
trendy              # top repos from the last 7 days
trendy python       # only Python repos
trendy rust 30      # Rust repos from the last 30 days
trendy "" 1         # any language, last 24 hours
```

Example output:

```
🔥 Trending repos — last 7 day(s), language: python

 1. ⭐   4213  someone/hot-new-thing  [Python]
      An agent framework that does the thing everyone wants
      https://github.com/someone/hot-new-thing
```

## How it works

One request to the GitHub search API: repos `created:>N-days-ago`, sorted by stars. No scraping, no tokens needed (unauthenticated rate limit: 10 searches/min — plenty for daily use).

## License

MIT
