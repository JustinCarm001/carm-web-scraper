"""
Contact Extractors - Extract contact information from HTML.

PSEUDO-CODE CONCEPT:
    Look through HTML text for patterns:
    - Emails: something@something.com
    - Phones: (403) 555-1234 or +1-403-555-1234
    - Addresses: 123 Main St, Calgary, AB T2P 1A1
"""

import re
import logging
from typing import List, Optional, Dict, Set
from dataclasses import dataclass
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


@dataclass
class ContactInfo:
    """
    Structured contact information.
    
    This is like a form with all the contact details filled in.
    """
    emails: List[str]
    phones: List[str]
    addresses: List[str]
    social_links: Dict[str, List[str]]  # {"linkedin": [...], "facebook": [...]}
    owner_name: Optional[str] = None


class ContactExtractor:
    """
    Extract contact information from HTML.
    
    Example:
        extractor = ContactExtractor()
        
        html = "<html>Contact us at info@example.com or call (403) 555-1234</html>"
        contacts = extractor.extract(html)
        
        print(contacts.emails)  # ["info@example.com"]
        print(contacts.phones)  # ["(403) 555-1234"]
    
    PSEUDO-CODE:
        init():
            - Setup regex patterns for emails, phones, etc.
            - These are like "search patterns" that match text
        
        extract(html):
            - Convert HTML to plain text
            - Search text with each pattern
            - Return structured ContactInfo
    """
    
    def __init__(self):
        """Initialize with regex patterns for different contact types."""
        
        # Email pattern - matches: something@something.com
        self.email_pattern = re.compile(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            re.IGNORECASE
        )
        
        # Phone pattern - matches various formats:
        # (403) 555-1234
        # 403-555-1234
        # +1-403-555-1234
        # 403.555.1234
        self.phone_pattern = re.compile(
            r'\b(?:\+?1[-.\s]?)?'  # Optional country code +1
            r'(?:\([0-9]{3}\)|[0-9]{3})'  # Area code with or without ()
            r'[-.\s]?'  # Optional separator
            r'[0-9]{3}'  # First 3 digits
            r'[-.\s]?'  # Optional separator
            r'[0-9]{4}\b'  # Last 4 digits
        )
        
        # Social media domains
        self.social_domains = {
            'linkedin': ['linkedin.com'],
            'facebook': ['facebook.com', 'fb.com'],
            'instagram': ['instagram.com'],
            'twitter': ['twitter.com', 'x.com']
        }
        
        logger.info("ContactExtractor initialized")
    
    def extract(self, html: str) -> ContactInfo:
        """
        Extract all contact information from HTML.
        
        Args:
            html: HTML string or BeautifulSoup object
        
        Returns:
            ContactInfo object with all found contacts
        
        PSEUDO-CODE:
            1. Parse HTML to text
            2. Find all emails using pattern
            3. Find all phones using pattern
            4. Find all social links
            5. Try to find owner/principal name
            6. Return everything in ContactInfo object
        """
        # Parse HTML if it's a string
        if isinstance(html, str):
            soup = BeautifulSoup(html, 'lxml')
        else:
            soup = html
        
        # Get plain text (remove HTML tags)
        text = soup.get_text(separator=' ', strip=True)
        
        # Extract emails
        emails = self.extract_emails(text)
        
        # Extract phones
        phones = self.extract_phones(text)
        
        # Extract social links
        social_links = self.extract_social_links(soup)
        
        # Try to extract owner name
        owner_name = self.extract_owner_name(soup)
        
        logger.info(
            f"Extracted: {len(emails)} emails, {len(phones)} phones, "
            f"{sum(len(v) for v in social_links.values())} social links"
        )
        
        return ContactInfo(
            emails=emails,
            phones=phones,
            addresses=[],  # TODO: Add address extraction
            social_links=social_links,
            owner_name=owner_name
        )
    
    def extract_emails(self, text: str) -> List[str]:
        """
        Extract email addresses from text.
        
        Args:
            text: Plain text to search
        
        Returns:
            List of unique email addresses
        
        PSEUDO-CODE:
            1. Use email_pattern to find all matches
            2. Remove duplicates (convert to set then back to list)
            3. Filter out common false positives (.png@, .jpg@)
            4. Return cleaned list
        """
        # Find all matches
        matches = self.email_pattern.findall(text)
        
        # Remove duplicates and clean
        emails = set()
        for match in matches:
            email = match.lower().strip()
            
            # Filter out image files (.png@, .jpg@)
            if not any(ext in email for ext in ['.png', '.jpg', '.jpeg', '.gif']):
                emails.add(email)
        
        logger.debug(f"Found {len(emails)} unique emails")
        return sorted(list(emails))
    
    def extract_phones(self, text: str) -> List[str]:
        """
        Extract phone numbers from text.
        
        Args:
            text: Plain text to search
        
        Returns:
            List of unique phone numbers
        
        PSEUDO-CODE:
            1. Use phone_pattern to find all matches
            2. Clean up formatting (standardize)
            3. Remove duplicates
            4. Return list
        """
        # Find all matches
        matches = self.phone_pattern.findall(text)
        
        # Remove duplicates
        phones = set(match.strip() for match in matches)
        
        logger.debug(f"Found {len(phones)} unique phone numbers")
        return sorted(list(phones))
    
    def extract_social_links(self, soup: BeautifulSoup) -> Dict[str, List[str]]:
        """
        Extract social media links from HTML.
        
        Args:
            soup: BeautifulSoup object
        
        Returns:
            Dictionary: {"linkedin": [...], "facebook": [...], ...}
        
        PSEUDO-CODE:
            1. Find all <a> tags (links)
            2. For each link:
                - Check if URL contains social media domain
                - Add to appropriate category
            3. Return organized dictionary
        """
        social_links: Dict[str, List[str]] = {
            'linkedin': [],
            'facebook': [],
            'instagram': [],
            'twitter': []
        }
        
        # Find all links
        for link in soup.find_all('a', href=True):
            href = link['href'].lower()
            
            # Check each social media type
            for platform, domains in self.social_domains.items():
                if any(domain in href for domain in domains):
                    # Clean up URL and add
                    clean_url = link['href']
                    if clean_url not in social_links[platform]:
                        social_links[platform].append(clean_url)
        
        # Log summary
        total = sum(len(v) for v in social_links.values())
        logger.debug(f"Found {total} social media links")
        
        return social_links
    
    def extract_owner_name(self, soup: BeautifulSoup) -> Optional[str]:
        """
        Try to extract owner/principal name from page.
        
        This looks for patterns like:
        - "Founded by John Smith"
        - "John Smith, Owner"
        - "CEO: John Smith"
        
        Args:
            soup: BeautifulSoup object
        
        Returns:
            Owner name or None
        
        PSEUDO-CODE:
            1. Get all text from page
            2. Look for patterns:
                - "founded by NAME"
                - "NAME, owner/founder/CEO"
                - "owned by NAME"
            3. Extract NAME from pattern
            4. Return first match or None
        """
        text = soup.get_text()
        
        # Patterns to look for
        owner_patterns = [
            r'founded by\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*),?\s*(?:owner|founder|CEO|principal)',
            r'owned by\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
            r'meet\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*),?\s*(?:our owner|owner)',
        ]
        
        for pattern in owner_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                name = match.group(1)
                logger.debug(f"Found potential owner name: {name}")
                return name
        
        return None


