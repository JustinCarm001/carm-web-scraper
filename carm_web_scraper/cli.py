#!/usr/bin/env python
"""
Command-line interface for carm-web-scraper.

Usage:
    carm-scraper scrape https://example.com
    carm-scraper scrape https://example.com --output results.json
    carm-scraper batch urls.txt --output-dir results/
"""

import argparse
import json
import sys
from pathlib import Path

from carm_web_scraper import WebScraper, ContactExtractor


def scrape_single(url: str, output_file: str = None):
    """Scrape a single website."""
    print(f"Scraping: {url}")
    
    # Create scraper
    scraper = WebScraper(rate_limit={"requests_per_minute": 30})
    
    # Get HTML
    html = scraper.get(url)
    if not html:
        print(f"❌ Failed to fetch {url}")
        return
    
    # Extract contacts
    extractor = ContactExtractor()
    contacts = extractor.extract(html)
    
    # Prepare results
    results = {
        "url": url,
        "emails": contacts.emails,
        "phones": contacts.phones,
        "social_links": contacts.social_links,
        "owner_name": contacts.owner_name
    }
    
    # Display results
    print("\n✅ Results:")
    print(f"   Emails: {len(contacts.emails)}")
    for email in contacts.emails:
        print(f"      - {email}")
    
    print(f"   Phones: {len(contacts.phones)}")
    for phone in contacts.phones:
        print(f"      - {phone}")
    
    if contacts.owner_name:
        print(f"   Owner: {contacts.owner_name}")
    
    # Save to file if requested
    if output_file:
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n💾 Saved to {output_file}")
    
    scraper.close()


def scrape_batch(input_file: str, output_dir: str = "results"):
    """Scrape multiple websites from a file."""
    # Read URLs
    with open(input_file, 'r') as f:
        urls = [line.strip() for line in f if line.strip()]
    
    print(f"Scraping {len(urls)} websites...\n")
    
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Scrape each URL
    scraper = WebScraper(rate_limit={"requests_per_minute": 30})
    extractor = ContactExtractor()
    
    results = []
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] Scraping: {url}")
        
        try:
            html = scraper.get(url)
            if html:
                contacts = extractor.extract(html)
                
                result = {
                    "url": url,
                    "emails": contacts.emails,
                    "phones": contacts.phones,
                    "social_links": contacts.social_links,
                    "owner_name": contacts.owner_name
                }
                results.append(result)
                
                print(f"   ✅ Found {len(contacts.emails)} emails, {len(contacts.phones)} phones")
            else:
                print(f"   ❌ Failed to fetch")
                results.append({"url": url, "error": "Failed to fetch"})
        
        except Exception as e:
            print(f"   ❌ Error: {str(e)}")
            results.append({"url": url, "error": str(e)})
    
    # Save results
    output_file = output_path / "results.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✅ Done! Results saved to {output_file}")
    scraper.close()


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Web scraping tool for contact information"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Scrape single URL
    scrape_parser = subparsers.add_parser('scrape', help='Scrape a single URL')
    scrape_parser.add_argument('url', help='URL to scrape')
    scrape_parser.add_argument('--output', '-o', help='Output JSON file')
    
    # Scrape batch
    batch_parser = subparsers.add_parser('batch', help='Scrape multiple URLs from file')
    batch_parser.add_argument('input_file', help='File with URLs (one per line)')
    batch_parser.add_argument('--output-dir', '-d', default='results', help='Output directory')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    if args.command == 'scrape':
        scrape_single(args.url, args.output)
    elif args.command == 'batch':
        scrape_batch(args.input_file, args.output_dir)


if __name__ == "__main__":
    main()
