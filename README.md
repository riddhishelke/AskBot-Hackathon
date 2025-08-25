AskBot: An Intelligent AI Agent for Slack

Project Summary
AskBot is a conversational AI agent designed to streamline team communication by providing instant, intelligent answers to questions directly within Slack. This bot eliminates the need to manually search for information by bringing the power of a large language model directly into the team's workflow.

The Problem
In many teams, knowledge is fragmented across documents and individuals, leading to repetitive questions and lost productivity. AskBot addresses this by providing a single, intelligent point of contact for common inquiries.

Key Features
Conversational Interface: Interacts with users in a natural, conversational manner via Slack.

Asynchronous Processing: Provides immediate "thinking" feedback to users while the main query is processed. This user-centric design avoids frustrating wait times and demonstrates a focus on a responsive user experience.

Scalable Architecture: Built with a clean separation between the frontend (Slack bot) and the backend (LLM server), allowing for future scalability and easy maintenance.

Local LLM Integration: Powered by a local language model (Ollama) on the backend for quick, on-premise inference.

Technology Stack
Frontend: Python with the slack-bolt framework.

Backend: Python with a local Ollama server running a phi3 model.

Tunneling: ngrok for exposing the local backend server to the web.

Setup and Installation
To run this project locally, follow these steps.

1. Clone the repository:

git clone https://github.com/riddhishelke/AskBot-Hackathon.git
cd AskBot-Hackathon

2. Set up the Backend:

Install the required Python libraries:

pip install -r requirements.txt

Start the backend server:

python query_data.py

(This will run on http://127.0.0.1:8000)

3. Set up ngrok:

Download and run ngrok to expose your backend to the internet.

ngrok http 8000

Copy the public https URL from the ngrok terminal.

4. Set up the Slack Bot:

Create a .env file in the same directory as slack_app.py and add your Slack tokens:

SLACK_BOT_TOKEN="your_bot_token_here"
SLACK_APP_TOKEN="your_app_token_here"

Update the BACKEND_API_URL variable in slack_app.py with your public ngrok URL.

Run the Slack bot:

python slack_app.py

Video Demo
(https://drive.google.com/file/d/1im1iBI-HZx1lL_n9BoUwb4whuqvXu8r5/view?usp=sharing)

Contributions
This
