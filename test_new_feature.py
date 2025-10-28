"""
Quick test to verify the new scrape_entire_site() feature works!

Run this to make sure everything is working correctly.
"""

def test_import():
    """Test that we can import the package."""
    print("1. Testing import...")
    try:
        from carm_web_scraper import WebScraper, ContactExtractor
        print("   ✅ Import successful!")
        return True
    except Exception as e:
        print(f"   ❌ Import failed: {e}")
        return False


def test_single_page():
    """Test single page scraping (existing feature)."""
    print("\n2. Testing single page scraping...")
    try:
        from carm_web_scraper import WebScraper, ContactExtractor
        
        scraper = WebScraper()
        html = scraper.get("https://example.com")
        
        if html and len(html) > 0:
            print("   ✅ Single page scraping works!")
            scraper.close()
            return True
        else:
            print("   ❌ Single page scraping failed")
            scraper.close()
            return False
    except Exception as e:
        print(f"   ❌ Single page test failed: {e}")
        return False


def test_complete_site():
    """Test the new scrape_entire_site() feature."""
    print("\n3. Testing complete site scraping (NEW FEATURE)...")
    try:
        from carm_web_scraper import WebScraper
        
        scraper = WebScraper()
        
        # Test the new feature
        site_data = scraper.scrape_entire_site(
            "https://example.com",
            max_pages=2,  # Small test
            parallel=False  # Sequential for testing
        )
        
        # Verify structure
        required_keys = [
            "base_url", "pages_scraped", "emails", "phones",
            "social_links", "owner_name", "testimonials",
            "services", "all_text", "stats"
        ]
        
        missing_keys = [key for key in required_keys if key not in site_data]
        
        if missing_keys:
            print(f"   ❌ Missing keys: {missing_keys}")
            scraper.close()
            return False
        
        # Show what we got
        print(f"   ✅ Complete site scraping works!")
        print(f"      Pages scraped: {site_data['stats']['pages_scraped']}")
        print(f"      Emails found: {site_data['stats']['emails_found']}")
        print(f"      Phones found: {site_data['stats']['phones_found']}")
        
        scraper.close()
        return True
        
    except Exception as e:
        print(f"   ❌ Complete site test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all tests."""
    print("="*60)
    print("Testing carm-web-scraper Package")
    print("="*60)
    
    results = []
    
    # Run tests
    results.append(("Import", test_import()))
    results.append(("Single Page", test_single_page()))
    results.append(("Complete Site (NEW)", test_complete_site()))
    
    # Summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    
    for name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {name}")
    
    all_passed = all(result for _, result in results)
    
    if all_passed:
        print("\n🎉 All tests passed! Your package is working great!")
        print("\n✅ Ready to push to GitHub!")
    else:
        print("\n⚠️  Some tests failed. Check the errors above.")
    
    return all_passed


if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
