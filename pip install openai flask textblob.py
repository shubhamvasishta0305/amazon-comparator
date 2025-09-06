pip install openai flask textblob
import openai
from flask import Flask, request, jsonify
from textblob import TextBlob

# Initialize Flask app
app = Flask(__name__)

# Set your OpenAI API key
openai.api_key = "YOUR_OPENAI_API_KEY"

# Function to analyze sentiment
def analyze_sentiment(text):
    blob = TextBlob(text)
    sentiment_score = blob.sentiment.polarity
    if sentiment_score > 0:
        return "positive"
    elif sentiment_score == 0:
        return "neutral"
    else:
        return "negative"

# Chatbot function
def chatbot_response(user_input):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "system", "content": "You are a helpful assistant."},
                      {"role": "user", "content": user_input}]
        )
        return response["choices"][0]["message"]["content"]
    except Exception as e:
        return str(e)

# API endpoint for the chatbot
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    
    # Get the chatbot's response
    bot_reply = chatbot_response(user_message)
    
    # Analyze the sentiment of the user's message
    user_sentiment = analyze_sentiment(user_message)
    
    # Create feedback based on sentiment
    sentiment_feedback = {
        "positive": "Your message has a positive tone!",
        "neutral": "Your message seems neutral.",
        "negative": "Your message has a negative tone. How can I assist you further?"
    }
    
    # Provide feedback along with the chatbot's response
    sentiment_feedback_message = sentiment_feedback.get(user_sentiment, "I'm not sure how to interpret your message tone.")
    
    return jsonify({
        "response": bot_reply,
        "sentiment_feedback": sentiment_feedback_message,
        "user_sentiment": user_sentiment
    })

# Run the app
if __name__ == "__main__":
    app.run(debug=True)