class TestimonialExtractor:
    """
    Extract testimonials/reviews from website.
    
    PSEUDO-CODE:
        Look for sections with:
        - Quotation marks
        - Names after dashes
        - Common testimonial section headers
    """
    
    @dataclass
    class Testimonial:
        """A single testimonial."""
        content: str
        author: str
    
    def extract(self, soup: BeautifulSoup) -> List[Testimonial]:
        """
        Extract testimonials from page.
        
        Args:
            soup: BeautifulSoup object
        
        Returns:
            List of Testimonial objects
        
        PSEUDO-CODE:
            1. Look for text with quotation marks
            2. If has dash (-), split content and author
            3. Return list of testimonials
        """
        testimonials = []
        
        # Find all text blocks with quotation marks
        for text in soup.find_all(string=lambda t: t and '"' in t):
            text = text.strip()
            
            # Look for pattern: "Quote text" - Author Name
            if text.startswith('"') and '-' in text:
                parts = text.rsplit('-', 1)
                if len(parts) == 2:
                    content = parts[0].strip(' "')
                    author = parts[1].strip()
                    
                    testimonials.append(
                        self.Testimonial(
                            content=content,
                            author=author
                        )
                    )
        
        logger.info(f"Extracted {len(testimonials)} testimonials")
        return testimonials


class ServiceExtractor:
    """
    Extract services/offerings from website.
    
    PSEUDO-CODE:
        Look for:
        - Lists under "Services" section
        - Common service keywords
        - Bullet points in relevant sections
    """
    
    def extract(self, soup: BeautifulSoup) -> List[str]:
        """
        Extract list of services from page.
        
        Args:
            soup: BeautifulSoup object
        
        Returns:
            List of service names
        
        PSEUDO-CODE:
            1. Find sections with "service" in heading
            2. Look for lists (<ul>, <ol>)
            3. Extract list items
            4. Return unique services
        """
        services = set()
        
        # Look for service-related sections
        service_keywords = ['service', 'offering', 'what we do', 'specialties']
        
        # Find headings with service keywords
        for heading in soup.find_all(['h1', 'h2', 'h3', 'h4']):
            heading_text = heading.get_text().lower()
            
            if any(keyword in heading_text for keyword in service_keywords):
                # Get the next sibling elements (likely a list)
                for sibling in heading.find_next_siblings(['ul', 'ol']):
                    for item in sibling.find_all('li'):
                        service = item.get_text(strip=True)
                        if service:
                            services.add(service)
        
        logger.info(f"Extracted {len(services)} services")
        return sorted(list(services))
