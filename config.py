
import os

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_MARKETS_ID = int(os.getenv("CHANNEL_MARKETS_ID", "0"))
CHANNEL_GEO_ID = int(os.getenv("CHANNEL_GEO_ID", "0"))
FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY")
POLL_INTERVAL_SECONDS = int(os.getenv("POLL_INTERVAL_SECONDS", "60"))
MAX_POSTS_PER_CYCLE = int(os.getenv("MAX_POSTS_PER_CYCLE", "6"))
SEEN_STORE = os.getenv("SEEN_STORE", "seen.json")
SOURCES_FILE = os.getenv("SOURCES_FILE", "sources.yaml")
USER_AGENT = os.getenv("USER_AGENT", "discord-news-bot/1.0")
