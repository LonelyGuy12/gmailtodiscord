def get_unread_messages(service):
    """Get a list of unread messages."""
    try:
        results = service.users().messages().list(userId='me', labelIds=['UNREAD', 'INBOX']).execute()
        messages = results.get('messages', [])
        return messages
    except Exception as error:
        print(f'An error occurred while fetching unread messages: {error}')
        return []

def get_message_content(service, msg_id):
    """Get the specifics of a message."""
    try:
        message = service.users().messages().get(userId='me', id=msg_id, format='full').execute()
        
        payload = message.get('payload', {})
        headers = payload.get('headers', [])
        
        subject = "No Subject"
        sender = "Unknown Sender"
        
        for header in headers:
            if header['name'] == 'Subject':
                subject = header['value']
            elif header['name'] == 'From':
                sender = header['value']
                
        snippet = message.get('snippet', '')
        
        return {
            'subject': subject,
            'sender': sender,
            'snippet': snippet,
            'url': f"https://mail.google.com/mail/u/0/#inbox/{msg_id}"
        }
    except Exception as error:
        print(f'An error occurred getting message {msg_id}: {error}')
        return None

def mark_as_read(service, msg_id):
    """Removes the UNREAD label from a message."""
    try:
        service.users().messages().modify(
            userId='me',
            id=msg_id,
            body={'removeLabelIds': ['UNREAD']}
        ).execute()
        print(f"Message {msg_id} marked as read.")
    except Exception as error:
        print(f'An error occurred marking message {msg_id} as read: {error}')
