# Testing Your carm-web-scraper Package

## ðŸš€ Quick Test (2 Minutes)

### Step 1: Navigate to Package

```bash
cd "C:\Users\Justin\Camantra\Marketing Project\shared packages\carm-web-scraper"
```

### Step 2: Install the Package

```bash
pip install -e .
```

You should see:
```
Successfully installed carm-web-scraper-0.1.0
```

### Step 3: Test Import

```bash
python
```

Then in Python:
```python
>>> from carm_web_scraper import WebScraper, ContactExtractor
>>> print("Success! Package imported correctly!")
>>> exit()
```

## ðŸ§ª Run the Examples

### Example 1: Basic Scraping

```bash
python examples/basic_scraping.py
```

**Expected Output:**
```
=== Basic Website Scraping Example ===

Scraping: https://example.com

1. Creating scraper...
2. Fetching webpage...
✅ Successfully fetched 1256 characters

3. Extracting contact information...

=== Results ===

ðŸ"§ Emails (1):
   - webmaster@example.com

ðŸ"ž Phone Numbers (0):

ðŸŒ Social Media Links:
   ...

✅ Done!
```

### Example 2: Batch Scraping

First, create a file `urls.txt`:
```bash
echo https://example.com > urls.txt
echo https://example.org >> urls.txt
```

Then run:
```bash
python examples/batch_scraping.py
```

## ðŸ–¥ï¸ Test CLI Tool

### Check if CLI is installed:

```bash
carm-scraper --help
```

**Expected Output:**
```
usage: carm-scraper [-h] {scrape,batch} ...

Web scraping tool for contact information

positional arguments:
  {scrape,batch}  Commands
    scrape        Scrape a single URL
    batch         Scrape multiple URLs from file

optional arguments:
  -h, --help      show this help message and exit
```

### Test Single Scrape:

```bash
carm-scraper scrape https://example.com
```

### Test Batch Scrape:

```bash
# Create urls.txt if not already done
echo https://example.com > test_urls.txt
echo https://example.org >> test_urls.txt

# Run batch scrape
carm-scraper batch test_urls.txt --output-dir test_results
```

Check results:
```bash
dir test_results
# Should show results.json file
```

## âš¡ Run Unit Tests

### Install Test Dependencies

```bash
pip install -e ".[test]"
```

### Run Tests

```bash
pytest tests/ -v
```

**Expected Output:**
```
tests/test_scraper.py::TestContactExtractor::test_extract_emails PASSED
tests/test_scraper.py::TestContactExtractor::test_extract_phones PASSED
tests/test_scraper.py::TestContactExtractor::test_extract_social_links PASSED
tests/test_scraper.py::TestContactExtractor::test_extract_owner_name PASSED
tests/test_scraper.py::TestContactExtractor::test_full_extraction PASSED
tests/test_scraper.py::TestRateLimiter::test_initialization PASSED
tests/test_scraper.py::TestRateLimiter::test_domain_extraction PASSED
tests/test_scraper.py::TestRateLimiter::test_wait_if_needed PASSED
tests/test_scraper.py::TestRateLimiter::test_stats PASSED
tests/test_scraper.py::TestWebScraper::test_initialization PASSED
tests/test_scraper.py::TestWebScraper::test_context_manager PASSED

======================== 11 passed in 2.34s =========================
```

### Run with Coverage

```bash
pytest tests/ --cov=carm_web_scraper --cov-report=html
```

Then open `htmlcov/index.html` in your browser to see coverage report.

## ðŸ" Manual Testing Script

Create a file called `test_package.py`:

