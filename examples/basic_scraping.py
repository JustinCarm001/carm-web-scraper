"""
Example: Basic Website Scraping

This example shows how to scrape a website and extract contact information.
"""

from carm_web_scraper import WebScraper, ContactExtractor

def main():
    print("=== Basic Website Scraping Example ===\n")
    
    # Website to scrape (using example.com for demo)
    url = "https://example.com"
    
    print(f"Scraping: {url}\n")
    
    # Step 1: Create scraper with rate limiting
    print("1. Creating scraper...")
    scraper = WebScraper(
        rate_limit={"requests_per_minute": 30},  # Max 30 requests/min
        respect_robots_txt=True,                  # Be respectful
        timeout=10,                               # 10 second timeout
        max_retries=3                             # Retry 3 times if fails
    )
    
    # Step 2: Get the webpage
    print("2. Fetching webpage...")
    html = scraper.get(url)
    
    if not html:
        print("❌ Failed to fetch webpage!")
        return
    
    print(f"✅ Successfully fetched {len(html)} characters\n")
    
    # Step 3: Extract contact information
    print("3. Extracting contact information...")
    extractor = ContactExtractor()
    contacts = extractor.extract(html)
    
    # Step 4: Display results
    print("\n=== Results ===\n")
    
    print(f"📧 Emails ({len(contacts.emails)}):")
    for email in contacts.emails:
        print(f"   - {email}")
    
    print(f"\n📞 Phone Numbers ({len(contacts.phones)}):")
    for phone in contacts.phones:
        print(f"   - {phone}")
    
    print(f"\n🌐 Social Media Links:")
    for platform, links in contacts.social_links.items():
        if links:
            print(f"   {platform.capitalize()}: {len(links)} link(s)")
            for link in links:
                print(f"      - {link}")
    
    if contacts.owner_name:
        print(f"\n👤 Owner/Principal: {contacts.owner_name}")
    
    # Step 5: Get important URLs from the site
    print("\n4. Finding important pages...")
    important_urls = scraper.get_important_urls(url)
    
    print(f"\n📄 Important Pages ({len(important_urls)}):")
    for page_url in important_urls[:5]:  # Show first 5
        print(f"   - {page_url}")
    
    if len(important_urls) > 5:
        print(f"   ... and {len(important_urls) - 5} more")
    
    # Close scraper
    scraper.close()
    print("\n✅ Done!")

if __name__ == "__main__":
    main()
