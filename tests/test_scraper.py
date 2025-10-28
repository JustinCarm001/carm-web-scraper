"""
Unit tests for carm-web-scraper package.

Run with: pytest tests/ -v
"""

import pytest
from carm_web_scraper import (
    WebScraper,
    ContactExtractor,
    RateLimiter,
    ContactInfo
)

# Sample HTML for testing
SAMPLE_HTML = """
<html>
<head><title>Test Company</title></head>
<body>
    <h1>Welcome to Test Company</h1>
    <p>Contact us at info@testcompany.com or sales@testcompany.com</p>
    <p>Call us: (403) 555-1234 or 403-555-5678</p>
    <div class="social">
        <a href="https://linkedin.com/company/testcompany">LinkedIn</a>
        <a href="https://facebook.com/testcompany">Facebook</a>
        <a href="https://instagram.com/testcompany">Instagram</a>
    </div>
    <p>Founded by John Smith in 2010</p>
</body>
</html>
"""


class TestContactExtractor:
    """Test ContactExtractor functionality."""
    
    def test_extract_emails(self):
        """Test email extraction."""
        extractor = ContactExtractor()
        emails = extractor.extract_emails(SAMPLE_HTML)
        
        assert len(emails) == 2
        assert "info@testcompany.com" in emails
        assert "sales@testcompany.com" in emails
    
    def test_extract_phones(self):
        """Test phone number extraction."""
        extractor = ContactExtractor()
        phones = extractor.extract_phones(SAMPLE_HTML)
        
        assert len(phones) >= 2
        # Should find both phone formats
    
    def test_extract_social_links(self):
        """Test social media link extraction."""
        from bs4 import BeautifulSoup
        
        extractor = ContactExtractor()
        soup = BeautifulSoup(SAMPLE_HTML, 'lxml')
        social_links = extractor.extract_social_links(soup)
        
        assert len(social_links['linkedin']) > 0
        assert len(social_links['facebook']) > 0
        assert len(social_links['instagram']) > 0
    
    def test_extract_owner_name(self):
        """Test owner name extraction."""
        from bs4 import BeautifulSoup
        
        extractor = ContactExtractor()
        soup = BeautifulSoup(SAMPLE_HTML, 'lxml')
        owner = extractor.extract_owner_name(soup)
        
        assert owner == "John Smith"
    
    def test_full_extraction(self):
        """Test complete contact extraction."""
        extractor = ContactExtractor()
        contacts = extractor.extract(SAMPLE_HTML)
        
        assert isinstance(contacts, ContactInfo)
        assert len(contacts.emails) > 0
        assert len(contacts.phones) > 0
        assert len(contacts.social_links) > 0


class TestRateLimiter:
    """Test RateLimiter functionality."""
    
    def test_initialization(self):
        """Test rate limiter initialization."""
        limiter = RateLimiter(requests_per_minute=30)
        
        assert limiter.requests_per_minute == 30
        assert limiter.min_seconds_between_requests == 2.0
    
    def test_domain_extraction(self):
        """Test domain extraction from URL."""
        limiter = RateLimiter()
        
        domain = limiter._extract_domain("https://www.example.com/page")
        assert domain == "example.com"
        
        domain = limiter._extract_domain("https://example.com/page?q=test")
        assert domain == "example.com"
    
    def test_wait_if_needed(self):
        """Test that rate limiting works."""
        import time
        
        limiter = RateLimiter(requests_per_minute=60)  # 1 req/sec
        url = "https://example.com"
        
        # First request should not wait
        start = time.time()
        limiter.wait_if_needed(url)
        duration = time.time() - start
        
        assert duration < 0.1  # Should be instant
        
        # Second immediate request should wait ~1 second
        start = time.time()
        limiter.wait_if_needed(url)
        duration = time.time() - start
        
        assert duration >= 0.9  # Should wait about 1 second
    
    def test_stats(self):
        """Test statistics tracking."""
        limiter = RateLimiter()
        
        limiter.wait_if_needed("https://example.com")
        limiter.wait_if_needed("https://test.com")
        
        stats = limiter.get_stats()
        
        assert len(stats) == 2
        assert "example.com" in stats
        assert "test.com" in stats
        assert stats["example.com"]["requests"] == 1


class TestWebScraper:
    """Test WebScraper functionality."""
    
    def test_initialization(self):
        """Test scraper initialization."""
        scraper = WebScraper(
            rate_limit={"requests_per_minute": 30},
            timeout=10,
            max_retries=3
        )
        
        assert scraper.timeout == 10
        assert scraper.max_retries == 3
        assert scraper.rate_limiter is not None
    
    def test_context_manager(self):
        """Test context manager usage."""
        with WebScraper() as scraper:
            assert scraper is not None
        # Should close automatically
    
    @pytest.mark.skipif(
        True,  # Skip by default (requires internet)
        reason="Requires internet connection"
    )
    def test_get_webpage(self):
        """Test fetching a real webpage."""
        scraper = WebScraper()
        html = scraper.get("https://example.com")
        
        assert html is not None
        assert len(html) > 0
        assert "<html" in html.lower()
        
        scraper.close()


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
