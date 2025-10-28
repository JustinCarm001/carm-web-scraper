# carm-web-scraper

**Purpose:** Reusable web scraping utilities for CarmVisuals services

A Python package for scraping websites and extracting contact information, social media links, testimonials, and more. Built with rate limiting, retry logic, and ethical scraping practices.

## ✨ Features

- ðŸ•·ï¸ **Web Scraping** - Get HTML from any website with automatic retries
- ðŸ"§ **Contact Extraction** - Find emails, phones, addresses automatically
- ðŸ"± **Social Media** - Extract Instagram, LinkedIn, Facebook links
- âš¡ **Rate Limiting** - Be respectful with per-domain rate control
- ðŸ"„ **JavaScript Support** - Render dynamic pages with Selenium
- ðŸ'¬ **Testimonials** - Extract customer reviews from websites
- ðŸŽ¯ **Services** - Identify company services/offerings
- 🤖 **robots.txt** - Respect website crawling rules

## ðŸ"¦ Installation

### From GitHub (Recommended)

```bash
pip install git+https://github.com/yourusername/carm-web-scraper.git
```

### Local Development

```bash
# Clone the repo
git clone https://github.com/yourusername/carm-web-scraper.git
cd carm-web-scraper

# Install in editable mode
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"
```

## ðŸš€ Quick Start

### Basic Website Scraping

```python
from carm_web_scraper import WebScraper, ContactExtractor

# Create scraper with rate limiting
scraper = WebScraper(
    rate_limit={"requests_per_minute": 30},  # Max 30 requests/min
    respect_robots_txt=True,                  # Be respectful!
    timeout=10                                # 10 second timeout
)

# Get webpage HTML
html = scraper.get("https://example.com")

# Extract contact information
extractor = ContactExtractor()
contacts = extractor.extract(html)

print(contacts.emails)       # ["info@example.com"]
print(contacts.phones)       # ["+1-403-555-1234"]
print(contacts.social_links) # {"linkedin": [...], ...}
print(contacts.owner_name)   # "John Smith"

# Close when done
scraper.close()
```

### Using Context Manager (Recommended)

```python
from carm_web_scraper import WebScraper, ContactExtractor

with WebScraper(rate_limit={"requests_per_minute": 30}) as scraper:
    html = scraper.get("https://example.com")
    
    extractor = ContactExtractor()
    contacts = extractor.extract(html)
    
    for email in contacts.emails:
        print(f"Found email: {email}")
# Automatically closes!
```

### Scraping Multiple Websites

```python
from carm_web_scraper import WebScraper, ContactExtractor

websites = [
    "https://company1.com",
    "https://company2.com",
    "https://company3.com"
]

scraper = WebScraper()
extractor = ContactExtractor()

for url in websites:
    print(f"Scraping: {url}")
    html = scraper.get(url)
    
    if html:
        contacts = extractor.extract(html)
        print(f"  Found {len(contacts.emails)} emails")

scraper.close()
```

### JavaScript Rendering (Dynamic Sites)

```python
from carm_web_scraper import WebScraper

scraper = WebScraper()

# For sites that load content with JavaScript
html = scraper.get_dynamic("https://example.com", wait_time=3)

# Now HTML includes JavaScript-rendered content!
```

### Instagram Scraping

```python
from carm_web_scraper import InstagramScraper
import os

# Set up access token first!
os.environ['INSTAGRAM_ACCESS_TOKEN'] = 'your_token_here'

scraper = InstagramScraper()
post = scraper.get_post_data("https://www.instagram.com/p/ABC123/")

if post:
    print(f"Caption: {post.caption}")
    print(f"Likes: {post.likes_count}")
    print(f"Comments: {post.comments_count}")
```

### Extracting Testimonials

```python
from carm_web_scraper import WebScraper, TestimonialExtractor
from bs4 import BeautifulSoup

scraper = WebScraper()
html = scraper.get("https://example.com")
soup = BeautifulSoup(html, 'lxml')

extractor = TestimonialExtractor()
testimonials = extractor.extract(soup)

for testimonial in testimonials:
    print(f'"{testimonial.content}" - {testimonial.author}')

scraper.close()
```

