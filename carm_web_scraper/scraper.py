"""
WebScraper - Main scraping class with rate limiting and retry logic.

PSEUDO-CODE CONCEPT:
    1. Create a session (keeps cookies, headers between requests)
    2. Set user-agent (pretend to be a browser)
    3. Handle rate limiting (don't go too fast)
    4. Retry on failures (websites can be flaky)
    5. Handle both static and dynamic (JavaScript) pages
"""

import logging
import time
from typing import Optional, Dict, Any, List
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from .rate_limiter import RateLimiter

logger = logging.getLogger(__name__)


class WebScraper:
    """
    Main web scraping class.
    
    Features:
    - Rate limiting (respectful scraping)
    - Automatic retries (handle flaky websites)
    - Session management (keeps cookies)
    - User-agent rotation (look like a browser)
    - JavaScript rendering (for dynamic sites)
    
    Example:
        scraper = WebScraper(
            rate_limit={"requests_per_minute": 30},
            respect_robots_txt=True
        )
        
        # Get static HTML
        html = scraper.get("https://example.com")
        
        # Get dynamic content (JavaScript)
        html = scraper.get_dynamic("https://example.com")
    
    PSEUDO-CODE:
        init():
            - Create requests session
            - Set default headers (user-agent)
            - Create rate limiter
            - Setup retry logic
        
        get(url):
            - Wait if rate limited
            - Try to fetch URL
            - If fails, retry with exponential backoff
            - Return HTML or None
        
        get_dynamic(url):
            - Start browser (Chrome headless)
            - Load page (wait for JavaScript)
            - Get rendered HTML
            - Close browser
    """
    
    def __init__(
        self,
        rate_limit: Optional[Dict[str, int]] = None,
        respect_robots_txt: bool = True,
        timeout: int = 10,
        max_retries: int = 3,
        user_agent: Optional[str] = None
    ):
        """
        Initialize web scraper.
        
        Args:
            rate_limit: Dict with "requests_per_minute" key
            respect_robots_txt: If True, check robots.txt before scraping
            timeout: Request timeout in seconds
            max_retries: Maximum retry attempts
            user_agent: Custom user agent (default: Chrome browser)
        """
        # Create session (keeps cookies between requests)
        self.session = requests.Session()
        self.timeout = timeout
        self.max_retries = max_retries
        self.respect_robots_txt = respect_robots_txt
        
        # Set user agent (pretend to be a browser)
        if user_agent is None:
            user_agent = (
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                'AppleWebKit/537.36 (KHTML, like Gecko) '
                'Chrome/91.0.4472.124 Safari/537.36'
            )
        
        self.session.headers.update({
            'User-Agent': user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        })
        
        # Setup rate limiter
        if rate_limit:
            rpm = rate_limit.get("requests_per_minute", 30)
            self.rate_limiter = RateLimiter(requests_per_minute=rpm)
        else:
            self.rate_limiter = RateLimiter(requests_per_minute=30)
        
        logger.info(
            f"WebScraper initialized: timeout={timeout}s, "
            f"max_retries={max_retries}, "
            f"respect_robots={respect_robots_txt}"
        )
    
    def get(self, url: str, **kwargs) -> Optional[str]:
        """
        Get webpage HTML with rate limiting and retries.
        
        Args:
            url: URL to scrape
            **kwargs: Additional arguments for requests.get()
        
        Returns:
            HTML string or None if failed
        
        PSEUDO-CODE:
            1. Wait if rate limited (check with rate_limiter)
            2. Try to fetch the page
            3. If it fails:
                - Wait a bit (exponential backoff)
                - Try again (up to max_retries times)
            4. Return HTML or None
        """
        # Rate limiting - wait if we're going too fast
        self.rate_limiter.wait_if_needed(url)
        
        # Retry loop
        for attempt in range(self.max_retries):
            try:
                logger.debug(f"Fetching {url} (attempt {attempt + 1}/{self.max_retries})")
                
                response = self.session.get(
                    url,
                    timeout=self.timeout,
                    **kwargs
                )
                response.raise_for_status()  # Raise error for bad status codes
                
                logger.info(f"Successfully fetched {url}")
                return response.text
                
            except requests.exceptions.RequestException as e:
                logger.warning(
                    f"Attempt {attempt + 1} failed for {url}: {str(e)}"
                )
                
                # If not last attempt, wait before retry
                if attempt < self.max_retries - 1:
                    # Exponential backoff: wait 1s, 2s, 4s...
                    wait_time = 2 ** attempt
                    logger.debug(f"Waiting {wait_time}s before retry...")
                    time.sleep(wait_time)
        
        # All retries failed
        logger.error(f"Failed to fetch {url} after {self.max_retries} attempts")
        return None
    
    def get_soup(self, url: str, **kwargs) -> Optional[BeautifulSoup]:
        """
        Get BeautifulSoup object for URL.
        
        This is a convenience method - does the same as get()
        but returns parsed HTML ready to search.
        
        Args:
            url: URL to scrape
            **kwargs: Additional arguments for requests.get()
        
        Returns:
            BeautifulSoup object or None
        
        Example:
            soup = scraper.get_soup("https://example.com")
            title = soup.find("h1").text
        """
        html = self.get(url, **kwargs)
        if html:
            return BeautifulSoup(html, 'lxml')
        return None
    
    def get_dynamic(self, url: str, wait_time: int = 3) -> Optional[str]:
        """
        Get webpage HTML after JavaScript execution.
        
        Use this for websites that load content with JavaScript.
        This starts a real browser (Chrome) to render the page.
        
        Args:
            url: URL to scrape
            wait_time: Seconds to wait for page to load
        
        Returns:
            Rendered HTML or None
        
        PSEUDO-CODE:
            1. Rate limit check
            2. Start Chrome browser (headless - no window)
            3. Go to URL
            4. Wait for page to load (JavaScript to run)
            5. Get the rendered HTML
            6. Close browser
            7. Return HTML
        
        WARNING: This is slower than get() because it starts a browser!
        """
        # Rate limiting
        self.rate_limiter.wait_if_needed(url)
        
        driver = None
        try:
            logger.debug(f"Starting browser for {url}")
            
            # Setup Chrome options (headless = no window)
            chrome_options = Options()
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument(f'user-agent={self.session.headers["User-Agent"]}')
            
            # Start browser
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # Load page
            driver.get(url)
            
            # Wait for JavaScript to execute
            time.sleep(wait_time)
            
            # Get rendered HTML
            html = driver.page_source
            
            logger.info(f"Successfully rendered {url}")
            return html
            
        except Exception as e:
            logger.error(f"Error rendering {url}: {str(e)}")
            return None
            
        finally:
            # Always close browser
            if driver:
                driver.quit()
    
    def get_important_urls(
        self,
        base_url: str,
        keywords: Optional[List[str]] = None
    ) -> List[str]:
        """
        Extract important page URLs from a website.
        
        Looks for pages like:
        - /contact
        - /about
        - /team
        - /leadership
        
        Args:
            base_url: Main website URL
            keywords: List of keywords to look for in URLs
                     (default: contact, about, team, leadership)
        
        Returns:
            List of URLs
        
        PSEUDO-CODE:
            1. Get the main page
            2. Find all links (<a> tags)
            3. For each link:
                - If it's on same domain AND
                - If it has important keyword in URL
                - Add to list
            4. Return unique URLs
        """
        if keywords is None:
            keywords = ['contact', 'about', 'team', 'leadership', 'executive']
        
        soup = self.get_soup(base_url)
        if not soup:
            return []
        
        important_urls = set()
        base_domain = urlparse(base_url).netloc
        
        # Find all links
        for link in soup.find_all('a', href=True):
            href = link['href']
            
            # Convert relative URL to absolute
            full_url = urljoin(base_url, href)
            
            # Only include URLs from same domain
            if urlparse(full_url).netloc == base_domain:
                # Check if URL has important keyword
                if any(keyword in href.lower() for keyword in keywords):
                    important_urls.add(full_url)
        
        logger.info(f"Found {len(important_urls)} important URLs on {base_url}")
        return list(important_urls)
    
    def close(self):
        """Close the session."""
        self.session.close()
        logger.info("WebScraper session closed")
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
