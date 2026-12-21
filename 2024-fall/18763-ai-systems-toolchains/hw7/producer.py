import socket
from confluent_kafka import Producer, KafkaError
import os
import time
from googleapiclient.discovery import build
import json

# Kafka settings
BROKER = 'localhost:9092'  # Change this to your Kafka broker address
TOPIC = 'youtube_topic'  # Replace with your Kafka topic
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "YOUR_GCP_SERVICE_ACCOUNT.json"
youtube = build('youtube', 'v3')

def get_video_title(video_id):
    try:
        request = youtube.videos().list(
            part='snippet',
            id=video_id
        )
        response = request.execute()
        return response['items'][0]['snippet']['title']
    except Exception as e:
        print(f"Error fetching video title for video ID {video_id}: {e}")
        return None

def get_comments(video_id):
    comments = []
    try:
        request = youtube.commentThreads().list(
            part='snippet',
            videoId=video_id,
            textFormat='plainText',
            maxResults=100  # Adjust as needed
        )
        while request:
            response = request.execute()
            for item in response['items']:
                comment = item['snippet']['topLevelComment']['snippet']
                comment_data = {
                    'author': comment['authorDisplayName'],
                    'text': comment['textDisplay'],
                    'like_count': comment['likeCount'],
                    'published_at': comment['publishedAt'],
                    'video_id': video_id
                }
                comments.append(comment_data)
            request = youtube.commentThreads().list_next(request, response)
    except Exception as e:
        print(f"Error fetching comments for video ID {video_id}: {e}")
    
    return comments

def create_kafka_producer(broker):
    conf = {
        'bootstrap.servers': broker,
        'client.id': socket.gethostname()
    }
    producer = Producer(conf)
    return producer

def aggregate_likes(comments):
    like_count = {}
    for comment in comments:
        video_id = comment['video_id']
        if video_id not in like_count:
            like_count[video_id] = 0
        like_count[video_id] += comment['like_count']
    return like_count

def stream_youtube_comments(video_ids):
    seen_comments = set()
    producer = create_kafka_producer(BROKER)
    all_comments = []

    for video_id in video_ids:
        comments = get_comments(video_id)
        if not comments:
            print(f"No comments found or unable to fetch comments for video ID {video_id}. Skipping.")
            continue
        
        for comment in comments:
            comment_id = comment['published_at'] + comment['author']
            if comment_id not in seen_comments:
                seen_comments.add(comment_id)
                all_comments.append(comment)
                # Send comment to Kafka
                key_str = str(comment['author']) + ": " + str(comment['text'])
                producer.produce(TOPIC, key=key_str, value=str(comment['like_count']))
                producer.flush()
        time.sleep(30)  # Poll for new comments every 30 seconds

    return aggregate_likes(all_comments)

if __name__ == "__main__":
    video_ids = input("Enter up to 5 YouTube video IDs separated by commas: ").split(',')
    video_ids = [vid.strip() for vid in video_ids][:5]  # Limit to 5 IDs
    
    # Validate video IDs before processing
    valid_video_ids = [vid for vid in video_ids if get_video_title(vid)]
    
    if not valid_video_ids:
        print("No valid video IDs provided. Exiting.")
    else:
        like_count = stream_youtube_comments(valid_video_ids)
        most_popular_video_id = max(like_count, key=like_count.get)
        most_popular_video_title = get_video_title(most_popular_video_id)
        print(f"The most popular video based on comment likes is: {most_popular_video_title} with {like_count[most_popular_video_id]} likes.")
