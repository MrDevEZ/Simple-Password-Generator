# Discord Message Logger Bot

A Python bot that logs every Discord message to a webhook with detailed information including timestamp, date, user details, server, and channel information.

## Features

- 📨 Logs all messages sent in servers where the bot is present
- ✏️ Tracks message edits with before/after content
- 🗑️ Logs deleted messages
- 📎 Captures attachments and embeds
- 🕒 Records precise timestamps and dates
- 👤 Includes user information (username, display name, user ID)
- 🏠 Shows server and channel context
- 📋 Beautiful formatted webhook embeds with color coding

## Prerequisites

- Python 3.8 or higher
- A Discord account
- A Discord server where you have admin permissions

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Create a Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section in the left sidebar
4. Click "Add Bot"
5. Under "Privileged Gateway Intents", enable:
   - ✅ MESSAGE CONTENT INTENT
   - ✅ SERVER MEMBERS INTENT
   - ✅ PRESENCE INTENT
6. Click "Reset Token" and copy your bot token (keep this secret!)

### 3. Create a Webhook

1. Go to your Discord server
2. Right-click on the channel where you want to receive logs
3. Click "Edit Channel" > "Integrations" > "Webhooks"
4. Click "New Webhook"
5. Customize the webhook name and avatar (optional)
6. Click "Copy Webhook URL"

### 4. Configure Environment Variables

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your credentials:
   ```
   DISCORD_BOT_TOKEN=your_actual_bot_token_here
   WEBHOOK_URL=your_actual_webhook_url_here
   ```

### 5. Invite the Bot to Your Server

1. Go back to [Discord Developer Portal](https://discord.com/developers/applications)
2. Select your application
3. Go to "OAuth2" > "URL Generator"
4. Select scopes:
   - ✅ `bot`
5. Select bot permissions:
   - ✅ Read Messages/View Channels
   - ✅ Read Message History
6. Copy the generated URL and open it in your browser
7. Select your server and authorize the bot

### 6. Run the Bot

```bash
python discord_logger.py
```

You should see:
```
Starting Discord Message Logger Bot...
[Bot Name] has connected to Discord!
Logging messages to webhook: https://discord.com/api/webhooks/...
Bot is ready to log messages!
```

## What Gets Logged

### New Messages
- Time (12-hour format with AM/PM)
- Date (Month Day, Year)
- User (Display name and username)
- User ID
- Server name
- Channel name
- Message content
- Attachments (if any)
- Embeds (if any)
- Message ID

### Edited Messages
- All of the above, plus:
- Before content
- After content

### Deleted Messages
- All original message information
- Deleted content

## Security Notes

⚠️ **IMPORTANT**: 
- Never share your `.env` file or bot token
- Add `.env` to your `.gitignore` file
- The bot can see all messages in servers where it has permissions
- Use this responsibly and ensure you have permission to log messages

## Troubleshooting

### Bot doesn't log messages
- Ensure MESSAGE CONTENT INTENT is enabled in Discord Developer Portal
- Check that the bot has "Read Messages" permission in the server
- Verify your bot token and webhook URL are correct in `.env`

### Webhook errors
- Make sure the webhook URL is valid and hasn't been deleted
- Check that the webhook channel still exists

### Bot goes offline
- Check your internet connection
- Verify your bot token hasn't been regenerated
- Look for error messages in the console

## Other Projects in This Repository

### Password Generator (`main.py`)
A simple password generator tool that creates secure passwords with customizable options.

Run with:
```bash
python main.py
```

## License

This project is provided as-is for educational and personal use.
