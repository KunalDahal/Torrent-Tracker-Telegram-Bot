# 🤖 Torrent Search Bot

A powerful Telegram bot that searches torrents across multiple anime and
general torrent sites, then compiles results into beautifully formatted
Telegraph pages with pagination and sorting support.

------------------------------------------------------------------------

## ✨ Features

### 🔎 Multi-Source Search

Search torrents from: - Nyaa.si - Tokyo Toshokan - NekoBT

### 📄 Smart Pagination

Results are automatically split into multiple Telegraph pages with
navigation buttons.

### 📊 Sorting Options

-   Sort by file size (smallest / largest)
-   Sort by seeders (lowest / highest)

### 🧲 Rich Results

Each result includes: - Title - Seeders / Leechers - File size - Magnet
link - Direct `.torrent` link (if available) - Upload date - Source site

### ⚡ Performance Optimizations

-   5-minute in-memory cache
-   Concurrent request limit (5 simultaneous connections)
-   20--40 second timeouts
-   25 results per page

### 🛡 Error Handling

-   Invalid syntax → Usage instructions
-   No results → Friendly notification
-   API failure → Graceful recovery
-   Telegraph errors → Retry-safe handling

------------------------------------------------------------------------
## 📝 Commands

  ----------------------------------------------------------------------------------------
  Command               Description                 Example
  --------------------- --------------------------- --------------------------------------
  `/start`              Show welcome message and    `/start`
                        usage guide                 

  `/search`             Search torrents with        `/search one piece -f largest -o ts`
                        filters                     
  ----------------------------------------------------------------------------------------

------------------------------------------------------------------------

## 🔧 Search Options

-o \<ny\|ts\|ne\> Required. Select source\
-f \<smallest\|largest\> Sort by file size\
-s \<smallest\|largest\> Sort by seeders

### Example

/search cyberpunk edgerunners -f largest -s largest -o ny

------------------------------------------------------------------------

## 🛠 Installation

### Prerequisites

-   Python 3.8+
-   Telegram Bot Token (from @BotFather)
-   Telegraph Token (from @telegraph)

### Setup

1.  Clone the repository

git clone https://github.com/yourusername/torrent-search-bot.git\
cd torrent-search-bot

2.  Install dependencies

pip install -r requirements.txt

3.  Create `.env` file

BOT_TOKEN=your_telegram_bot_token_here\
TELEGRAPH_TOKEN=your_telegraph_token_here

4.  Run the bot

python __main\__.py

------------------------------------------------------------------------

## 📁 Project Structure

torrent-search-bot/\
├── src/\
│ ├── web/\
│ │  ├── nyaa.py\
│ │  ├── nbt.py\
│ │  └── tosho.py\
│ ├── cmds/\
│ │  ├── start.py\
│ │  └── search.py\
│ ├── helpers/\
│ │  ├── cache.py\
│ │  ├── send.py\
│ │  └── telega.py\
│ ├── __main\__.py\
│ └── __init\__.py\
├── .env\
└── requirements.txt

------------------------------------------------------------------------

## ⚠️ Disclaimer

This bot is for educational purposes only. Users are responsible for
complying with local laws regarding torrent downloads.
