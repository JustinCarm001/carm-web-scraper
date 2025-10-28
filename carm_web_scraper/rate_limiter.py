"""
Rate Limiter - Controls scraping frequency to be respectful to websites.

PSEUDO-CODE CONCEPT:
    Keep track of when we last visited each domain
    If we're going too fast, wait before making next request
    This prevents overwhelming websites and getting blocked
"""

import time
import logging
from typing import Dict, Optional
from urllib.parse import urlparse

logger = logging.getLogger(__name__)


class DomainTracker:
    """
    Tracks requests to a specific domain.
    
    Think of this like a notebook where we write down:
    - When we last visited this website
    - How many times we've visited it
    """
    
    def __init__(self, domain: str):
        self.domain = domain
        self.last_request_time: Optional[float] = None
        self.request_count: int = 0
    
    def record_request(self):
        """Write down that we just made a request."""
        self.last_request_time = time.time()
        self.request_count += 1
    
    def time_since_last_request(self) -> float:
        """How many seconds since we last visited?"""
        if self.last_request_time is None:
            return float('inf')  # Never visited before
        return time.time() - self.last_request_time


class RateLimiter:
    """
    Controls how fast we can scrape websites.
    
    Example:
        limiter = RateLimiter(requests_per_minute=30)
        
        # Before each request:
        limiter.wait_if_needed("example.com")
        # This will pause if we're going too fast!
    
    PSEUDO-CODE:
        1. Keep a dictionary of domain trackers
        2. Before each request, check if we need to wait
        3. Calculate: minimum_seconds_between_requests = 60 / requests_per_minute
        4. If time_since_last < minimum_seconds, sleep for the difference
        5. Record the request
    """
    
    def __init__(
        self,
        requests_per_minute: int = 30,
        adaptive: bool = True
    ):
        """
        Initialize rate limiter.
        
        Args:
            requests_per_minute: Maximum requests per minute per domain
            adaptive: If True, slow down further if website is slow
        """
        self.requests_per_minute = requests_per_minute
        self.adaptive = adaptive
        self.domain_trackers: Dict[str, DomainTracker] = {}
        
        # Calculate minimum seconds between requests
        self.min_seconds_between_requests = 60.0 / requests_per_minute
        
        logger.info(
            f"RateLimiter initialized: {requests_per_minute} req/min "
            f"({self.min_seconds_between_requests:.2f}s between requests)"
        )
    
    def wait_if_needed(self, url: str):
        """
        Wait if we're going too fast for this domain.
        
        Args:
            url: The URL we want to scrape
        
        PSEUDO-CODE:
            1. Extract domain from URL (example.com from https://example.com/page)
            2. Get or create tracker for this domain
            3. Calculate how long since last request
            4. If < minimum time, sleep for the difference
            5. Record this request
        """
        domain = self._extract_domain(url)
        tracker = self._get_tracker(domain)
        
        # How long since we last visited this domain?
        time_since_last = tracker.time_since_last_request()
        
        # Do we need to wait?
        if time_since_last < self.min_seconds_between_requests:
            wait_time = self.min_seconds_between_requests - time_since_last
            logger.debug(
                f"Rate limit: waiting {wait_time:.2f}s for {domain}"
            )
            time.sleep(wait_time)
        
        # Record this request
        tracker.record_request()
    
    def _extract_domain(self, url: str) -> str:
        """
        Extract domain from URL.
        
        Example:
            https://www.example.com/page?q=test -> example.com
        """
        parsed = urlparse(url)
        domain = parsed.netloc
        
        # Remove www. prefix if present
        if domain.startswith("www."):
            domain = domain[4:]
        
        return domain
    
    def _get_tracker(self, domain: str) -> DomainTracker:
        """Get or create tracker for this domain."""
        if domain not in self.domain_trackers:
            self.domain_trackers[domain] = DomainTracker(domain)
            logger.debug(f"Created new tracker for {domain}")
        
        return self.domain_trackers[domain]
    
    def get_stats(self) -> Dict[str, Dict]:
        """
        Get statistics about scraping activity.
        
        Returns:
            Dictionary of domain -> stats
        """
        stats = {}
        for domain, tracker in self.domain_trackers.items():
            stats[domain] = {
                "requests": tracker.request_count,
                "last_request": tracker.last_request_time,
                "time_since_last": tracker.time_since_last_request()
            }
        return stats
    
    def reset(self):
        """Clear all tracking data."""
        self.domain_trackers.clear()
        logger.info("RateLimiter reset")
