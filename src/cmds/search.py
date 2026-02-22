from telegram import Update
from telegram.ext import ContextTypes
from src.web.nyaa import search_nyaa
from src.web.nbt import search_nbt
from src.web.tosho import search_tosho
from helpers.telega import create_telegraph_page
from helpers.cache import search_cache


def size_to_mb(size_str):
    try:
        size_str = size_str.replace(",", "")
        if "GiB" in size_str:
            return float(size_str.split()[0]) * 1024
        if "MiB" in size_str:
            return float(size_str.split()[0])
        if "KiB" in size_str:
            return float(size_str.split()[0]) / 1024
    except:
        return 0
    return 0


async def search_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.args:
        await update.message.reply_text(
            "/search title -o ny/ne -f s/l -s s/l"
        )
        return

    args = context.args.copy()

    size_sort = None
    seeder_sort = None
    source_filter = None

    i = 0
    while i < len(args):
        if args[i] == "-f" and i+1 < len(args):
            size_sort = args[i+1].lower()
            del args[i:i+2]
        elif args[i] == "-s" and i+1 < len(args):
            seeder_sort = args[i+1].lower()
            del args[i:i+2]
        elif args[i] == "-o" and i+1 < len(args):
            source_filter = args[i+1].lower()
            del args[i:i+2]
        else:
            i += 1

    if source_filter not in ("ny", "ne", "ts"):
        await update.message.reply_text("❌ -o required (ny or ne or ts)")
        return

    title = " ".join(args).strip()
    if not title:
        await update.message.reply_text("❌ Missing title")
        return

    cache_key = f"{title}:{source_filter}"
    cached = await search_cache.get(cache_key)

    status = await update.message.reply_text("🔍 Searching...")

    if cached:
        results = cached
    else:
        if source_filter == "ny":
            results = await search_nyaa(title)
        elif source_filter == "ts":
            results = await search_tosho(title)
        else:
            results = await search_nbt(title)

        if not results:
            await status.edit_text("❌ No results found.")
            return

        await search_cache.set(cache_key, results)

    if size_sort in ("s", "l"):
        reverse = True if size_sort == "l" else False
        results.sort(key=lambda x: size_to_mb(x["size"]), reverse=reverse)

    if seeder_sort in ("s", "l"):
        reverse = True if seeder_sort == "l" else False
        results.sort(key=lambda x: int(x["seeders"]), reverse=reverse)

    url = await create_telegraph_page(title, results)

    if not url:
        await status.edit_text("❌ Telegraph failed.")
        return

    await status.edit_text(f"✅ {len(results)} results\n{url}")