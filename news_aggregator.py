#!/usr/bin/env python3
"""
RSS News Aggregator Application

This is a beginner-friendly Python application that aggregates news articles from 
multiple RSS feeds (BBC News, CNN, Hacker News, and Reuters). It formats, sorts, 
and displays articles in a clean command-line interface with interactive features 
like source filtering, headline keyword searching, and limiting the output count.

Requirements:
- Python 3
- feedparser library (run: pip install feedparser)
"""

import calendar
import time
import urllib.request
import urllib.error
import feedparser

# Configuration: Dictionary of RSS feed URLs.
# Note: Since Reuters discontinued official direct RSS feeds, we use Google News RSS
# configured specifically to search for reuters.com articles, which is highly reliable.
RSS_FEEDS = {
    "BBC News": "https://feeds.bbci.co.uk/news/world/rss.xml",
    "CNN": "http://rss.cnn.com/rss/cnn_topstories.rss",
    "Hacker News": "https://news.ycombinator.com/rss",
    "Reuters": "https://news.google.com/rss/search?q=site:reuters.com&hl=en-US&gl=US&ceid=US:en"
}


def fetch_feed(url, source_name):
    """
    Fetches and parses a single RSS feed.
    
    Handles network errors gracefully and normalizes feed entries into a 
    standardized dictionary format.
    
    Parameters:
        url (str): The URL of the RSS feed to fetch.
        source_name (str): The human-readable name of the news source.
        
    Returns:
        list: A list of dictionaries representing articles. Each dictionary contains:
              - 'title': The headline of the article.
              - 'source': The source name.
              - 'date_str': A user-friendly publication date string.
              - 'timestamp': An integer timestamp used for sorting.
              - 'link': The URL link to the original article.
    """
    # Use standard headers to mimic a normal browser request.
    # This prevents feeds from blocking python-urllib requests.
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    req = urllib.request.Request(url, headers=headers)
    
    try:
        # Fetch the feed over the network with a 10-second timeout
        with urllib.request.urlopen(req, timeout=10) as response:
            xml_data = response.read()
            
        # Parse the raw XML content using feedparser
        feed = feedparser.parse(xml_data)
        
        # Check if feedparser encountered major parsing errors (bozo = 1)
        # However, we only abort if no articles could be parsed at all.
        if feed.get("bozo", 0) == 1 and not feed.entries:
            bozo_exception = feed.get("bozo_exception", "Unknown parsing error")
            print(f"Warning: Parsing issue for {source_name}: {bozo_exception}")
            return []
            
        articles = []
        for entry in feed.entries:
            title = entry.get("title", "No Title").strip()
            link = entry.get("link", "").strip()
            
            # Extract and parse the publication date.
            # feedparser tries to normalize dates into a structured time tuple (struct_time).
            published_parsed = entry.get("published_parsed") or entry.get("updated_parsed")
            
            if published_parsed:
                # Convert struct_time to Unix epoch timestamp (UTC) for accurate sorting
                timestamp = calendar.timegm(published_parsed)
                # Format the time for human readability (YYYY-MM-DD HH:MM UTC)
                date_str = time.strftime("%Y-%m-%d %H:%M UTC", published_parsed)
            else:
                # If no date could be parsed, assign a default timestamp of 0 (will sort to the bottom)
                timestamp = 0
                date_str = "Unknown Date"
                
            articles.append({
                "title": title,
                "source": source_name,
                "date_str": date_str,
                "timestamp": timestamp,
                "link": link
            })
            
        return articles

    except urllib.error.HTTPError as e:
        print(f"[-] HTTP Error {e.code} while fetching {source_name}")
    except urllib.error.URLError as e:
        print(f"[-] Network Error fetching {source_name}: {e.reason}")
    except Exception as e:
        print(f"[-] Unexpected error fetching {source_name}: {e}")
        
    return []


def get_all_news():
    """
    Fetches articles from all configured RSS feeds, combines them into a
    single list, and sorts them by publication date (newest first).
    
    Returns:
        list: A sorted list of all combined article dictionaries.
    """
    combined_articles = []
    
    for source_name, url in RSS_FEEDS.items():
        print(f"Fetching updates from {source_name}...")
        feed_articles = fetch_feed(url, source_name)
        combined_articles.extend(feed_articles)
        
    # Sort the articles by the 'timestamp' field in descending order (newest first).
    # Articles with unknown dates (timestamp = 0) will fall back to the bottom.
    combined_articles.sort(key=lambda x: x["timestamp"], reverse=True)
    
    return combined_articles


def display_news(articles):
    """
    Displays the list of articles in a clean, user-friendly CLI format.
    
    Parameters:
        articles (list): The list of articles to display.
    """
    if not articles:
        print("\nNo articles to display.")
        return
        
    for index, article in enumerate(articles, 1):
        print(f"\n[{index}] {article['title']}")
        print(f"    Source:   {article['source']}")
        print(f"    Date:     {article['date_str']}")
        print(f"    Link:     {article['link']}")
    print()


