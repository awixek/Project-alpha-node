# Agent One setup (phone se)

## A. Alpha Node repo (private rakho)
Ye files apne path pe daalo: `requirements.txt`, `run_agent_one.py`, `adapters/__init__.py`,
`adapters/youtube_research.py`, `agents/__init__.py` (khaali), `.github/workflows/agent_one.yml`.
Purani galat naam wali `agents/__inti__.py` delete kar do.

Secrets (Settings > Secrets and variables > Actions):
- `YOUTUBE_API_KEY`
- `TELEGRAM_BOT_TOKEN` (NAYA Agent One bot)
- `TELEGRAM_CHAT_ID` (wahi purani chat id)

YouTube key: console.cloud.google.com > project > "YouTube Data API v3" Enable > Credentials > Create API key.

## B. Naya bot
@BotFather > /newbot > token copy karo > apne naye bot ko khol ke Start dabao.

## C. GitHub tokens (fine-grained)
1. `worker-gama-read`: sirf repo-gama, Contents: Read-only
2. `worker-alpha`: sirf Alpha Node repo, Actions: Read and write + Contents: Read-only

## D. Cloudflare
1. dash.cloudflare.com/sign-up pe free account, email verify.
2. Workers & Pages > Create > "Hello World" Worker > naam `agent-one` > Deploy.
3. Edit code > sab delete > `worker.js` paste > Deploy.
4. Storage & Databases > KV > Create namespace `agent-one-state`.
5. Worker > Settings > Bindings > Add > KV namespace > Variable name `STATE`.
6. Worker > Settings > Variables and Secrets:

| Name | Type | Value |
|---|---|---|
| BOT_TOKEN | Secret | Agent One bot token |
| CHAT_ID | Secret | tumhari chat id |
| WEBHOOK_SECRET | Secret | khud banaya lamba password (sirf letters, numbers) |
| GAMA_READ_TOKEN | Secret | worker-gama-read |
| ALPHA_TOKEN | Secret | worker-alpha |
| GEMINI_API_KEY | Secret | Gemini key |
| GROQ_API_KEY | Secret | Groq key |
| GAMA_REPO | Text | awixek/repo-gama |
| ALPHA_REPO | Text | awixek/<alpha repo ka exact naam> |

7. Deploy ke baad browser mein ek baar kholo:
   `https://<worker address>/setup?key=<WEBHOOK_SECRET>`  -> `"ok":true` dikhna chahiye.

## E. Use
`/ideas y` > har idea ke neeche ✅ Aage, ❌ Nahi, 🔍 Research. Baaki kuch bhi likho to discussion.
✅ se idea `approved/` mein save hota hai aur AN-01 research bhejta hai. AN-02 aage abhi juda nahi hai.
