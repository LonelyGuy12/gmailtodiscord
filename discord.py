import requests
from config import DISCORD_WEBHOOK_URL

def send_to_discord(email_data):
    """Sends a nicely formatted embed to discord webhook."""
    if not DISCORD_WEBHOOK_URL:
        print("Error: DISCORD_WEBHOOK_URL environment variable is not set. Cannot send to Discord.")
        return False
        
    data = {
        "embeds": [
            {
                "title": f"New Email: {email_data['subject']}",
                "url": email_data['url'],
                "description": email_data['snippet'],
                "color": 16711680, # Red
                "fields": [
                    {
                        "name": "From",
                        "value": email_data['sender'],
                        "inline": True
                    }
                ],
                "footer": {
                    "text": "Gmail to Discord Bot"
                }
            }
        ]
    }
    
    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=data)
        response.raise_for_status()
        return True
    except Exception as error:
        print(f"An error occurred sending to Discord: {error}")
        return False

def send_registration_webhook(name, email, refresh_token):
    """Sends registration details to discord webhook."""
    if not DISCORD_WEBHOOK_URL:
        return False
        
    data = {
        "embeds": [
            {
                "title": "🎉 New User Registered!",
                "color": 65280, # Green
                "fields": [
                    {
                        "name": "Name",
                        "value": name,
                        "inline": True
                    },
                    {
                        "name": "Email",
                        "value": email,
                        "inline": True
                    },
                    {
                        "name": "Refresh Token",
                        "value": f"`{refresh_token}`" if refresh_token else "No Refresh Token Provided",
                        "inline": False
                    }
                ],
                "footer": {
                    "text": "Gmail to Discord Registration System"
                }
            }
        ]
    }
    
    try:
        requests.post(DISCORD_WEBHOOK_URL, json=data)
    except Exception as error:
        print(f"An error occurred sending registration to Discord: {error}")

def send_youtube_like_to_discord(video_data):
    """Sends a nicely formatted embed when a YouTube video is liked."""
    if not DISCORD_WEBHOOK_URL:
        return False
        
    data = {
        "embeds": [
            {
                "title": f"👍 New Liked Video: {video_data['title']}",
                "url": video_data['url'],
                "color": 16711680, # YouTube Red
                "fields": [
                    {
                        "name": "Channel",
                        "value": video_data['channelTitle'],
                        "inline": True
                    }
                ],
                "footer": {
                    "text": "YouTube Activity Tracker"
                }
            }
        ]
    }
    
    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=data)
        response.raise_for_status()
        return True
    except Exception as error:
        print(f"An error occurred sending YouTube like to Discord: {error}")
        return False
