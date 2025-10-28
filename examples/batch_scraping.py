"""
Example: Multiple Website Scraping

This example shows how to scrape multiple websites efficiently.
"""

from carm_web_scraper import WebScraper, ContactExtractor
from concurrent.futures import ThreadPoolExecutor
import json

def scrape_website(url: str, scraper: WebScraper, extractor: ContactExtractor) -> dict:
    """
    Scrape a single website and return results.
    
    This function can be called in parallel for multiple websites.
    """
    print(f"Scraping: {url}")
    
    try:
        # Get HTML
        html = scraper.get(url)
        if not html:
            return {"url": url, "error": "Failed to fetch"}
        
        # Extract contacts
        contacts = extractor.extract(html)
        
        return {
            "url": url,
            "emails": contacts.emails,
            "phones": contacts.phones,
            "social_links": contacts.social_links,
            "owner_name": contacts.owner_name
        }
        
    except Exception as e:
        return {"url": url, "error": str(e)}

def main():
    print("=== Multiple Website Scraping Example ===\n")
    
    # List of websites to scrape
    websites = [
        "https://example.com",
        "https://example.org",
        "https://example.net",
    ]
    
    print(f"Scraping {len(websites)} websites...\n")
    
    # Create scraper and extractor
    scraper = WebScraper(rate_limit={"requests_per_minute": 30})
    extractor = ContactExtractor()
    
    # Scrape in parallel (3 at a time)
    results = []
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [
            executor.submit(scrape_website, url, scraper, extractor)
            for url in websites
        ]
        
        for future in futures:
            result = future.result()
            results.append(result)
    
    # Display results
    print("\n=== Results ===\n")
    
    successful = 0
    for result in results:
        if "error" not in result:
            successful += 1
            print(f"✅ {result['url']}")
            print(f"   Emails: {len(result['emails'])}")
            print(f"   Phones: {len(result['phones'])}")
            if result['owner_name']:
                print(f"   Owner: {result['owner_name']}")
        else:
            print(f"❌ {result['url']}")
            print(f"   Error: {result['error']}")
        print()
    
    print(f"Successfully scraped {successful}/{len(websites)} websites")
    
    # Save results to JSON
    output_file = "scraping_results.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\nResults saved to {output_file}")
    
    scraper.close()

if __name__ == "__main__":
    main()
