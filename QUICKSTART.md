# Quick Start Guide - carm-web-scraper

## ðŸš€ Get Started in 5 Minutes

### 1. Install the Package

```bash
pip install git+https://github.com/yourusername/carm-web-scraper.git
```

Or for local development:
```bash
cd "path/to/carm-web-scraper"
pip install -e .
```

### 2. Basic Example

Create a file called `test_scraper.py`:

```python
from carm_web_scraper import WebScraper, ContactExtractor

# Create scraper
scraper = WebScraper(rate_limit={"requests_per_minute": 30})

# Scrape a website
html = scraper.get("https://example.com")

# Extract contacts
extractor = ContactExtractor()
contacts = extractor.extract(html)

# Print results
print(f"Emails: {contacts.emails}")
print(f"Phones: {contacts.phones}")

scraper.close()
```

Run it:
```bash
python test_scraper.py
```

### 3. That's It!

You're now scraping websites! 🎉

## 📚 Next Steps

- Read the [full README](README.md)
- Check out [examples/](examples/)
- Run the tests: `pytest tests/ -v`

## ❓ Common Issues

### ModuleNotFoundError

```bash
pip install -e .
```

### Instagram scraping not working

You need an access token. See [README.md](README.md#getting-instagram-access-token) for setup.

### Rate limiting errors

Lower your `requests_per_minute`:
```python
scraper = WebScraper(rate_limit={"requests_per_minute": 10})
```
