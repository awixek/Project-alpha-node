"""AN-01 ke liye YouTube Data API provider."""
from __future__ import annotations

import html
import json
import os
import urllib.parse
import urllib.request
from datetime import datetime

from agents.an01 import ProviderSearchItem, ProviderSearchRequest, ProviderSearchResponse, ResearchProvider

API = "https://www.googleapis.com/youtube/v3/"


class YouTubeResearchProvider(ResearchProvider):
    @property
    def name(self) -> str:
        return "youtube"

    def _get(self, path: str, **params: str) -> dict:
        # Key header mein: URL error/log mein aa sakta hai
        request = urllib.request.Request(
            f"{API}{path}?{urllib.parse.urlencode(params)}",
            headers={"X-goog-api-key": os.environ["YOUTUBE_API_KEY"]},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)

    def call(self, request: ProviderSearchRequest) -> ProviderSearchResponse:
        found = self._get("search", part="snippet", type="video", maxResults="15", q=request.query[:200],
                          relevanceLanguage=request.language[:2])
        rows = [r for r in found.get("items", []) if r.get("id", {}).get("videoId")]
        ids = ",".join(r["id"]["videoId"] for r in rows)
        stats = {v["id"]: v.get("statistics", {}) for v in
                 (self._get("videos", part="statistics", id=ids).get("items", []) if ids else [])}
        items = []
        for row in rows:
            video, snippet = row["id"]["videoId"], row["snippet"]
            views = int(stats.get(video, {}).get("viewCount", 0))
            items.append(ProviderSearchItem(
                title=html.unescape(snippet["title"]),
                summary=f"{views} views. {html.unescape(snippet.get('description', ''))[:300]}",
                url=f"https://www.youtube.com/watch?v={video}",
                publisher=snippet.get("channelTitle"),
                published_at=datetime.fromisoformat(snippet["publishedAt"].replace("Z", "+00:00")),
                provider=self.name,
            ))
        return ProviderSearchResponse(provider=self.name, items=tuple(items))
