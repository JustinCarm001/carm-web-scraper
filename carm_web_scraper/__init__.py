"""
carm-web-scraper - Reusable web scraping utilities for CarmVisuals

This package provides:
- WebScraper: Main scraping class with rate limiting and retries
- ContactExtractor: Extract emails, phones, addresses from HTML
- TestimonialExtractor: Extract customer testimonials/reviews
- ServiceExtractor: Extract services/offerings from websites
- InstagramScraper: Get Instagram post data (requires API access)
- LinkedInScraper: Get LinkedIn company info (basic, use API for production)
- FacebookScraper: Get Facebook page info (basic, use API for production)
- RateLimiter: Control request frequency per domain

Example Basic Usage:
    from carm_web_scraper import WebScraper, ContactExtractor
    
    # Create scraper with rate limiting
    scraper = WebScraper(
        rate_limit={"requests_per_minute": 30},
        respect_robots_txt=True
    )
    
    # Get webpage HTML
    html = scraper.get("https://example.com")
    
    # Extract contact information
    extractor = ContactExtractor()
    contacts = extractor.extract(html)
    
    print(contacts.emails)      # ["info@example.com"]
    print(contacts.phones)      # ["+1-403-555-1234"]
    print(contacts.social_links) # {"linkedin": [...], "instagram": [...]}

Example Social Media:
    from carm_web_scraper import InstagramScraper
    
    # Requires INSTAGRAM_ACCESS_TOKEN in .env
    scraper = InstagramScraper()
    post = scraper.get_post_data("https://www.instagram.com/p/ABC123/")
    
    print(post.caption)
    print(post.likes_count)

Example Testimonial Extraction:
    from carm_web_scraper import TestimonialExtractor
    
    extractor = TestimonialExtractor()
    testimonials = extractor.extract(soup)
    
    for testimonial in testimonials:
        print(f'"{testimonial.content}" - {testimonial.author}')
"""

# Import main classes
from .scraper import WebScraper
from .extractors import (
    ContactExtractor,
    ContactInfo,
    TestimonialExtractor,
    ServiceExtractor
)
from .rate_limiter import RateLimiter
from .scrapers import (
    InstagramScraper,
    InstagramPost,
    LinkedInScraper,
    LinkedInCompany,
    FacebookScraper,
    scrape_instagram_posts
)

__version__ = "0.1.0"
__author__ = "Justin @ Carm Visuals"

# Public API - what gets imported with "from carm_web_scraper import *"
__all__ = [
    # Main scraper
    "WebScraper",
    
    # Extractors
    "ContactExtractor",
    "ContactInfo",
    "TestimonialExtractor",
    "ServiceExtractor",
    
    # Rate limiting
    "RateLimiter",
    
    # Social media scrapers
    "InstagramScraper",
    "InstagramPost",
    "LinkedInScraper",
    "LinkedInCompany",
    "FacebookScraper",
    
    # Helper functions
    "scrape_instagram_posts",
]
