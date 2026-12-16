# Axiom Tagger
A **user tagger** for Telegram groups. It mentions people, never itself. Built on Bot API 10.5 rich messages: in-message colour buttons, rich text and premium emoji only.

## What it does
- `/all` tags every member, `/utag text` tags everyone with your own text, or reply to a message with `/all`.
- `/admins`, `/members` (non-admins), `/bots`, `/vctag` (voice chat call), `/rtag 5` (random people).
- Greeting tags with a different line every message: `/gm /ga /ge /gn /hi /wake /funny /love /motivate /weekend /food /game /party`.
- **5 people per message** (4 or 5 in `/settings`), a start message, a progress message with a Stop button, and a "Tagging complete" summary.
- `/settings` panel, `/optout` and `/optin`, `/chatinfo`, `/stop`, voice chat alerts, owner `/broadcast` and `/botstats`.
- 238 tag lines live in `data/messages.json`. Add your own lines there.

## Important: how it finds members
The Bot API cannot list all group members. The bot learns members when they **send a message, join, or are an admin**. Make the bot an **admin** so it sees every join and leave. In a brand new group, `/all` tags the members it has seen so far. Telegram also gives bots no list of who is inside a voice chat, so `/vctag` calls all known members.

## Setup
1. Create a bot in @BotFather. The account that owns the bot needs Telegram Premium for premium emoji.
2. Copy `.env.example` to `.env` and fill it.
3. `pip install -r requirements.txt` then `python tagger_bot.py`
4. Press `/start` in a private chat once (this uploads the start image), then add the bot to a group as admin.

## Hosting (Python 3.15)
Set `BOT_TOKEN`, `OWNER_ID`, `MONGODB_URI` (and the support links) on every host. If a host does not support 3.15 yet, change `.python-version` and the `Dockerfile` to 3.14.
- **Heroku:** deploy, then turn the `worker` dyno on. `app.json` has no dyno size, so your account default is used.
- **VPS:** `docker compose up -d --build`
- **Railway:** new project from the repo. `railway.json` uses the Dockerfile.
- **Koyeb:** create a service from the repo using the Dockerfile. Set the port to 8000 and add the variable `PORT=8000`.
- **Render:** `render.yaml` creates a free web service. It sleeps without traffic, so ping its URL every 5 minutes, or change `type` to `worker`.

Run only one copy of the bot at a time.
