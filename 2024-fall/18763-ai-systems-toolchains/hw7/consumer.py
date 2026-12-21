import streamlit as st
from confluent_kafka import Consumer, KafkaError
import socket

# Kafka settings
BROKER = 'localhost:9092'  # Change this to your Kafka broker address
GROUP_ID = 'analytics'
TOPIC = 'youtube_topic'  # Replace with your Kafka topic
# Icon HTML (you can use any icon you want, here we use a simple Unicode icon)
ICON_HTML = """
<span style="font-size: 1.5em; margin-right: 10px;">📩</span>
"""

def create_kafka_consumer(broker, group_id, topic):
    conf = {
        'bootstrap.servers': broker,
        'group.id': group_id,
        'auto.offset.reset': 'earliest',
        'client.id': socket.gethostname()
    }
    consumer = Consumer(conf)
    consumer.subscribe([topic])
    return consumer

def display_kafka_data():
    consumer = create_kafka_consumer(BROKER, GROUP_ID, TOPIC)
    st.write("Listening to Kafka topic:", TOPIC)
    button = st.button("Stop listening")
    likes_data = {}

    while True:
        if button:
            break
        msg = consumer.poll(timeout=1.0)
        if msg is None:
            continue
        if msg.error():
            if msg.error().code() == KafkaError._PARTITION_EOF:
                continue
            else:
                st.error(msg.error())
                break
        
        key = msg.key().decode('utf-8')
        value = int(msg.value().decode('utf-8'))
        video_id = key.split(':')[0].strip()
        if video_id not in likes_data:
            likes_data[video_id] = 0
        likes_data[video_id] += value
        
        style = ""
        if value > 0:
            style = "style='background-color:yellow;'"
        # Display message with an icon
        st.markdown(f"{ICON_HTML}<span {style}>{key} has {value} like(s)</span>", unsafe_allow_html=True)

    most_popular_video_id = max(likes_data, key=likes_data.get)
    st.write(f"The most popular video based on comment likes is: {most_popular_video_id} with {likes_data[most_popular_video_id]} likes.")
    consumer.close()

if __name__ == "__main__":
    st.title("Kafka Streamlit Consumer")
    display_kafka_data()