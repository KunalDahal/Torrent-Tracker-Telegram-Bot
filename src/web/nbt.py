import aiohttp
import xml.etree.ElementTree as ET
import urllib.parse
import re


async def search_nbt(query):
    results = []

    base_url = "https://nekobt.to/api/torznab/api"
    params = {
        "t": "search",
        "q": query
    }
    url = f"{base_url}?{urllib.parse.urlencode(params)}"

    timeout = aiohttp.ClientTimeout(total=20)

    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(url) as r:
            if r.status != 200:
                return results

            xml_text = await r.text()
            root = ET.fromstring(xml_text)

            ns = {
                "torznab": "http://torznab.com/schemas/2015/feed"
            }

            for item in root.findall(".//item")[:250]:

                title = item.findtext("title") or ""
                # Remove {Tags: ...} if it appears in the title
                title = re.sub(r"\s*\{Tags:[^}]*\}", "", title).strip()

                guid = item.findtext("guid")
                pub_date = item.findtext("pubDate")
                size_text = item.findtext("size")

                # Magnet from enclosure
                enclosure = item.find("enclosure")
                magnet = enclosure.attrib.get("url") if enclosure is not None else None

                # Torznab attributes
                seeders = 0
                leechers = 0

                for attr in item.findall("torznab:attr", ns):
                    name = attr.attrib.get("name")
                    value = attr.attrib.get("value")

                    if name == "seeders":
                        seeders = int(value)
                    elif name == "leechers":
                        leechers = int(value)

                # Convert size
                try:
                    size_bytes = int(size_text)
                    if size_bytes >= 1024**3:
                        size_text = f"{round(size_bytes / (1024**3), 2)} GiB"
                    else:
                        size_text = f"{round(size_bytes / (1024**2), 1)} MiB"
                except:
                    size_text = "Unknown"

                results.append({
                    "title": title,
                    "torrent_link": None,
                    "view_link": guid,
                    "date": pub_date,
                    "seeders": str(seeders),
                    "leechers": str(leechers),
                    "size": size_text,
                    "magnet": magnet,
                    "source": "NekoBT"
                })

    return results