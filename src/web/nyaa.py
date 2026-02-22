import aiohttp
import xml.etree.ElementTree as ET
import urllib.parse

async def search_nyaa(query):
    results = []
    rss_url = f"https://nyaa.si/?page=rss&q={query}"
    timeout = aiohttp.ClientTimeout(total=20)

    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(rss_url) as r:
            if r.status != 200:
                return results

            xml_text = await r.text()
            root = ET.fromstring(xml_text)
            ns = {"nyaa": "https://nyaa.si/xmlns/nyaa"}
            for item in root.findall(".//item")[:250]:
                title = item.findtext("title")
                link = item.findtext("link")
                guid = item.findtext("guid")
                pub_date = item.findtext("pubDate")
                seeders = item.find("nyaa:seeders", ns)
                leechers = item.find("nyaa:leechers", ns)
                size = item.find("nyaa:size", ns)
                infohash = item.find("nyaa:infoHash", ns)
                seeders = int(seeders.text) if seeders is not None else 0
                leechers = int(leechers.text) if leechers is not None else 0
                size_text = size.text if size is not None else "Unknown"
                magnet = None
                hash_value = None
                if infohash is not None and infohash.text:
                    hash_value = infohash.text
                elif guid and "/view/" in guid:
                    hash_value = guid.split("/")[-1]
                if hash_value:
                    encoded_title = urllib.parse.quote(title)
                    magnet = f"magnet:?xt=urn:btih:{hash_value}&dn={encoded_title}"
                results.append({
                    "title": title,
                    "torrent_link": link,
                    "view_link": guid,
                    "date": pub_date,
                    "seeders": str(seeders),
                    "leechers": str(leechers),
                    "size": size_text,
                    "magnet": magnet,
                    "source": "Nyaa"
                })
                
    return results