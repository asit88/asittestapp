import os
from openai import AzureOpenAI
from flask import Flask, request, jsonify
from flask_cors import CORS

# 1. Setup Azure Credentials
# Retrieve API key from environment variable for secure deployment
client = AzureOpenAI(
    api_key = os.getenv("AZURE_OPENAI_API_KEY"),
    api_version = "2024-12-01-preview",
    azure_endpoint = "https://asitazureopenai.openai.azure.com/"
)

# 2. Define the Chat Logic
def azure_vibe_chat(message, history):
    system_content = "You are a vibe-focused travel assistant. Suggest unique spots based on feelings and energy. Provide a comprehensive, concise, bullet-pointed recommendation or itinerary. Limit to max 3 Instagram suggestions based on top reviews. If budget, duration, or travel type are not yet known, do not ask for them. Only if user mentions it in chat consider those things. Also, do not get stuck in a loop where you keep asking questions."

    response = client.chat.completions.create(
        model="gpt-5-mini", # This must match your Azure Deployment Name
        messages=[
            {"role": "system", "content": system_content},
            {"role": "user", "content": message}
        ]
    )
    bot_response_text = response.choices[0].message.content

    return bot_response_text

# 3. Flask Application Setup
app = Flask(__name__)
CORS(app) # Enable CORS for all routes

@app.route('/chat', methods=['POST'])
def chat_api():
    data = request.get_json()
    user_message = data.get('message')

    if not user_message:
        return jsonify({'error': 'No message provided'}), 400

    bot_response = azure_vibe_chat(user_message, [])

    return jsonify({'response': bot_response})

if __name__ == '__main__':
    # This block is typically for local development, Gunicorn will handle this in production
    # For Hugging Face Spaces, Gunicorn will look for 'app' in this file.
    print("app.py created and ready for deployment to Hugging Face Spaces.")
