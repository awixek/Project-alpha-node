"""Telegram se aaya idea AN-01 tak le jata hai. Input: PAYLOAD env (JSON)."""
import json
import os
import urllib.request
from pathlib import Path

from adapters.youtube_research import YouTubeResearchProvider
from agents.an01 import ResearchCoordinator, ResearchCore, ResearchProviderRegistry, ResearchRequest


def telegram(text: str) -> None:
    token, chat = os.getenv("TELEGRAM_BOT_TOKEN"), os.getenv("TELEGRAM_CHAT_ID")
    if not (token and chat):
        return
    body = json.dumps({"chat_id": chat, "text": text[:4000], "disable_web_page_preview": True}).encode()
    try:
        urllib.request.urlopen(urllib.request.Request(
            f"https://api.telegram.org/bot{token}/sendMessage", body, {"Content-Type": "application/json"}), timeout=30)
    except OSError as exc:
        print(f"WARN telegram: {type(exc).__name__}")


def main() -> None:
    payload = json.loads(os.environ["PAYLOAD"])
    idea, action = payload["idea"], payload["action"]
    data = dict(idea["research_request"])
    data["keywords"] = data["keywords"][:1]  # kai phrases jodne se search bigadti hai
    request = ResearchRequest.model_validate(data)

    registry = ResearchProviderRegistry()
    registry.register(YouTubeResearchProvider())
    result = ResearchCore(coordinator=ResearchCoordinator(providers=registry)).execute(request)
    batch = result.payload

    record = {"action": action, "source": payload.get("source"), "idea": idea,
              "research": batch.model_dump(mode="json") if batch else None}
    folder = Path("approved" if action == "approve" else "research")
    folder.mkdir(exist_ok=True)
    (folder / f"{request.mission_id}.json").write_text(json.dumps(record, indent=1), encoding="utf-8")

    if not batch or not batch.candidates:
        failures = batch.provider_failures if batch else result.error
        telegram(f"AN-01: '{idea['title']}' pe research nahi mili. {failures}"[:600])
        raise SystemExit(1)
    lines = [f"AN-01 research: {idea['title']}", ""]
    for number, candidate in enumerate(batch.candidates[:6], 1):
        url = next((str(s.url) for s in candidate.sources if getattr(s, "url", None)), "")
        lines += [f"{number}. {candidate.title}", url]
    lines += ["", "Is pe baat karni ho to seedha likho."]
    telegram("\n".join(lines))


if __name__ == "__main__":
    main()
