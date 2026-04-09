def get_latest_liked_video(service):
    """Get the most recently liked video."""
    try:
        request = service.videos().list(
            part="snippet",
            myRating="like",
            maxResults=1
        )
        response = request.execute()
        
        items = response.get('items', [])
        if not items:
            return None
            
        video = items[0]
        video_id = video['id']
        snippet = video['snippet']
        
        return {
            'id': video_id,
            'title': snippet.get('title', 'Unknown Title'),
            'channelTitle': snippet.get('channelTitle', 'Unknown Channel'),
            'url': f"https://www.youtube.com/watch?v={video_id}"
        }
    except Exception as error:
        print(f"An error occurred fetching liked videos: {error}")
        return None
