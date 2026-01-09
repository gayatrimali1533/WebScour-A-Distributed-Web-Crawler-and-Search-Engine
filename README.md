🕷️ WebScour – Web Crawler Using Python
WebScour is a Python-based web crawler developed as part of my Infosys Virtual Internship Program.
The project focuses on automated information discovery, web page collection, and building a strong foundation for a search engine pipeline.

📌 Project Overview
The internet contains a massive amount of information, making manual data collection inefficient and impractical.
WebScour solves this problem by automatically discovering, crawling, and storing web pages starting from a given seed URL.

The crawler follows a FIFO (queue-based) approach, avoids duplicate visits, filters invalid links, restricts crawling to the same domain, and stores downloaded pages locally for further processing and searching.

❓ What Problem Does WebScour Solve?
Challenges on the Web
Huge amount of information available online
Manual discovery and collection of pages is time-consuming
Difficulty in organizing and searching collected data
WebScour Solution
WebScour automates this process by:

Crawling selected websites
Collecting and storing page content
Preparing data for indexing and searching
🔍 Web Crawling Pipeline
WebScour is designed based on the standard search engine workflow:

Crawling → Collecting → Indexing → Searching

1️⃣ Crawling
Starts from a seed URL
Downloads the web page
Extracts hyperlinks
Discovers new pages recursively
Avoids duplicate URLs
Restricts crawling to the same domain
2️⃣ Collecting
Stores downloaded HTML pages locally
Creates a structured dataset for future processing
3️⃣ Indexing (Future Scope)
Organizes collected content
Builds keyword-based indexes for fast searching
4️⃣ Searching (Future Scope)
Allows users to search indexed content
Forms the final layer of a search engine
Current Implementation Status:

✔ Crawling
✔ Collecting
❌ Indexing (future enhancement)
❌ Searching (future enhancement)
🎯 Main Focus of the Web Crawler
The WebScour crawler primarily focuses on:

🔹 Information Discovery
Automatically finding new web pages through hyperlinks.

🔹 Automation
Removing manual effort by automatically fetching, filtering, and storing pages.

🔹 Search Enablement
Preparing clean and structured data that can later be indexed and searched.

🏗️ System Architecture
The architecture of WebScour follows real-world search engine design:

Seed URL --> Web Crawler --> Page Storage --> Indexer -->Search Engine

Component Description
Seed URL
The starting point of the crawl that defines the scope.

Web Crawler

Fetches web pages
Handles retries on failure
Extracts and filters links
Avoids duplicate crawling
Enforces same-domain restriction
Page Storage

Saves HTML pages locally
Maintains crawled data for analysis
Indexer (Future Scope)

Converts pages into searchable data
Search Engine (Future Scope)

Provides keyword-based search functionality
🧰 Tech Stack – Python Focused
Programming Language
Python 3
Core Python Concepts Used
Functions and modules
Data structures:
list (queue)
set (visited URLs)
File handling
Exception handling
Retry logic
Libraries and Tools
Requests – HTTP requests
BeautifulSoup – HTML parsing
OS module – file and directory handling
Time module – delays and performance tracking
urllib.parse – URL normalization and domain extraction
⚙️ How the Crawler Works
Initialize a queue with a seed URL
Fetch the webpage content
Save the HTML page locally
Extract valid HTTP/HTTPS links
Filter invalid links (mailto, javascript, tel, #)
Restrict crawling to the same domain
Avoid duplicate URLs using a visited set
Retry failed requests (limited attempts)
Repeat until the maximum page limit is reached
✨ Features Implemented
FIFO queue-based crawling
Same-domain crawling only
Duplicate URL prevention
Invalid link filtering
Retry logic for failed URLs
Politeness delay (0.5 seconds)
Local storage of HTML pages
Performance measurement (time & average speed)
Logging of visited URLs
Component Description
Seed URL – Starting point of the crawl
Web Crawler – Fetches pages, extracts links, filters URLs, avoids duplicates
Page Storage – Stores HTML pages locally
Indexer (Future) – Builds searchable indexes
Search Engine (Future) – Provides query-based search
🧰 Tech Stack
Language: Python 3
Libraries:
Requests (HTTP requests)
BeautifulSoup (HTML parsing)
OS (file handling)
Time (delay and performance)
urllib.parse (URL handling)
⚙️ How the Crawler Works
Initialize queue with seed URL
Fetch webpage content
Save HTML locally
Extract valid HTTP/HTTPS links
Filter invalid links (mailto, javascript, tel, #)
Restrict crawling to same domain
Avoid duplicate URLs
Retry failed requests
Stop when page limit is reached
✨ Features Implemented
FIFO queue-based crawling
Same-domain crawling only
Duplicate URL prevention
Invalid link filtering
Retry logic for failed URLs
Politeness delay (0.5 seconds)
Local storage of pages
Performance measurement
Visited URL logging
