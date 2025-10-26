from flask import Flask, request, jsonify
from flask_cors import CORS  # Import CORS
import nltk
from nltk.stem import WordNetLemmatizer
import pickle
import numpy as np
from tensorflow.keras.models import load_model
import json
import random

# Initialize Flask app and CORS
app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load the trained model and data files
lemmatizer = WordNetLemmatizer()
model = load_model('chatbot_model.h5')
intents = json.loads(open('intents.json').read())
words = pickle.load(open('data.pkl', 'rb'))['words']
classes = pickle.load(open('data.pkl', 'rb'))['classes']

def clean_up_sentence(sentence):
    """Tokenize and lemmatize the sentence."""
    sentence_words = nltk.word_tokenize(sentence)
    sentence_words = [lemmatizer.lemmatize(word.lower()) for word in sentence_words]
    return sentence_words

def bow(sentence, words):
    """Create a bag of words for the sentence."""
    sentence_words = clean_up_sentence(sentence)
    bag = [0] * len(words)
    for s in sentence_words:
        for i, w in enumerate(words):
            if w == s:
                bag[i] = 1
    return np.array(bag)

def predict_class(sentence, model):
    """Predict the intent of the sentence."""
    p = bow(sentence, words)
    res = model.predict(np.array([p]))[0]
    ERROR_THRESHOLD = 0.25
    results = [[i, r] for i, r in enumerate(res) if r > ERROR_THRESHOLD]
    
    # Sort by strength of probability
    results.sort(key=lambda x: x[1], reverse=True)
    return_list = []
    for r in results:
        return_list.append({"intent": classes[r[0]], "probability": str(r[1])})
    
    # If no intent is found above threshold, return fallback
    if not return_list:
        return_list.append({"intent": "fallback", "probability": "1.0"})
        
    return return_list

def get_response(ints, intents_json):
    """Get a random response for the predicted intent."""
    tag = ints[0]['intent']
    list_of_intents = intents_json['intents']
    for i in list_of_intents:
        if i['tag'] == tag:
            result = random.choice(i['responses'])
            break
    return result

# Define the chatbot API endpoint
@app.route('/chat', methods=['POST'])
def chat():
    msg = request.json.get('message')
    if not msg:
        return jsonify({"error": "No message provided"}), 400
    
    ints = predict_class(msg, model)
    res = get_response(ints, intents)
    return jsonify({"response": res})

# Run the Flask app
if __name__ == "__main__":
    app.run(debug=True, port=5000)