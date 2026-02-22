import aiohttp
import xml.etree.ElementTree as ET
import re
import urllib.parse


async def search_tosho(query: str):
    results = []
    encoded_query = urllib.parse.quote(query)
    url = f"https://www.tokyotosho.info/rss.php?terms={encoded_query}"
    timeout = aiohttp.ClientTimeout(total=20)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(url) as r:
            if r.status != 200:
                return results

            xml_text = await r.text()
            root = ET.fromstring(xml_text)

            for item in root.findall(".//item")[:250]:

                title = item.findtext("title") or ""
                title = re.sub(r"\s*\{Tags:[^}]*\}", "", title).strip()

                guid = item.findtext("guid")
                pub_date = item.findtext("pubDate")

                description = item.findtext("description") or ""

                torrent_link_match = re.search(r'href="(https?://[^"]+\.torrent)"', description)
                magnet_link_match = re.search(r'href="(magnet:\?xt=[^"]+)"', description)
                size_match = re.search(r'Size:\s*([^\s<]+)', description)

                torrent_link = torrent_link_match.group(1) if torrent_link_match else None
                magnet_link = magnet_link_match.group(1) if magnet_link_match else None
                size_text = size_match.group(1) if size_match else "Unknown"

                results.append({
                    "title": title,
                    "torrent_link": torrent_link,
                    "view_link": guid,
                    "date": pub_date,
                    "seeders": "0",
                    "leechers": "0",
                    "size": size_text,
                    "magnet": magnet_link,
                    "source": "TokyoTosho"
                })
    return results