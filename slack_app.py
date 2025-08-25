# slack_app.py
import os
import requests
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv

# Load tokens from the .env file
load_dotenv()
SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN")
SLACK_APP_TOKEN = os.environ.get("SLACK_APP_TOKEN")

# This is the address of YOUR backend API server
BACKEND_API_URL = "http://127.0.0.1:8000"

# Initialize the Slack app
app = App(token=SLACK_BOT_TOKEN)

# Listen for messages that mention the bot
@app.event("app_mention")
def handle_mentions(body, say):
    # Extract the user's question from the message
    question = body["event"]["text"]
    
    say("Hello! I'm thinking about your question...")
    
    # Call the new streaming endpoint
    try:
        response = requests.post(f"{BACKEND_API_URL}/query-stream", json={"question": question}, stream=True)
        response.raise_for_status()

        # Build the streamed answer word by word
        streamed_answer = ""
        for chunk in response.iter_content(chunk_size=None):
            streamed_answer += chunk.decode('utf-8')
            # You can send updates to Slack here for a real-time feel,
            # but for simplicity, we'll just wait for the full answer.
        
        say(f"I've got your answer:\n\n> {streamed_answer}")

    except requests.exceptions.RequestException as e:
        say(f"Error connecting to the backend. Please make sure the server is running. Error: {e}")

if __name__ == "__main__":
    SocketModeHandler(app, SLACK_APP_TOKEN).start()
