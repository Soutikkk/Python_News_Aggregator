# 📰 Python RSS News Aggregator

A simple, robust, and beginner-friendly Python 3 command-line interface (CLI) application that aggregates news articles from multiple popular RSS feeds, combines them, sorts them by publication date, and displays them in a clean format.

## Features

- **Multi-Source Aggregation**: Fetches articles from BBC News, CNN, Hacker News, and Reuters.
- **Graceful Error Handling**: Resilient to network outages, HTTP errors, and feed parsing issues.
- **Date sorting**: Automatically parses dates across different feed formats and sorts articles in reverse chronological order (newest first).
- **Interactive CLI Menu**:
  - **Source Filtering**: Show articles only from a specific source (e.g., only Hacker News or BBC News).
  - **Article Limits**: Control how many headlines are displayed on the screen at a single time (default is 10).
  - **Keyword Search**: Filter articles using case-insensitive keyword searches on headlines.
  - **Feed Refresh**: Refresh RSS feeds on demand to pull down the latest stories.
  
---

## RSS Feed Configuration

The application aggregates the following RSS feeds:
1. **BBC News (World)**: `https://feeds.bbci.co.uk/news/world/rss.xml`
2. **CNN (Top Stories)**: `https://rss.cnn.com/rss/cnn_topstories.rss`
3. **Hacker News (Front Page)**: `https://news.ycombinator.com/rss`
4. **Reuters**: Google News-backed RSS search for Reuters (`https://news.google.com/rss/search?q=site:reuters.com`) since Reuters deprecated public RSS feeds in 2020.

---

## Installation & Setup Instructions

Follow these steps to run the application on your computer:

### 1. Prerequisites
Ensure you have **Python 3.6 or newer** installed on your system. You can verify your version by running:
```bash
python --version
```

### 2. Clone or Navigate to the Directory
Make sure you are in the application root directory:
```bash
cd "c:/Users/USER/Desktop/MISCELLANEOUS/Mini Projects/News Aggregator"
```

### 3. Create a Virtual Environment (Recommended)
Creating an isolated virtual environment is a best practice to avoid package conflicts with other projects.
```bash
# Create a virtual environment named '.venv'
python -m venv .venv

# Activate the virtual environment
# On Windows:
.venv\Scripts\activate

# On macOS/Linux:
source .venv/bin/activate
```

### 4. Install Dependencies
Install the required parsing library `feedparser` using the provided `requirements.txt`:
```bash
pip install -r requirements.txt
```

---

## Execution Guide

To start the news aggregator, make sure your virtual environment is active and run:
```bash
python news_aggregator.py
```

### Navigating the Interactive Menu
Once launched, the app fetches the latest feeds and presents an interactive CLI interface:
- **Display**: It lists the title, source, publication date, and link for each article.
- **Set Article Limit (Press `1`)**: Enter a number to set how many articles to display at once.
- **Filter by Source (Press `2`)**: Select one of the available sources to narrow down feed items.
- **Search Headlines (Press `3`)**: Enter a keyword (e.g., `tech`, `space`, `election`) to filter headlines.
- **Clear Filters (Press `4`)**: Clears the keyword and source filters, and resets the display limit to 10.
- **Refresh Feeds (Press `5`)**: Reloads feeds from the network to fetch the latest stories.
- **Exit (Press `6` or press `Ctrl + C`)**: Closes the application.
