---
# Azure OpenAI Vibe Chatbot
---

This Hugging Face Space hosts a simple Flask API for an Azure OpenAI-powered 'vibe-focused' travel assistant chatbot.

### How to use the API:

Send a POST request to the `/chat` endpoint with a JSON body containing a `message` field.

**Example using `curl`:**

```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"message": "suggest places for a relaxing beach vacation"}' \
  https://[YOUR_SPACE_URL]/chat
```

**Example Response:**

```json
{
  "response": "Here are some vibe-focused suggestions..."
}
```

### Environment Variables

This application requires the following environment variable to be set in your Hugging Face Space:

- `AZURE_OPENAI_API_KEY`: Your Azure OpenAI API key.

### Application Structure

- `app.py`: Contains the Flask application and the Azure OpenAI chatbot logic.
- `requirements.txt`: Lists the Python dependencies (`openai`, `flask`, `flask-cors`, `gunicorn`).
- `README.md`: This file, providing instructions and configuration details.
