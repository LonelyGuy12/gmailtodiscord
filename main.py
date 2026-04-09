import time
from googleapiclient.discovery import build

from config import POLL_INTERVAL_SECONDS
from auth import authenticate_gmail
from gmail import get_unread_messages, get_message_content, mark_as_read
from discord import send_to_discord, send_youtube_like_to_discord
from youtube import get_latest_liked_video

def main():
    print("Authenticating with Google...")
    creds = authenticate_gmail()
    try:
        gmail_service = build('gmail', 'v1', credentials=creds)
        youtube_service = build('youtube', 'v3', credentials=creds)
    except Exception as e:
        print(f"Failed to build Google services: {e}")
        return

    print("Authentication successful. Establishing baseline for YouTube likes...")
    
    # Establish baseline so we don't spam Discord immediately with their already liked videos
    baseline_video = get_latest_liked_video(youtube_service)
    last_liked_video_id = baseline_video['id'] if baseline_video else None
    
    if last_liked_video_id:
        print(f"Baseline established. Last liked video: {baseline_video['title']}")
    
    print("Starting to poll for unread emails and new YouTube likes...")
    
    while True:
        # --- Check Gmail ---
        unread_msgs = get_unread_messages(gmail_service)
        if unread_msgs:
            print(f"Found {len(unread_msgs)} unread messages.")
            for msg in unread_msgs:
                msg_id = msg['id']
                email_data = get_message_content(gmail_service, msg_id)
                
                if email_data:
                    print(f"Processing message: {email_data['subject']}")
                    # Stream to Discord
                    if send_to_discord(email_data):
                        # Mark as read only if successfully sent to discord
                        mark_as_read(gmail_service, msg_id)
        
        # --- Check YouTube ---
        latest_video = get_latest_liked_video(youtube_service)
        if latest_video and latest_video['id'] != last_liked_video_id:
            print(f"Found new liked video: {latest_video['title']}")
            if send_youtube_like_to_discord(latest_video):
                # Update baseline so we only notify once
                last_liked_video_id = latest_video['id']
            
        time.sleep(POLL_INTERVAL_SECONDS)

if __name__ == '__main__':
    main()
