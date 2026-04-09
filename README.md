# Gmail to Discord Streamer

This Python script polls your Gmail inbox for unread messages and streams them to a Discord channel via a webhook.

## Prerequisites

1. Python 3.7+ installed.
2. A Discord Webhook URL.
3. Google Cloud credentials (`credentials.json`).

## Setup Instructions

### 1. Discord Webhook Setup

1. In Discord, go to the channel you want messages in.
2. Click the gear icon (Edit Channel) > **Integrations** > **Webhooks**.
3. Create a new webhook, copy its **Webhook URL**.
4. Rename `.env.example` to `.env` and paste your URL:
   ```env
   DISCORD_WEBHOOK_URL=your_discord_webhook_url_here
   ```

### 2. Google Cloud Setup (Credentials)

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project.
3. Search for "Gmail API" and click **Enable**.
4. Go to **APIs & Services > OAuth consent screen**.
   - Choose "External" (or "Internal" if you have a Google Workspace).
   - Fill in the required fields (App name, support email, developer email).
   - Under Scopes, add `.../auth/gmail.modify` to allow the script to read and mark emails as read.
   - Under Test users, add your own email address (so your account can authorize the app).
5. Go to **APIs & Services > Credentials**.
   - Click **Create Credentials** > **OAuth client ID**.
   - Application type: **Desktop app**.
   - Name: Gmail to Discord (or whatever you prefer).
   - Click Create.
6. Download the JSON file, rename it to `credentials.json`, and place it in the same folder as `main.py` (`/Users/lonely/personalprojects/gmailtodiscorsd/credentials.json`).

### 3. Installation & Running

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the script:
   ```bash
   python main.py
   ```
3. The first time you run it, a browser window will open asking you to authorize the app. Once authorized, a `token.json` file will be created so you don't have to log in again.

The script continuously checks for unread emails every 30 seconds.