## ðŸ"š Detailed Usage

### WebScraper Options

```python
from carm_web_scraper import WebScraper

scraper = WebScraper(
    rate_limit={"requests_per_minute": 30},  # Rate limiting
    respect_robots_txt=True,                  # Check robots.txt
    timeout=10,                               # Request timeout (seconds)
    max_retries=3,                            # Retry attempts
    user_agent="Mozilla/5.0..."               # Custom user agent
)
```

### ContactExtractor Methods

```python
from carm_web_scraper import ContactExtractor

extractor = ContactExtractor()

# Extract everything at once
contacts = extractor.extract(html)

# Or extract specific items
emails = extractor.extract_emails(text)
phones = extractor.extract_phones(text)
social = extractor.extract_social_links(soup)
owner = extractor.extract_owner_name(soup)
```

### Rate Limiter Usage

```python
from carm_web_scraper import RateLimiter

# Create rate limiter
limiter = RateLimiter(
    requests_per_minute=30,  # 30 requests per minute per domain
    adaptive=True            # Slow down if website is slow
)

# Before each request
limiter.wait_if_needed("https://example.com")
# This will automatically wait if you're going too fast!

# Get statistics
stats = limiter.get_stats()
print(stats)  # Shows requests per domain
```

### Finding Important Pages

```python
from carm_web_scraper import WebScraper

scraper = WebScraper()

# Find contact, about, team pages automatically
important_urls = scraper.get_important_urls(
    "https://example.com",
    keywords=['contact', 'about', 'team', 'leadership']
)

print(f"Found {len(important_urls)} important pages:")
for url in important_urls:
    print(f"  - {url}")

scraper.close()
```

## ðŸ"‹ Examples

See the `examples/` directory for complete working examples:

- `basic_scraping.py` - Simple website scraping
- `batch_scraping.py` - Scrape multiple sites
- `instagram_scraping.py` - Instagram post data

Run an example:
```bash
python examples/basic_scraping.py
```

## ðŸ§ª Testing

Run the test suite:

```bash
# Install test dependencies
pip install -e ".[test]"

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=carm_web_scraper --cov-report=html
```

## ðŸ"§ Configuration

### Environment Variables

For Instagram scraping, create a `.env` file:

```env
# Instagram Graph API Access Token
INSTAGRAM_ACCESS_TOKEN=your_token_here
```

### Getting Instagram Access Token

