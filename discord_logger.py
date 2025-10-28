import discord
from discord.ext import commands
import requests
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv('DISCORD_BOT_TOKEN')
WEBHOOK_URL = os.getenv('WEBHOOK_URL')

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)


def send_to_webhook(data):
    """Send formatted message data to webhook"""
    try:
        response = requests.post(WEBHOOK_URL, json=data, timeout=10)
        if response.status_code not in [200, 204]:
            print(f"Webhook error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Failed to send to webhook: {e}")


@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    print(f'Logging messages to webhook: {WEBHOOK_URL[:50]}...')
    print('Bot is ready to log messages!')


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    now = datetime.now()
    timestamp = now.strftime("%I:%M:%S %p")
    date = now.strftime("%B %d, %Y")
    
    server_name = message.guild.name if message.guild else "Direct Message"
    channel_name = message.channel.name if hasattr(message.channel, 'name') else "DM"
    
    username = str(message.author)
    user_id = message.author.id
    user_display_name = message.author.display_name
    
    message_content = message.content if message.content else "[No text content]"
    
    attachments_info = []
    if message.attachments:
        for attachment in message.attachments:
            attachments_info.append({
                "filename": attachment.filename,
                "url": attachment.url
            })
    
    embeds_info = []
    if message.embeds:
        for embed in message.embeds:
            embeds_info.append({
                "title": embed.title,
                "description": embed.description
            })
    
    log_data = {
        "content": f"**Message Logged**",
        "embeds": [{
            "title": "📨 New Message",
            "color": 3447003,
            "fields": [
                {
                    "name": "🕒 Time",
                    "value": timestamp,
                    "inline": True
                },
                {
                    "name": "📅 Date",
                    "value": date,
                    "inline": True
                },
                {
                    "name": "👤 User",
                    "value": f"{user_display_name} ({username})",
                    "inline": False
                },
                {
                    "name": "🆔 User ID",
                    "value": str(user_id),
                    "inline": True
                },
                {
                    "name": "🏠 Server",
                    "value": server_name,
                    "inline": True
                },
                {
                    "name": "💬 Channel",
                    "value": f"#{channel_name}",
                    "inline": True
                },
                {
                    "name": "📝 Message Content",
                    "value": message_content[:1024],
                    "inline": False
                }
            ],
            "footer": {
                "text": f"Message ID: {message.id}"
            },
            "timestamp": now.isoformat()
        }]
    }
    
    if attachments_info:
        attachment_text = "\n".join([f"[{att['filename']}]({att['url']})" for att in attachments_info])
        log_data["embeds"][0]["fields"].append({
            "name": "📎 Attachments",
            "value": attachment_text[:1024],
            "inline": False
        })
    
    if embeds_info:
        embed_text = "\n".join([f"**{emb.get('title', 'No title')}**: {emb.get('description', 'No description')[:100]}" for emb in embeds_info])
        log_data["embeds"][0]["fields"].append({
            "name": "📋 Embeds",
            "value": embed_text[:1024],
            "inline": False
        })
    
    send_to_webhook(log_data)
    
    await bot.process_commands(message)


@bot.event
async def on_message_edit(before, after):
    """Log edited messages"""
    if after.author == bot.user:
        return
    
    now = datetime.now()
    timestamp = now.strftime("%I:%M:%S %p")
    date = now.strftime("%B %d, %Y")
    
    server_name = after.guild.name if after.guild else "Direct Message"
    channel_name = after.channel.name if hasattr(after.channel, 'name') else "DM"
    
    log_data = {
        "content": f"**Message Edited**",
        "embeds": [{
            "title": "✏️ Message Edited",
            "color": 16776960,
            "fields": [
                {
                    "name": "🕒 Time",
                    "value": timestamp,
                    "inline": True
                },
                {
                    "name": "📅 Date",
                    "value": date,
                    "inline": True
                },
                {
                    "name": "👤 User",
                    "value": f"{after.author.display_name} ({after.author})",
                    "inline": False
                },
                {
                    "name": "🏠 Server",
                    "value": server_name,
                    "inline": True
                },
                {
                    "name": "💬 Channel",
                    "value": f"#{channel_name}",
                    "inline": True
                },
                {
                    "name": "📝 Before",
                    "value": before.content[:1024] if before.content else "[No content]",
                    "inline": False
                },
                {
                    "name": "📝 After",
                    "value": after.content[:1024] if after.content else "[No content]",
                    "inline": False
                }
            ],
            "timestamp": now.isoformat()
        }]
    }
    
    send_to_webhook(log_data)


@bot.event
async def on_message_delete(message):
    """Log deleted messages"""
    if message.author == bot.user:
        return
    
    now = datetime.now()
    timestamp = now.strftime("%I:%M:%S %p")
    date = now.strftime("%B %d, %Y")
    
    server_name = message.guild.name if message.guild else "Direct Message"
    channel_name = message.channel.name if hasattr(message.channel, 'name') else "DM"
    
    log_data = {
        "content": f"**Message Deleted**",
        "embeds": [{
            "title": "🗑️ Message Deleted",
            "color": 15158332,
            "fields": [
                {
                    "name": "🕒 Time",
                    "value": timestamp,
                    "inline": True
                },
                {
                    "name": "📅 Date",
                    "value": date,
                    "inline": True
                },
                {
                    "name": "👤 User",
                    "value": f"{message.author.display_name} ({message.author})",
                    "inline": False
                },
                {
                    "name": "🏠 Server",
                    "value": server_name,
                    "inline": True
                },
                {
                    "name": "💬 Channel",
                    "value": f"#{channel_name}",
                    "inline": True
                },
                {
                    "name": "📝 Deleted Content",
                    "value": message.content[:1024] if message.content else "[No content]",
                    "inline": False
                }
            ],
            "timestamp": now.isoformat()
        }]
    }
    
    send_to_webhook(log_data)


if __name__ == "__main__":
    if not DISCORD_TOKEN:
        print("ERROR: DISCORD_BOT_TOKEN not found in .env file!")
        exit(1)
    
    if not WEBHOOK_URL:
        print("ERROR: WEBHOOK_URL not found in .env file!")
        exit(1)
    
    print("Starting Discord Message Logger Bot...")
    bot.run(DISCORD_TOKEN)
