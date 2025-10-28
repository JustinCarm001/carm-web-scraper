"""
Example: Complete Site Scraping (NEW FEATURE!)

This example shows how to scrape an ENTIRE website including all sub-pages.

This is like your old WebsiteCollector but BETTER:
- ✅ Automatically finds important pages (contact, about, projects, team)
- ✅ Scrapes all of them in parallel (FAST!)
- ✅ Combines data from ALL pages
- ✅ Returns complete structured data
"""

import json
from carm_web_scraper import WebScraper

def main():
    print("=== Complete Website Scraping Example ===\n")
    
    # Website to scrape
    url = "https://example.com"
    
    print(f"Target: {url}\n")
    
    # Step 1: Create scraper
    print("1. Creating scraper...")
    scraper = WebScraper(
        rate_limit={"requests_per_minute": 30},
        respect_robots_txt=True
    )
    
    # Step 2: Scrape ENTIRE site (this is the magic!)
    print("2. Scraping entire site (including sub-pages)...\n")
    
    site_data = scraper.scrape_entire_site(
        base_url=url,
        max_pages=5,              # Scrape up to 5 sub-pages
        parallel=True,            # Use parallel scraping (faster!)
        include_testimonials=True,
        include_services=True
    )
    
    # Step 3: Display results
    print("\n" + "="*60)
    print("COMPLETE SITE DATA")
    print("="*60 + "\n")
    
    # Show statistics
    print("📊 Statistics:")
    print(f"   Pages scraped: {site_data['stats']['pages_scraped']}")
    print(f"   Emails found: {site_data['stats']['emails_found']}")
    print(f"   Phones found: {site_data['stats']['phones_found']}")
    print(f"   Social links: {site_data['stats']['social_links_found']}")
    print(f"   Testimonials: {site_data['stats']['testimonials_found']}")
    print(f"   Services: {site_data['stats']['services_found']}")
    
    # Show pages scraped
    print(f"\n📄 Pages Scraped ({len(site_data['pages_scraped'])}):")
    for page in site_data['pages_scraped']:
        print(f"   ✓ {page}")
    
    # Show emails
    print(f"\n📧 Emails Found ({len(site_data['emails'])}):")
    for email in site_data['emails']:
        print(f"   - {email}")
    
    # Show phones
    print(f"\n📞 Phone Numbers ({len(site_data['phones'])}):")
    for phone in site_data['phones']:
        print(f"   - {phone}")
    
    # Show social links
    print(f"\n🌐 Social Media Links:")
    for platform, links in site_data['social_links'].items():
        if links:
            print(f"   {platform.capitalize()}: {len(links)} link(s)")
            for link in links:
                print(f"      - {link}")
    
    # Show owner
    if site_data['owner_name']:
        print(f"\n👤 Owner/Principal: {site_data['owner_name']}")
    
    # Show testimonials
    if site_data['testimonials']:
        print(f"\n💬 Testimonials ({len(site_data['testimonials'])}):")
        for i, testimonial in enumerate(site_data['testimonials'][:3], 1):
            print(f"   {i}. \"{testimonial['content'][:100]}...\"")
            print(f"      - {testimonial['author']}")
    
    # Show services
    if site_data['services']:
        print(f"\n🎯 Services/Offerings ({len(site_data['services'])}):")
        for service in site_data['services'][:10]:
            print(f"   - {service}")
    
    # Step 4: Save to file
    print("\n4. Saving results to file...")
    output_file = "complete_site_data.json"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(site_data, f, indent=2, ensure_ascii=False)
    
    print(f"   ✅ Saved to: {output_file}")
    
    # Close scraper
    scraper.close()
    
    print("\n" + "="*60)
    print("✅ Complete site scrape finished!")
    print("="*60)

if __name__ == "__main__":
    main()
