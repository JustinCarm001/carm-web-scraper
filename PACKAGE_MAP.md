# carm-web-scraper - Visual Package Map

## ðŸ"¦ Package Overview

```
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚         carm-web-scraper Package             â"‚
â"‚      (Reusable Web Scraping Library)         â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"¬â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
                       â"‚
        â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"¼â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
        â"‚              â"‚              â"‚
        â–¼              â–¼              â–¼
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"  â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"  â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚ Library  â"‚  â"‚   CLI    â"‚  â"‚ Examples â"‚
â"‚  Usage   â"‚  â"‚   Tool   â"‚  â"‚  Scripts  â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜  â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜  â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
```

## ðŸ—‚ï¸ File Structure & Purpose

```
carm-web-scraper/
â"‚
â"œâ"€â"€ ðŸ"„ README.md                    â† Full documentation (START HERE!)
â"œâ"€â"€ ðŸš€ QUICKSTART.md                â† 5-minute quick start
â"œâ"€â"€ ðŸ"Š BUILD_SUMMARY.md             â† What we built (THIS FILE)
â"œâ"€â"€ ðŸ"§ setup.py                     â† Installation configuration
â"œâ"€â"€ ðŸ"‹ requirements.txt             â† Dependencies list
â"œâ"€â"€ ðŸš« .gitignore                   â† Git ignore patterns
â"‚
â"œâ"€â"€ ðŸ"¦ carm_web_scraper/          â† MAIN PACKAGE CODE
â"‚   â"‚
â"‚   â"œâ"€â"€ __init__.py               â† Package entry point
â"‚   â"‚                                  (what you import)
â"‚   â"‚
â"‚   â"œâ"€â"€ ðŸ•·ï¸ scraper.py             â† WebScraper class
â"‚   â"‚                                  - Get HTML from websites
â"‚   â"‚                                  - Rate limiting
â"‚   â"‚                                  - Automatic retries
â"‚   â"‚                                  - JavaScript rendering
â"‚   â"‚
â"‚   â"œâ"€â"€ ðŸ"§ extractors.py          â† Extract information
â"‚   â"‚                                  - ContactExtractor (emails, phones)
â"‚   â"‚                                  - TestimonialExtractor (reviews)
â"‚   â"‚                                  - ServiceExtractor (offerings)
â"‚   â"‚
â"‚   â"œâ"€â"€ â³ rate_limiter.py         â† Rate limiting logic
â"‚   â"‚                                  - Per-domain tracking
â"‚   â"‚                                  - Requests per minute control
â"‚   â"‚                                  - Automatic delays
â"‚   â"‚
â"‚   â"œâ"€â"€ ðŸ"± scrapers.py            â† Social media scrapers
â"‚   â"‚                                  - InstagramScraper
â"‚   â"‚                                  - LinkedInScraper
â"‚   â"‚                                  - FacebookScraper
â"‚   â"‚
â"‚   â""â"€â"€ ðŸ–¥ï¸ cli.py                 â† Command-line tool
â"‚                                      - carm-scraper command
â"‚                                      - Batch processing
â"‚
â"œâ"€â"€ ðŸ"š examples/                   â† Working examples
â"‚   â"œâ"€â"€ basic_scraping.py          â† Simple scraping
â"‚   â"œâ"€â"€ batch_scraping.py          â† Multiple websites
â"‚   â""â"€â"€ instagram_scraping.py      â† Instagram posts
â"‚
â""â"€â"€ ðŸ§ª tests/                      â† Unit tests
    â""â"€â"€ test_scraper.py             â† Test suite
```

## ðŸ"„ Data Flow Diagram

### How Scraping Works

```
USER CODE
    â"‚
    â"‚ from carm_web_scraper import WebScraper
    â"‚ scraper = WebScraper()
    â"‚
    â–¼
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚   WebScraper               â"‚
â"‚   scraper.get(url)         â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"¬â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
           â"‚
           â"‚ Check rate limit
           â–¼
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚   RateLimiter              â"‚
â"‚   wait_if_needed()         â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"¬â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
           â"‚
           â"‚ OK to proceed
           â–¼
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚   HTTP Request             â"‚
â"‚   GET https://example.com  â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"¬â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
           â"‚
           â"‚ Retry if fails
           â–¼
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚   HTML Response            â"‚
â"‚   <html>...</html>         â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"¬â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
           â"‚
           â"‚ Pass to extractor
           â–¼
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚   ContactExtractor         â"‚
â"‚   extract(html)            â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"¬â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
           â"‚
           â"‚ Parse & extract
           â–¼
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚   ContactInfo              â"‚
â"‚   - emails: [...]          â"‚
â"‚   - phones: [...]          â"‚
â"‚   - social_links: {...}    â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"¬â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
           â"‚
           â"‚ Return to user
           â–¼
USER CODE
print(contacts.emails)
```

## ðŸ"Œ How to Import & Use

### Method 1: Import Everything

```python
from carm_web_scraper import (
    WebScraper,
    ContactExtractor,
    RateLimiter,
    InstagramScraper
)

scraper = WebScraper()
extractor = ContactExtractor()
```

### Method 2: Import Package

```python
import carm_web_scraper as scraper

scraper.WebScraper()
scraper.ContactExtractor()
```

### Method 3: Import Specific Module

```python
from carm_web_scraper.scraper import WebScraper
from carm_web_scraper.extractors import ContactExtractor
```

## ðŸ› ï¸ Component Dependencies