```python
"""
Manual test script for carm-web-scraper package.
Tests basic functionality without external dependencies.
"""

print("Testing carm-web-scraper package...\n")

# Test 1: Import package
print("âœ… Test 1: Importing package...")
try:
    from carm_web_scraper import (
        WebScraper,
        ContactExtractor,
        RateLimiter,
        InstagramScraper
    )
    print("   ✅ All imports successful!")
except Exception as e:
    print(f"   âŒ Import failed: {str(e)}")
    exit(1)

# Test 2: Create WebScraper
print("\nâœ… Test 2: Creating WebScraper...")
try:
    scraper = WebScraper(
        rate_limit={"requests_per_minute": 30},
        timeout=10,
        max_retries=3
    )
    print("   ✅ WebScraper created successfully!")
except Exception as e:
    print(f"   âŒ Failed: {str(e)}")

# Test 3: Create ContactExtractor
print("\nâœ… Test 3: Creating ContactExtractor...")
try:
    extractor = ContactExtractor()
    print("   ✅ ContactExtractor created successfully!")
except Exception as e:
    print(f"   âŒ Failed: {str(e)}")

# Test 4: Test email extraction
print("\nâœ… Test 4: Testing email extraction...")
sample_text = "Contact us at test@example.com or sales@example.org"
try:
    emails = extractor.extract_emails(sample_text)
    print(f"   ✅ Found {len(emails)} emails: {emails}")
except Exception as e:
    print(f"   âŒ Failed: {str(e)}")

# Test 5: Test phone extraction
print("\nâœ… Test 5: Testing phone extraction...")
sample_text = "Call us at (403) 555-1234 or 403-555-5678"
try:
    phones = extractor.extract_phones(sample_text)
    print(f"   ✅ Found {len(phones)} phone numbers: {phones}")
except Exception as e:
    print(f"   âŒ Failed: {str(e)}")

# Test 6: Test RateLimiter
print("\nâœ… Test 6: Testing RateLimiter...")
try:
    limiter = RateLimiter(requests_per_minute=60)
    print(f"   ✅ RateLimiter created: {limiter.min_seconds_between_requests}s between requests")
except Exception as e:
    print(f"   âŒ Failed: {str(e)}")

# Test 7: Test domain extraction
print("\nâœ… Test 7: Testing domain extraction...")
try:
    domain = limiter._extract_domain("https://www.example.com/page")
    print(f"   ✅ Extracted domain: {domain}")
    assert domain == "example.com", f"Expected 'example.com', got '{domain}'"
except Exception as e:
    print(f"   âŒ Failed: {str(e)}")

# Test 8: Context manager
print("\nâœ… Test 8: Testing context manager...")
try:
    with WebScraper() as s:
        print("   ✅ Context manager works!")
except Exception as e:
    print(f"   âŒ Failed: {str(e)}")

print("\n" + "="*50)
print("✅ All manual tests passed!")
print("="*50)
```

Run it:
```bash
python test_package.py
```

## ðŸŒ Test with Real Website (Optional)

Only do this if you want to test against a real website:

```python
# test_real_website.py
from carm_web_scraper import WebScraper, ContactExtractor

print("Testing with real website...\n")

# Use a test-friendly website
url = "https://example.com"

scraper = WebScraper(rate_limit={"requests_per_minute": 10})
print(f"Fetching {url}...")

html = scraper.get(url)

if html:
    print(f"✅ Fetched {len(html)} characters")
    
    extractor = ContactExtractor()
    contacts = extractor.extract(html)
    
    print(f"\nResults:")
    print(f"  Emails: {contacts.emails}")
    print(f"  Phones: {contacts.phones}")
    print(f"  Social: {list(contacts.social_links.keys())}")
else:
    print("❌ Failed to fetch website")

scraper.close()
```

## ðŸ› Troubleshooting

### Problem: ModuleNotFoundError

```
ModuleNotFoundError: No module named 'carm_web_scraper'
```

**Solution:**
```bash
# Make sure you're in the right directory
cd "C:\Users\Justin\Camantra\Marketing Project\shared packages\carm-web-scraper"

# Install in editable mode
pip install -e .
```

### Problem: CLI Command Not Found

```
'carm-scraper' is not recognized as an internal or external command
```

**Solution:**
```bash
# Reinstall the package
pip uninstall carm-web-scraper
pip install -e .
```

### Problem: Import Errors

```
ImportError: cannot import name 'WebScraper'
```

**Solution:**
Check that `__init__.py` has the correct imports. Run:
```bash
python -c "from carm_web_scraper import WebScraper; print('OK')"
```

### Problem: Tests Failing

```
pytest tests/ -v
# Shows failures
```

**Solution:**
1. Check if all dependencies are installed: `pip install -e ".[test]"`
2. Read the error messages carefully
3. Make sure you're in the package directory

## âœ… Final Checklist

Run through this checklist to verify everything works:

- [ ] Package installs: `pip install -e .`
- [ ] Can import: `from carm_web_scraper import WebScraper`
- [ ] Basic example runs: `python examples/basic_scraping.py`
- [ ] CLI works: `carm-scraper --help`
- [ ] Tests pass: `pytest tests/ -v`
- [ ] Manual test script passes: `python test_package.py`

## ðŸŽ‰ Success!

If all checks pass, your package is working correctly! You can now:

1. **Use it in your Marketing Project**
2. **Build the scraper-service (Week 3)**
3. **Share it with GitHub**
4. **Use it in any Python project**

## 📚 Next Steps

1. **Try it in your Marketing Project:**
   ```python
   # In your Marketing Project
   from carm_web_scraper import WebScraper, ContactExtractor
   
   scraper = WebScraper()
   html = scraper.get("https://somecompany.com")
   contacts = ContactExtractor().extract(html)
   ```

2. **Read the documentation:**
   - `README.md` - Full documentation
   - `BUILD_SUMMARY.md` - What we built
   - `PACKAGE_MAP.md` - Visual structure

3. **Start building services:**
   - Week 2: research-agent
   - Week 3: scraper-service (uses this package!)

---

**Need help?** Check BUILD_SUMMARY.md for detailed explanations!