1. Create a [Facebook Developer](https://developers.facebook.com/) account
2. Create an app
3. Add Instagram Graph API product
4. Get a User Access Token
5. Exchange for Long-Lived Token (60 days)

See [Instagram Basic Display API docs](https://developers.facebook.com/docs/instagram-basic-display-api) for details.

## ðŸ"– API Reference

### WebScraper

```python
class WebScraper:
    """Main web scraping class."""
    
    def __init__(
        self,
        rate_limit: Optional[Dict[str, int]] = None,
        respect_robots_txt: bool = True,
        timeout: int = 10,
        max_retries: int = 3,
        user_agent: Optional[str] = None
    )
    
    def get(self, url: str, **kwargs) -> Optional[str]:
        """Get webpage HTML with retries."""
    
    def get_soup(self, url: str, **kwargs) -> Optional[BeautifulSoup]:
        """Get BeautifulSoup object."""
    
    def get_dynamic(self, url: str, wait_time: int = 3) -> Optional[str]:
        """Get JavaScript-rendered HTML."""
    
    def get_important_urls(
        self,
        base_url: str,
        keywords: Optional[List[str]] = None
    ) -> List[str]:
        """Find important pages."""
    
    def close(self):
        """Close the session."""
```

### ContactExtractor

```python
class ContactExtractor:
    """Extract contact information from HTML."""
    
    def extract(self, html: str) -> ContactInfo:
        """Extract all contact info."""
    
    def extract_emails(self, text: str) -> List[str]:
        """Extract email addresses."""
    
    def extract_phones(self, text: str) -> List[str]:
        """Extract phone numbers."""
    
    def extract_social_links(self, soup: BeautifulSoup) -> Dict[str, List[str]]:
        """Extract social media links."""
    
    def extract_owner_name(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract owner/principal name."""
```

### ContactInfo

```python
@dataclass
class ContactInfo:
    """Structured contact information."""
    emails: List[str]
    phones: List[str]
    addresses: List[str]
    social_links: Dict[str, List[str]]
    owner_name: Optional[str] = None
```

### RateLimiter

```python
class RateLimiter:
    """Control scraping frequency per domain."""
    
    def __init__(
        self,
        requests_per_minute: int = 30,
        adaptive: bool = True
    )
    
    def wait_if_needed(self, url: str):
        """Wait if rate limited."""
    
    def get_stats(self) -> Dict[str, Dict]:
        """Get request statistics."""
    
    def reset(self):
        """Clear tracking data."""
```

### InstagramScraper

```python
class InstagramScraper:
    """Scrape Instagram posts."""
    
    def get_post_data(self, post_url: str) -> Optional[InstagramPost]:
        """Get data for a single post."""
    
    def get_posts_from_links(self, links: List[str]) -> List[InstagramPost]:
        """Get data for multiple posts."""
```

## âš ï¸ Important Notes

### Ethical Scraping

- ✅ **Always respect robots.txt** - Use `respect_robots_txt=True`
- ✅ **Rate limit your requests** - Don't overwhelm servers
- ✅ **Identify yourself** - Use a proper user agent
- ✅ **Cache results** - Don't re-scrape unnecessarily
- âŒ **Don't violate Terms of Service** - Check website TOS first

### Legal Considerations

- Web scraping exists in a legal gray area
- Always check the website's Terms of Service
- Respect copyright and intellectual property
- Don't scrape personal data without permission
- Consider using official APIs when available

### Limitations

- **LinkedIn/Facebook**: Basic scraping only. Use official APIs for production.
- **Instagram**: Requires API access token
- **Dynamic content**: May not work on all JavaScript-heavy sites
- **CAPTCHA**: Cannot bypass CAPTCHA challenges
- **Authentication**: Cannot handle logged-in content

## ðŸ› ï¸ Development

### Project Structure

```
carm-web-scraper/
â"œâ"€â"€ carm_web_scraper/
â"‚   â"œâ"€â"€ __init__.py          # Package exports
â"‚   â"œâ"€â"€ scraper.py           # Main WebScraper class
â"‚   â"œâ"€â"€ extractors.py        # Contact extraction
â"‚   â"œâ"€â"€ rate_limiter.py      # Rate limiting
â"‚   â""â"€â"€ scrapers.py          # Social media scrapers
â"œâ"€â"€ examples/
â"‚   â"œâ"€â"€ basic_scraping.py
â"‚   â"œâ"€â"€ batch_scraping.py
â"‚   â""â"€â"€ instagram_scraping.py
â"œâ"€â"€ tests/
â"‚   â""â"€â"€ test_scraper.py
â"œâ"€â"€ requirements.txt
â"œâ"€â"€ setup.py
â""â"€â"€ README.md
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Run tests: `pytest tests/ -v`
6. Submit a pull request

### Code Style

We use:
- **Black** for code formatting
- **Flake8** for linting
- **MyPy** for type checking

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Format code
black carm_web_scraper/

# Lint
flake8 carm_web_scraper/

# Type check
mypy carm_web_scraper/
```

## ðŸ"„ Changelog

### Version 0.1.0 (Current)

- Initial release
- WebScraper with rate limiting
- Contact extraction (emails, phones)
- Social media link extraction
- Instagram post scraping
- Testimonial extraction
- Service extraction
- Basic LinkedIn/Facebook support

## ðŸ"ž Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/carm-web-scraper/issues)
- **Email**: justin@carmvisuals.com

## ðŸ" License

Proprietary - Carm Visuals

© 2024 Carm Visuals. All rights reserved.

---

**Built with ❤️ by Justin @ Carm Visuals**