def main():
    """
    Main function hosting the interactive command-line interface (CLI).
    Manages the control loop, menu choices, filtering, searching, and limit states.
    """
    print("=========================================================")
    print("               Welcome to News Aggregator                ")
    print("=========================================================")
    print("Press Ctrl+C at any time to exit the program.")
    print("-" * 57)
    
    # Perform initial fetching of articles
    all_articles = get_all_news()
    print(f"\nDone! Successfully loaded {len(all_articles)} articles in total.")
    
    # State variables for filters and constraints
    limit = 10  # Default limit of articles shown at once
    source_filter = None  # Filter by source name
    keyword_query = None  # Keyword search for titles
    
    while True:
        # Apply filters to create a subset of articles to show
        filtered_articles = all_articles
        
        # 1. Apply Source Filter (case-insensitive)
        if source_filter:
            filtered_articles = [
                art for art in filtered_articles 
                if art["source"].lower() == source_filter.lower()
            ]
            
        # 2. Apply Keyword Search Filter (case-insensitive)
        if keyword_query:
            filtered_articles = [
                art for art in filtered_articles 
                if keyword_query.lower() in art["title"].lower()
            ]
            
        # 3. Apply Limit constraint
        display_list = filtered_articles[:limit]
        
        # Print current active filter state header
        print("\n" + "=" * 57)
        filters_applied = []
        if source_filter:
            filters_applied.append(f"Source: {source_filter}")
        if keyword_query:
            filters_applied.append(f"Search: '{keyword_query}'")
        
        filter_status = " | ".join(filters_applied) if filters_applied else "None"
        print(f"Active Filters: {filter_status}")
        print(f"Showing {len(display_list)} of {len(filtered_articles)} matching articles")
        print("=" * 57)
        
        # Display the formatted articles
        display_news(display_list)
        
        # CLI Options Menu
        print("--- Options Menu ---")
        print(f"1. Set Article Limit (current: {limit})")
        print(f"2. Filter by Source (current: {source_filter or 'All Sources'})")
        print(f"3. Search Headlines (current: '{keyword_query}'" if keyword_query else "3. Search Headlines (current: None)")
        print("4. Clear All Filters & Reset limit")
        print("5. Refresh Feeds")
        print("6. Exit")
        
        try:
            choice = input("\nEnter choice (1-6): ").strip()
            
            if choice == "1":
                limit_input = input("Enter max number of articles to display: ").strip()
                if limit_input.isdigit() and int(limit_input) > 0:
                    limit = int(limit_input)
                else:
                    print("\n[!] Please enter a valid positive number.")
                    
            elif choice == "2":
                # Extract unique source names available in our current articles
                available_sources = sorted(list(set(art["source"] for art in all_articles)))
                
                print("\nAvailable sources:")
                for idx, src in enumerate(available_sources, 1):
                    print(f"  {idx}. {src}")
                print(f"  {len(available_sources) + 1}. All Sources (Remove Filter)")
                
                src_choice = input(f"Choose option (1-{len(available_sources) + 1}): ").strip()
                if src_choice.isdigit():
                    src_idx = int(src_choice)
                    if 1 <= src_idx <= len(available_sources):
                        source_filter = available_sources[src_idx - 1]
                        print(f"\n[+] Filter set to source: {source_filter}")
                    elif src_idx == len(available_sources) + 1:
                        source_filter = None
                        print("\n[+] Source filter removed.")
                    else:
                        print("\n[!] Invalid source index selected.")
                else:
                    print("\n[!] Invalid entry. Please enter a choice number.")
                    
            elif choice == "3":
                query_input = input("Enter keyword(s) to search for in headlines: ").strip()
                if query_input:
                    keyword_query = query_input
                    print(f"\n[+] Headline search filter set to: '{keyword_query}'")
                else:
                    keyword_query = None
                    print("\n[+] Search query cleared.")
                    
            elif choice == "4":
                source_filter = None
                keyword_query = None
                limit = 10
                print("\n[+] All filters cleared. Limit reset to 10.")
                
            elif choice == "5":
                print("\nRefreshing all RSS feeds...")
                all_articles = get_all_news()
                print(f"\n[+] Refresh complete. {len(all_articles)} articles parsed.")
                
            elif choice == "6":
                print("\nThank you for using the News Aggregator! Goodbye.")
                break
                
            else:
                print("\n[!] Invalid selection. Please choose a number between 1 and 6.")
                
        except (KeyboardInterrupt, SystemExit):
            print("\n\nExiting program. Goodbye!")
            break
        except Exception as e:
            print(f"\n[!] Unexpected error: {e}")


if __name__ == "__main__":
    main()
