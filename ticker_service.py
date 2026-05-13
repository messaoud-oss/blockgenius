"""
BlockGenius Hero Ticker Service
================================
Fetches crypto prices from CoinGecko and news from CryptoPanic/NewsAPI,
caches them in memory for 10 minutes, and translates news automatically.
Uses `requests` (sync) with `asyncio.to_thread` for async compatibility.
"""

import asyncio
import json
import time
from datetime import datetime
from typing import Optional

# Use requests (sync, widely compatible)
try:
    import requests
except ImportError:
    requests = None

# Use deep-translator (compatible with Python 3.14+)
try:
    from deep_translator import GoogleTranslator as DeepGoogleTranslator
    HAS_TRANSLATOR = True
except ImportError:
    HAS_TRANSLATOR = False

# ===== CONFIGURATION =====
CACHE_DURATION = 60  # 1 minute in seconds for near real-time updates
COINGECKO_API = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana,stellar,ripple,hedera-hashgraph,quant-network,algorand&vs_currencies=usd&include_24hr_change=true"
CRYPTOPANIC_API = "https://cryptopanic.com/api/v1/posts/?auth_token=public&kind=news&limit=5"
NEWSAPI_KEY = ""  # Optional: Add your NewsAPI key here
NEWSAPI_URL = f"https://newsapi.org/v2/everything?q=cryptocurrency+blockchain&language=en&pageSize=5&sortBy=publishedAt&apiKey={NEWSAPI_KEY}"

# ===== IN-MEMORY CACHE =====
_cache = {
    "prices": {"data": None, "timestamp": 0},
    "news": {"data": None, "timestamp": 0},
    "translated_news": {}  # lang -> list of translated news items
}


def _is_cache_valid(cache_key: str) -> bool:
    """Check if cached data is still valid (within 10 minutes)."""
    return (time.time() - _cache[cache_key]["timestamp"]) < CACHE_DURATION


async def fetch_prices() -> list[dict]:
    """
    Fetch crypto prices from CoinGecko API.
    Returns a list of dicts with: id, name, symbol, price, change_24h
    """
    # Return cached data if valid
    if _is_cache_valid("prices") and _cache["prices"]["data"]:
        return _cache["prices"]["data"]

    if requests is None:
        return _get_fallback_prices()

    try:
        # Run sync requests in thread pool to avoid blocking
        response = await asyncio.to_thread(
            requests.get, COINGECKO_API, timeout=15
        )
        response.raise_for_status()
        data = response.json()

        coin_map = {
            "bitcoin": {"name": "Bitcoin", "symbol": "BTC"},
            "ethereum": {"name": "Ethereum", "symbol": "ETH"},
            "solana": {"name": "Solana", "symbol": "SOL"},
            "stellar": {"name": "Stellar", "symbol": "XLM"},
            "ripple": {"name": "Ripple", "symbol": "XRP"},
            "hedera-hashgraph": {"name": "Hedera", "symbol": "HBAR"},
            "quant-network": {"name": "Quant", "symbol": "QNT"},
            "algorand": {"name": "Algorand", "symbol": "ALGO"},
        }

        prices = []
        for coin_id, info in coin_map.items():
            if coin_id in data:
                coin_data = data[coin_id]
                prices.append({
                    "id": coin_id,
                    "name": info["name"],
                    "symbol": info["symbol"],
                    "price": coin_data.get("usd", 0),
                    "change_24h": coin_data.get("usd_24h_change", 0),
                })

        # Update cache
        _cache["prices"]["data"] = prices
        _cache["prices"]["timestamp"] = time.time()
        return prices

    except Exception as e:
        print(f"[Ticker] CoinGecko API error: {e}")
        # Return cached data even if expired, or fallback
        if _cache["prices"]["data"]:
            return _cache["prices"]["data"]
        return _get_fallback_prices()


def _get_fallback_prices() -> list[dict]:
    """Fallback prices when API is unavailable."""
    return [
        {"id": "bitcoin", "name": "Bitcoin", "symbol": "BTC", "price": 67450.32, "change_24h": 2.34},
        {"id": "ethereum", "name": "Ethereum", "symbol": "ETH", "price": 3456.78, "change_24h": -1.23},
        {"id": "solana", "name": "Solana", "symbol": "SOL", "price": 172.45, "change_24h": 5.67},
        {"id": "ripple", "name": "Ripple", "symbol": "XRP", "price": 0.5289, "change_24h": 1.23},
        {"id": "stellar", "name": "Stellar", "symbol": "XLM", "price": 0.1089, "change_24h": -0.45},
        {"id": "hedera-hashgraph", "name": "Hedera", "symbol": "HBAR", "price": 0.0789, "change_24h": 3.45},
        {"id": "quant-network", "name": "Quant", "symbol": "QNT", "price": 89.45, "change_24h": -2.10},
        {"id": "algorand", "name": "Algorand", "symbol": "ALGO", "price": 0.1678, "change_24h": 4.56},
    ]


