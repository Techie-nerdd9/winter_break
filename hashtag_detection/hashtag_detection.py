from collections import Counter, deque
from datetime import datetime, timedelta
import re


class TrendingHashtags:
    WINDOW = timedelta(minutes=60)
    TAG_PATTERN = re.compile(r"#(\w+)")

    def __init__(self):
        # Stores (timestamp, list_of_hashtags) in arrival/timestamp order
        self.events = deque()
        self.counts = Counter()

    def _evict_expired(self, current_time: datetime):
        cutoff = current_time - self.WINDOW
        while self.events and self.events[0][0] <= cutoff:
            _, expired_tags = self.events.popleft()
            self.counts.subtract(expired_tags)
            for tag in set(expired_tags):
                if self.counts[tag] <= 0:
                    del self.counts[tag]

    def add_post(self, text: str, timestamp: datetime):
        tags = [tag.lower() for tag in self.TAG_PATTERN.findall(text)]
        self.events.append((timestamp, tags))
        self.counts.update(tags)
        self._evict_expired(timestamp)
        return self.top_five()

    def top_five(self):
        # Sort by descending count, then alphabetically for deterministic ties
        ranked = sorted(self.counts.items(), key=lambda item: (-item[1], item[0]))
        return ranked[:5]

    def display_top_five(self):
        top = self.top_five()
        print("Top 5 Trending Hashtags (Last 60 mins):")
        if not top:
            print("  No hashtags in window.")
            return
        for rank, (tag, count) in enumerate(top, start=1):
            print(f"  {rank}. #{tag} ({count})")


if __name__ == "__main__":
    tracker = TrendingHashtags()
    base = datetime(2026, 12, 7, 12, 0, 0)

    tracker.add_post("Launching our new #AI and #Python tool! #Tech", base)
    tracker.add_post("More #AI benchmarks and #Python tips today #Coding #Dev", base + timedelta(minutes=10))
    tracker.add_post("Coffee and #Python #AI #Music #Travel", base + timedelta(minutes=25))
    tracker.display_top_five()

    # After 60 minutes, the first post expires
    tracker._evict_expired(base + timedelta(minutes=61))
    print("\nAfter 61 minutes:")
    tracker.display_top_five()

