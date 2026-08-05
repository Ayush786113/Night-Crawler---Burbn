
# Disclaimer

This project is intended for educational and research purposes.

The repository does not contain:

- Instagram account datasets
- Crawled user information
- Authentication credentials
- Session cookies
- Database dumps

Users are responsible for complying with Instagram's Terms of Use and applicable laws when running the crawler.
# Night Crawler - Burbn

A scalable Instagram graph crawler that continuously discovers public Instagram accounts and their follow relationships, building a directed social graph for graph analysis and shortest-path applications.

The crawler performs incremental graph traversal, maintains a persistent crawl queue, retries failed requests, and stores discovered users and relationships in SQLite.

The motivation for this project came from a curiosity to test a theory, [Six Degrees of Separation](https://en.wikipedia.org/wiki/Six_degrees_of_separation). I wanted to test this theory in practice but didn't have the proper dataset so I made my own. The crawler used to silently crawl Instagram at night hence the name Night Crawler.

Let me know if you know what Burbn is :)
# Demo

Cupid's Trove - https://cupid.starnix.in

    The public demo runs on a very small self-hosted server intended only for demonstration purposes. Please avoid excessive automated requests, stress testing, or repeated searches, as the server has limited resources and may become unavailable.
# Features
- Continuous graph traversal
- Automatic queue management
- Persistent crawl state
- Retry mechanism for failed accounts
- Automatic De-duplication
- Session-based authentication
- SQLite storage
- Designed for long-running execution
# Documentation

### Current Dataset

    👤 Users: 3.3+ Million
    🔗 Follow Relationships: 6.0+ Million
    🔄 Continuously expanding through the crawler

### The crawler repeatedly:

- Picks an account from the queue.
- Fetches its public followings' list.
- Stores newly discovered users.
- Stores follow relationships.
- Adds unseen users back into the crawl queue.
- Retries temporarily failed requests after a configurable delay.

### How it Works:
    
    Seed Accounts
        │
        ▼
    Crawl Queue
        │
        ▼
    Instagram Public Endpoints
        │
        ▼
    Extract Users & Followings
        │
        ▼
    SQLite Database
        │
        ├── users
        ├── followings
        ├── queue
        ├── visited
        └── dead

### Database Schema

    The crawler maintains the following tables:

    Table	Purpose
    users	Public account metadata
    followings	Directed graph edges
    queue	Pending crawl tasks
    visited	Successfully crawled accounts
    dead	Permanently inaccessible accounts
## Tech Stack

**API Reverse Engineering:** Insomnia, Burp Suite

**Developeent:** Python

**Hosting and Continuous Running:** [Starnix Cloud]("https://starnix.in")
## Environment Variables

To run this project, you will need to add the following environment variables to your .env file

    csrftoken

    sessionid

    id


## FAQ

#### Does this scrape private accounts?

No. 

It only collects publicly available profile metadata like the Instagram ID, username, fullname, profile picture URL (which eventually gets invalid), if the account is private, verified or both.

#### How do I get the credentials for the environment?

This application is for learning purposes. I cannot directly provide the trick to obtain them. The user have to figure it out on their own. I can only hint at API reverse engineering. 

#### Is this application collecting personal information?

The night crawler does not collect or store any personal information. The only informations collected are for building the directed graph based on who follows whom.

#### Are the collected information stored securely?

Yes.

The collected data is securely stored outside public reach and is only used for learning purposes. 
## Authors

[Ayush](https://www.github.com/ayush786113)