```
WebScraper
    â"‚
    â"œâ"€â"€ uses â†' RateLimiter
    â"œâ"€â"€ uses â†' requests (external)
    â""â"€â"€ uses â†' selenium (for JavaScript)

ContactExtractor
    â"œâ"€â"€ uses â†' BeautifulSoup (external)
    â""â"€â"€ uses â†' regex patterns

InstagramScraper
    â"œâ"€â"€ uses â†' requests (external)
    â""â"€â"€ needs â†' INSTAGRAM_ACCESS_TOKEN (env)

CLI Tool
    â"œâ"€â"€ uses â†' WebScraper
    â"œâ"€â"€ uses â†' ContactExtractor
    â""â"€â"€ uses â†' argparse (built-in)
```

## ðŸŽ¯ Use Cases

### Use Case 1: Scrape Company Website

```
Goal: Get contact info from company website

Steps:
1. Create WebScraper
2. Get HTML from website
3. Use ContactExtractor
4. Get emails, phones, social links

Code:
scraper = WebScraper()
html = scraper.get("https://company.com")
contacts = ContactExtractor().extract(html)
```

### Use Case 2: Batch Process Companies

```
Goal: Scrape 100 companies

Steps:
1. Load list of URLs
2. Create scraper with rate limiting
3. Loop through URLs
4. Extract contacts for each
5. Save results

Code:
scraper = WebScraper(rate_limit={"requests_per_minute": 30})
for url in urls:
    html = scraper.get(url)
    contacts = extractor.extract(html)
    save_to_json(contacts)
```

### Use Case 3: Get Instagram Engagement

```
Goal: Analyze Instagram post performance

Steps:
1. Get Instagram access token
2. Create InstagramScraper
3. Get post data
4. Analyze likes, comments

Code:
scraper = InstagramScraper()
post = scraper.get_post_data(url)
print(f"Engagement: {post.likes_count + post.comments_count}")
```

## ðŸ"Š Comparison: Old vs New

### Old Code (Marketing Project)

```
website_collector.py (400 lines)
    - WebsiteCollector class
    - Rate limiting (basic)
    - Contact extraction
    - Social links
    - Testimonials
    - All in one file!

social_media_scraper.py (200 lines)
    - Instagram only
    - Basic structure

scraper.py (100 lines)
    - Command-line script
    - Batch processing
```

**Problems:**
- âŒ Tightly coupled
- âŒ Hard to reuse
- âŒ No tests
- âŒ No documentation
- âŒ Can't install with pip

### New Package (carm-web-scraper)

```
scraper.py (250 lines)
    - WebScraper class
    - Smart rate limiting
    - Automatic retries
    - JavaScript support

extractors.py (300 lines)
    - ContactExtractor
    - TestimonialExtractor
    - ServiceExtractor
    - Separated concerns!

rate_limiter.py (150 lines)
    - RateLimiter class
    - Per-domain tracking
    - Statistics

scrapers.py (200 lines)
    - InstagramScraper
    - LinkedInScraper
    - FacebookScraper

cli.py (100 lines)
    - Command-line tool
    - Proper argument parsing

Plus:
- tests/ (100 lines)
- examples/ (200 lines)
- Documentation (2000+ lines)
```

**Benefits:**
- âœ… Modular & reusable
- âœ… Well tested
- âœ… Fully documented
- âœ… Can install with pip
- âœ… Professional structure
- âœ… Easy to maintain

## ðŸš€ Integration with Your Architecture

### How This Fits Into Your Services

```
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚   scraper-service (Week 3)        â"‚
â"‚                                   â"‚
â"‚   from carm_web_scraper import  â"‚
â"‚       WebScraper, ContactExtractor â"‚
â"‚                                   â"‚
â"‚   def scrape_companies():        â"‚
â"‚       scraper = WebScraper()     â"‚
â"‚       # ... use it!               â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
           â"‚
           â"‚ uses
           â–¼
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚   carm-web-scraper              â"‚
â"‚   (Shared Package)               â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
           â"‚
           â"‚ also used by
           â–¼
â"Œâ"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"
â"‚   research-agent (Week 2)        â"‚
â"‚   draft-agent (Week 4)           â"‚
â"‚   Any other service needing      â"‚
â"‚   web scraping!                  â"‚
â""â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"€â"˜
```

## ðŸ"– Learning Resources

### For Understanding the Code

1. **Start with**: `QUICKSTART.md`
2. **Then read**: `README.md`
3. **Look at**: `examples/basic_scraping.py`
4. **Try running**: `python examples/basic_scraping.py`
5. **Read code**: Start with `scraper.py`

### For Understanding Concepts

- **What is a package?** A collection of Python modules
- **What is a module?** A single .py file
- **What is a class?** A blueprint for creating objects
- **What is pip?** Python's package installer

### For Understanding Structure

```
Package = Toolbox
    â"‚
    â""â"€â"€ Module = Tool Category (scraper.py)
            â"‚
            â""â"€â"€ Class = Individual Tool (WebScraper)
                    â"‚
                    â""â"€â"€ Method = Tool Action (get(), extract())
```

## âœ… Checklist for Using This Package

- [ ] Read QUICKSTART.md
- [ ] Install package: `pip install -e .`
- [ ] Run basic example: `python examples/basic_scraping.py`
- [ ] Try importing in Python: `from carm_web_scraper import WebScraper`
- [ ] Try CLI tool: `carm-scraper scrape https://example.com`
- [ ] Run tests: `pytest tests/ -v`
- [ ] Read full README.md
- [ ] Start using in your services!

---

**Questions?** Check BUILD_SUMMARY.md for detailed explanations!
