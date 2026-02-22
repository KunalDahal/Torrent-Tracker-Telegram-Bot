import aiohttp
import json
import os
import asyncio
import urllib.parse
from dotenv import load_dotenv
from urllib.parse import urlparse

load_dotenv()
TOKEN = os.getenv("TELEGRAPH_TOKEN")

API_CREATE = "https://api.telegra.ph/createPage"
API_EDIT = "https://api.telegra.ph/editPage"


async def create_telegraph_page(title, results):
    if not TOKEN or not results:
        return None

    per_page = 25
    pages = [results[i:i + per_page] for i in range(0, len(results), per_page)]
    urls = [None] * len(pages)

    timeout = aiohttp.ClientTimeout(total=40)
    connector = aiohttp.TCPConnector(limit=5, ssl=False)

    async with aiohttp.ClientSession(timeout=timeout, connector=connector) as session:

        # STEP 1: create placeholder pages
        for i in range(len(pages)):
            async with session.post(API_CREATE, data={
                "access_token": TOKEN,
                "title": f"{title} (Page {i+1}/{len(pages)})",
                "content": json.dumps([{"tag": "p", "children": ["Loading..."]}])
            }) as resp:
                data = await resp.json()
                if not data.get("ok"):
                    print("Telegraph create error:", data)
                    return None
                urls[i] = data["result"]["url"]
            await asyncio.sleep(1)

        # STEP 2: build pages with content + navigation
        for i, page_items in enumerate(pages):
            content = []

            # Top navigation
            top_nav = []
            if i > 0:
                top_nav.append({"tag": "a", "attrs": {"href": urls[i-1]}, "children": ["◀ Prev"]})
            if i > 0 and i < len(pages) - 1:
                top_nav.append({"tag": "span", "children": [" | "]})
            if i < len(pages) - 1:
                top_nav.append({"tag": "a", "attrs": {"href": urls[i+1]}, "children": ["Next ▶"]})
            if top_nav:
                content.append({"tag": "p", "children": top_nav})
                content.append({"tag": "hr"})

            # Page items
            for idx, r in enumerate(page_items, i * per_page + 1):
                content.append({"tag": "h3", "children": [f"{idx}. {r['title']}"]})
                content.append({"tag": "p", "children": [f"⬆ {r['seeders']} | ⬇ {r['leechers']} | 📦 {r['size']}"]})

                # Links line: Magnet + Torrent
                links_line = []
                if r.get("magnet"):
                    encoded_magnet = urllib.parse.quote(r["magnet"], safe="")
                    share_url = f"https://t.me/share/url?url={encoded_magnet}"
                    links_line.append({
                        "tag": "a",
                        "attrs": {"href": share_url},
                        "children": ["🧲 Magnet"]
                    })

                if r.get("magnet") and r.get("torrent_link"):
                    links_line.append({"tag": "span", "children": [" | "]})

                if r.get("torrent_link"):
                    links_line.append({
                        "tag": "a",
                        "attrs": {"href": r["torrent_link"]},
                        "children": ["⬇ Torrent"]
                    })

                if links_line:
                    content.append({"tag": "p", "children": links_line})

                # View + Date
                content.append({"tag": "p", "children": [
                    {"tag": "a", "attrs": {"href": r["view_link"]}, "children": ["🔎 View"]},
                    f"\n📅 {r['date']}\nSource: Nyaa"
                ]})
                content.append({"tag": "hr"})

            # Bottom navigation
            bottom_nav = []
            if i > 0:
                bottom_nav.append({"tag": "a", "attrs": {"href": urls[i-1]}, "children": ["◀ Prev"]})
            if i > 0 and i < len(pages) - 1:
                bottom_nav.append({"tag": "span", "children": [" | "]})
            if i < len(pages) - 1:
                bottom_nav.append({"tag": "a", "attrs": {"href": urls[i+1]}, "children": ["Next ▶"]})

            if bottom_nav:
                content.append({"tag": "p", "children": bottom_nav})
                content.append({"tag": "hr"})

            # Edit page with full content
            parsed = urlparse(urls[i])
            path = parsed.path.lstrip("/")
            async with session.post(API_EDIT, data={
                "access_token": TOKEN,
                "path": path,
                "title": f"{title} ({i+1})",
                "content": json.dumps(content, ensure_ascii=False)
            }) as resp:
                data = await resp.json()
                if not data.get("ok"):
                    print("Telegraph edit error:", data)
                    return None
            await asyncio.sleep(1)

    return urls[0]