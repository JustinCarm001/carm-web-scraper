"""
Social Media Scrapers - Extract data from LinkedIn, Instagram, Facebook.

PSEUDO-CODE CONCEPT:
    Each social platform has different:
    - URL structure
    - Authentication requirements
    - Data formats
    
    So we create specialized scrapers for each.
"""

import os
import logging
from typing import Optional, List, Dict
from dataclasses import dataclass
from datetime import datetime

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

# Load environment variables for API keys
load_dotenv()


@dataclass
class InstagramPost:
    """
    Data structure for Instagram post.
    
    Like a form with all the post details filled in.
    """
    id: str
    permalink: str
    caption: Optional[str]
    media_type: str  # IMAGE, VIDEO, CAROUSEL_ALBUM
    timestamp: str
    media_url: Optional[str]
    likes_count: Optional[int] = None
    comments_count: Optional[int] = None


@dataclass
class LinkedInCompany:
    """
    Data structure for LinkedIn company info.
    """
    name: str
    description: Optional[str]
    industry: Optional[str]
    company_size: Optional[str]
    website: Optional[str]
    headquarters: Optional[str]
    founded: Optional[str]


class InstagramScraper:
    """
    Scrape Instagram posts and profile data.
    
    IMPORTANT: Instagram requires authentication!
    You need an Instagram Business account and Graph API access.
    
    Setup:
        1. Create Facebook Developer account
        2. Create an app
        3. Get Instagram Graph API access
        4. Get access token
        5. Add to .env: INSTAGRAM_ACCESS_TOKEN=your_token
    
    Example:
        scraper = InstagramScraper()
        
        # Get data for a single post
        post = scraper.get_post_data(
            "https://www.instagram.com/p/ABC123/"
        )
        
        print(post.caption)
        print(post.likes_count)
    
    PSEUDO-CODE:
        init():
            - Load access token from environment
            - Setup API base URL
        
        get_post_data(url):
            - Extract post ID from URL
            - Call Instagram Graph API
            - Parse response
            - Return InstagramPost object
    """
    
    def __init__(self):
        """
        Initialize Instagram scraper.
        
        Raises:
            ValueError: If INSTAGRAM_ACCESS_TOKEN not found
        """
        self.access_token = os.getenv('INSTAGRAM_ACCESS_TOKEN')
        
        if not self.access_token:
            logger.warning(
                "INSTAGRAM_ACCESS_TOKEN not found in environment. "
                "Instagram scraping will not work."
            )
        
        self.base_url = "https://graph.instagram.com/v18.0"
        logger.info("InstagramScraper initialized")
    
    def get_post_data(self, post_url: str) -> Optional[InstagramPost]:
        """
        Get data for a single Instagram post.
        
        Args:
            post_url: Full Instagram post URL
                     (e.g., https://www.instagram.com/p/ABC123/)
        
        Returns:
            InstagramPost object or None if failed
        
        PSEUDO-CODE:
            1. Extract media ID from URL
            2. Make API request to Graph API
            3. Parse JSON response
            4. Create InstagramPost object
            5. Return it
        """
        if not self.access_token:
            logger.error("Cannot scrape Instagram without access token")
            return None
        
        try:
            # Extract media ID from URL
            media_id = self._extract_media_id(post_url)
            if not media_id:
                logger.error(f"Could not extract media ID from {post_url}")
                return None
            
            # Make API request
            endpoint = f"{self.base_url}/{media_id}"
            params = {
                'access_token': self.access_token,
                'fields': 'id,caption,media_type,permalink,timestamp,media_url,like_count,comments_count'
            }
            
            response = requests.get(endpoint, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # Create post object
            post = InstagramPost(
                id=data.get('id'),
                permalink=data.get('permalink'),
                caption=data.get('caption'),
                media_type=data.get('media_type'),
                timestamp=data.get('timestamp'),
                media_url=data.get('media_url'),
                likes_count=data.get('like_count'),
                comments_count=data.get('comments_count')
            )
            
            logger.info(f"Successfully scraped Instagram post {media_id}")
            return post
            
        except Exception as e:
            logger.error(f"Error scraping Instagram post {post_url}: {str(e)}")
            return None
    
    def get_posts_from_links(self, links: List[str]) -> List[InstagramPost]:
        """
        Get data for multiple Instagram posts.
        
        Args:
            links: List of Instagram post URLs
        
        Returns:
            List of InstagramPost objects
        
        PSEUDO-CODE:
            1. For each link:
                - Call get_post_data()
                - Add to results if successful
            2. Return list of posts
        """
        posts = []
        
        for link in links:
            logger.info(f"Scraping Instagram post: {link}")
            post = self.get_post_data(link)
            if post:
                posts.append(post)
        
        logger.info(f"Successfully scraped {len(posts)}/{len(links)} Instagram posts")
        return posts
    
    def _extract_media_id(self, url: str) -> Optional[str]:
        """
        Extract media ID from Instagram URL.
        
        Args:
            url: Instagram post URL
        
        Returns:
            Media ID or None
        
        Examples:
            https://www.instagram.com/p/ABC123/ -> ABC123
            https://www.instagram.com/reel/XYZ789/ -> XYZ789
        
        PSEUDO-CODE:
            1. Check if URL has /p/ (regular post)
            2. Check if URL has /reel/ (reel)
            3. Extract ID between slashes
            4. Return ID or None
        """
        try:
            if '/p/' in url:
                return url.split('/p/')[1].split('/')[0]
            elif '/reel/' in url:
                return url.split('/reel/')[1].split('/')[0]
            return None
        except Exception as e:
            logger.error(f"Error extracting media ID from {url}: {str(e)}")
            return None


class LinkedInScraper:
    """
    Scrape LinkedIn company profiles.
    
    WARNING: LinkedIn scraping is tricky!
    - LinkedIn actively blocks scrapers
    - Requires authentication
    - Rate limited heavily
    
    For production, use LinkedIn API instead.
    This is for basic information only.
    
    Example:
        scraper = LinkedInScraper()
        
        company = scraper.get_company_info(
            "https://www.linkedin.com/company/example/"
        )
        
        print(company.name)
        print(company.industry)
    
    PSEUDO-CODE:
        get_company_info(url):
            1. Fetch page HTML
            2. Parse with BeautifulSoup
            3. Extract company name, description, etc.
            4. Return LinkedInCompany object
    """
    
    def __init__(self, user_agent: Optional[str] = None):
        """
        Initialize LinkedIn scraper.
        
        Args:
            user_agent: Custom user agent (default: Chrome)
        """
        self.session = requests.Session()
        
        if user_agent is None:
            user_agent = (
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                'AppleWebKit/537.36 (KHTML, like Gecko) '
                'Chrome/91.0.4472.124 Safari/537.36'
            )
        
        self.session.headers.update({
            'User-Agent': user_agent,
            'Accept-Language': 'en-US,en;q=0.9',
        })
        
        logger.info("LinkedInScraper initialized")
        logger.warning(
            "LinkedIn scraping is unreliable. "
            "Consider using LinkedIn API for production."
        )
    
    def get_company_info(self, company_url: str) -> Optional[LinkedInCompany]:
        """
        Get basic company information from LinkedIn.
        
        Args:
            company_url: LinkedIn company page URL
        
        Returns:
            LinkedInCompany object or None
        
        NOTE: This is a basic implementation.
        LinkedIn's HTML structure changes frequently.
        """
        try:
            response = self.session.get(company_url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'lxml')
            
            # Extract company name
            name = None
            name_elem = soup.find('h1', class_='org-top-card-summary__title')
            if name_elem:
                name = name_elem.get_text(strip=True)
            
            # Extract description
            description = None
            desc_elem = soup.find('p', class_='org-top-card-summary__tagline')
            if desc_elem:
                description = desc_elem.get_text(strip=True)
            
            if name:
                company = LinkedInCompany(
                    name=name,
                    description=description,
                    industry=None,  # Would need to parse more
                    company_size=None,
                    website=None,
                    headquarters=None,
                    founded=None
                )
                
                logger.info(f"Successfully scraped LinkedIn company: {name}")
                return company
            else:
                logger.warning("Could not extract company name from LinkedIn")
                return None
                
        except Exception as e:
            logger.error(f"Error scraping LinkedIn {company_url}: {str(e)}")
            return None


class FacebookScraper:
    """
    Scrape Facebook business pages.
    
    Similar challenges to LinkedIn:
    - Requires authentication
    - Heavy rate limiting
    - Complex HTML structure
    
    For production, use Facebook Graph API.
    
    Example:
        scraper = FacebookScraper()
        
        info = scraper.get_page_info(
            "https://www.facebook.com/examplecompany/"
        )
    
    PSEUDO-CODE:
        get_page_info(url):
            1. Fetch page HTML
            2. Parse business information
            3. Return structured data
    """
    
    def __init__(self):
        """Initialize Facebook scraper."""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': (
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                'AppleWebKit/537.36 (KHTML, like Gecko) '
                'Chrome/91.0.4472.124 Safari/537.36'
            )
        })
        
        logger.info("FacebookScraper initialized")
        logger.warning(
            "Facebook scraping is unreliable. "
            "Consider using Facebook Graph API for production."
        )
    
    def get_page_info(self, page_url: str) -> Optional[Dict]:
        """
        Get basic business page information.
        
        Args:
            page_url: Facebook business page URL
        
        Returns:
            Dictionary with page info or None
        
        NOTE: Basic implementation - Facebook structure changes often.
        """
        try:
            response = self.session.get(page_url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'lxml')
            
            # Very basic extraction
            # Facebook's HTML is complex and changes frequently
            page_info = {
                'url': page_url,
                'scraped_at': datetime.now().isoformat()
            }
            
            logger.info(f"Scraped Facebook page: {page_url}")
            return page_info
            
        except Exception as e:
            logger.error(f"Error scraping Facebook {page_url}: {str(e)}")
            return None


# Helper function for batch processing
def scrape_instagram_posts(
    post_urls: List[str],
    output_file: Optional[str] = None
) -> List[InstagramPost]:
    """
    Convenience function to scrape multiple Instagram posts.
    
    Args:
        post_urls: List of Instagram post URLs
        output_file: Optional JSON file to save results
    
    Returns:
        List of InstagramPost objects
    
    Example:
        posts = scrape_instagram_posts([
            "https://www.instagram.com/p/ABC123/",
            "https://www.instagram.com/p/DEF456/"
        ])
        
        for post in posts:
            print(f"{post.caption} - {post.likes_count} likes")
    """
    scraper = InstagramScraper()
    posts = scraper.get_posts_from_links(post_urls)
    
    # Save to file if requested
    if output_file:
        import json
        with open(output_file, 'w') as f:
            json.dump(
                [vars(post) for post in posts],
                f,
                indent=2
            )
        logger.info(f"Saved {len(posts)} posts to {output_file}")
    
    return posts
