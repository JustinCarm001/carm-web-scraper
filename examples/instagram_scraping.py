"""
Example: Instagram Scraping

This example shows how to scrape Instagram posts.

IMPORTANT: You need Instagram Graph API access!
1. Create Facebook Developer account
2. Create an app
3. Get Instagram access token
4. Add to .env file: INSTAGRAM_ACCESS_TOKEN=your_token
"""

import os
from carm_web_scraper import InstagramScraper, scrape_instagram_posts
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def example_single_post():
    """Example: Scrape a single Instagram post"""
    print("=== Single Post Example ===\n")
    
    # Check if access token exists
    if not os.getenv('INSTAGRAM_ACCESS_TOKEN'):
        print("❌ Error: INSTAGRAM_ACCESS_TOKEN not found in .env file")
        print("\nTo use Instagram scraping:")
        print("1. Get access token from Facebook Developer Console")
        print("2. Add to .env file: INSTAGRAM_ACCESS_TOKEN=your_token")
        return
    
    # Create scraper
    scraper = InstagramScraper()
    
    # Example Instagram post URL
    post_url = "https://www.instagram.com/p/ABC123/"
    
    print(f"Scraping post: {post_url}\n")
    
    # Get post data
    post = scraper.get_post_data(post_url)
    
    if post:
        print("✅ Successfully scraped post!\n")
        print(f"ID: {post.id}")
        print(f"Type: {post.media_type}")
        print(f"Caption: {post.caption[:100]}...")  # First 100 chars
        print(f"Posted: {post.timestamp}")
        print(f"Likes: {post.likes_count}")
        print(f"Comments: {post.comments_count}")
        print(f"URL: {post.permalink}")
    else:
        print("❌ Failed to scrape post")

def example_multiple_posts():
    """Example: Scrape multiple Instagram posts"""
    print("\n=== Multiple Posts Example ===\n")
    
    if not os.getenv('INSTAGRAM_ACCESS_TOKEN'):
        print("❌ Error: INSTAGRAM_ACCESS_TOKEN not found")
        return
    
    # List of Instagram post URLs
    post_urls = [
        "https://www.instagram.com/p/ABC123/",
        "https://www.instagram.com/p/DEF456/",
        "https://www.instagram.com/p/GHI789/",
    ]
    
    print(f"Scraping {len(post_urls)} posts...\n")
    
    # Scrape all posts and save to JSON
    posts = scrape_instagram_posts(
        post_urls,
        output_file="instagram_posts.json"
    )
    
    # Display summary
    print(f"\n✅ Successfully scraped {len(posts)} posts")
    
    total_likes = sum(p.likes_count or 0 for p in posts)
    total_comments = sum(p.comments_count or 0 for p in posts)
    
    print(f"Total likes: {total_likes}")
    print(f"Total comments: {total_comments}")
    
    if posts:
        avg_likes = total_likes / len(posts)
        print(f"Average likes per post: {avg_likes:.1f}")

def main():
    print("=== Instagram Scraping Examples ===\n")
    
    # Run examples
    example_single_post()
    example_multiple_posts()
    
    print("\n✅ Done!")

if __name__ == "__main__":
    main()