async def fetch_news() -> list[dict]:
    """
    Fetch latest crypto news from CryptoPanic (or NewsAPI as fallback).
    Returns a list of dicts with: title, source, url, published_at
    """
    # Return cached data if valid
    if _is_cache_valid("news") and _cache["news"]["data"]:
        return _cache["news"]["data"]

    if requests is None:
        return _get_fallback_news()

    # Try CryptoPanic first
    try:
        response = await asyncio.to_thread(
            requests.get, CRYPTOPANIC_API, timeout=15
        )
        if response.status_code == 200:
            data = response.json()
            news_items = []
            for post in data.get("results", [])[:5]:
                news_items.append({
                    "title": post.get("title", ""),
                    "source": post.get("source", {}).get("title", "CryptoPanic"),
                    "url": post.get("url", ""),
                    "published_at": post.get("published_at", ""),
                })
            if news_items:
                _cache["news"]["data"] = news_items
                _cache["news"]["timestamp"] = time.time()
                return news_items
    except Exception as e:
        print(f"[Ticker] CryptoPanic API error: {e}")

    # Fallback to NewsAPI if key is configured
    if NEWSAPI_KEY:
        try:
            response = await asyncio.to_thread(
                requests.get, NEWSAPI_URL, timeout=15
            )
            if response.status_code == 200:
                data = response.json()
                news_items = []
                for article in data.get("articles", [])[:5]:
                    news_items.append({
                        "title": article.get("title", ""),
                        "source": article.get("source", {}).get("name", "NewsAPI"),
                        "url": article.get("url", ""),
                        "published_at": article.get("publishedAt", ""),
                    })
                if news_items:
                    _cache["news"]["data"] = news_items
                    _cache["news"]["timestamp"] = time.time()
                    return news_items
        except Exception as e:
            print(f"[Ticker] NewsAPI error: {e}")

    # Return cached data even if expired, or fallback
    if _cache["news"]["data"]:
        return _cache["news"]["data"]
    return _get_fallback_news()


def _get_fallback_news() -> list[dict]:
    """Fallback news when APIs are unavailable."""
    return [
        {"title": "Bitcoin Surges Past $67K as Institutional Adoption Accelerates", "source": "CryptoNews", "url": "#", "published_at": "2026-05-11T12:00:00Z"},
        {"title": "Ethereum Layer-2 Solutions Hit New Milestone in Transaction Volume", "source": "BlockchainDaily", "url": "#", "published_at": "2026-05-11T10:30:00Z"},
        {"title": "Solana Ecosystem Expands with New DeFi Protocols Launching This Quarter", "source": "DeFiPulse", "url": "#", "published_at": "2026-05-11T09:15:00Z"},
        {"title": "Stellar Network Partners with Major Payment Providers for Cross-Border Settlements", "source": "CoinTelegraph", "url": "#", "published_at": "2026-05-11T08:45:00Z"},
        {"title": "Regulatory Clarity Boosts Blockchain Investment Worldwide", "source": "Reuters", "url": "#", "published_at": "2026-05-11T07:30:00Z"},
    ]


async def translate_news(news_items: list[dict], target_lang: str) -> list[dict]:
    """
    Translate news titles to the target language.
    Uses deep-translator library. Falls back to original English if translation fails.
    """
    if target_lang == "en" or not HAS_TRANSLATOR:
        return news_items

    # Check if we already have cached translations for this language
    cache_key = f"translated_{target_lang}"
    if cache_key in _cache.get("translated_news", {}):
        cached = _cache["translated_news"][cache_key]
        # Check if the source news hasn't changed (compare titles)
        if len(cached) == len(news_items):
            if all(c["original_title"] == n["title"] for c, n in zip(cached, news_items)):
                return cached

    translated_items = []
    try:
        # Create translator instance
        translator = DeepGoogleTranslator(source="en", target=target_lang)

        for item in news_items:
            try:
                translated_title = await asyncio.to_thread(
                    translator.translate, item["title"]
                )
            except Exception:
                translated_title = item["title"]

            translated_items.append({
                **item,
                "title": translated_title,
                "original_title": item["title"],  # Keep original for cache validation
            })

        # Cache the translated results
        if "translated_news" not in _cache:
            _cache["translated_news"] = {}
        _cache["translated_news"][cache_key] = translated_items

    except Exception as e:
        print(f"[Ticker] Translation error: {e}")
        return news_items

    return translated_items


async def get_ticker_data(lang: str = "en") -> dict:
    """
    Main function to get all ticker data (prices + news) with caching.
    This is the function called by the API endpoint.
    """
    prices_task = fetch_prices()
    news_task = fetch_news()

    prices, news = await asyncio.gather(prices_task, news_task)

    # Translate news if needed
    if lang != "en":
        news = await translate_news(news, lang)

    return {
        "prices": prices,
        "news": news,
        "cached_at": datetime.utcnow().isoformat(),
        "lang": lang,
    }


# ===== FORMAT HELPERS (used by the template) =====
def format_price(price: float) -> str:
    """Format price with appropriate decimal places."""
    if price >= 1000:
        return f"${price:,.2f}"
    elif price >= 1:
        return f"${price:,.4f}"
    else:
        return f"${price:.6f}"


def format_change(change: float) -> str:
    """Format 24h change with sign and percentage."""
    sign = "+" if change >= 0 else ""
    return f"{sign}{change:.2f}%"


def change_color_class(change: float) -> str:
    """Return CSS class based on positive/negative change."""
    return "text-neon-green" if change >= 0 else "text-red-400"
