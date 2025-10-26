# AI-Powered Chatbot for CodeAlpha

> A full-stack, retrieval-based AI chatbot built with Python, TensorFlow, and Flask. This project, created for the CodeAlpha internship, uses a deep learning model to understand user intent and provide instant, relevant responses for a commercial website.

![Chatbot Demo Screenshot](https://i.imgur.com/your-demo-image-url.png)
*(Optional: Replace this with a link to a screenshot of your chatbot working, like the ones you sent me.)*

---

## 📋 Table of Contents
- [About The Project](#about-the-project)
- [Key Features](#-key-features)
- [How It Works](#-how-it-works)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [How to Optimize](#-how-to-optimize)

---

## ℹ️ About The Project

This project is a fully functional AI-powered chatbot designed as part of the **CodeAlpha Cloud Computing Internship (Task 2)**. The goal was to build and integrate an intelligent chatbot onto a website to handle user queries.

The chatbot uses a retrieval-based model. It's powered by a Keras/TensorFlow neural network trained on a custom-defined `intents.json` file. This "brain" is served via a Flask API, which connects to a simple HTML/CSS/JavaScript frontend to create a seamless user chat experience.

---

## ✨ Key Features

- **AI-Powered Intent Recognition**: Uses a deep learning model to understand the *meaning* behind a user's message.
- **Dynamic & Relevant Responses**: Provides accurate answers based on predefined patterns, not just keyword matching.
- **Full-Stack Application**: A complete system with a Python/Flask backend and an HTML/CSS/JS frontend.
- **Data-Driven**: The bot's knowledge is entirely controlled by a simple `intents.json` file, making it easy to update and customize.
- **Scalable & Easy to Optimize**: New knowledge can be added just by updating the JSON file and re-training the model.

---

## 🧠 How It Works

This chatbot is **retrieval-based**, meaning it doesn't generate new text. Instead, it "retrieves" the best response from a list.

1.  **Training (`train_model.py`)**:
    * The script reads all the `patterns` and `tags` from `intents.json`.
    * It uses **NLTK** to tokenize and lemmatize (stem) the words.
    * It converts these words into a "bag of words" (a numerical vector) to feed into a neural network.
    * A **TensorFlow/Keras Sequential model** (a deep learning neural network) is built and trained on these vectors.
    * The trained model is saved as `chatbot_model.h5`, and the vocabulary is saved as `data.pkl`.

2.  **Inference / Chatting (`app.py`)**:
    * The Flask server loads the `chatbot_model.h5` and `data.pkl` files.
    * When a user sends a message (e.g., "how are you"), the server cleans the text using the same NLTK process.
    * It feeds the text to the trained model, which predicts the most likely `tag` (e.g., "wellbeing") with a probability.
    * The server then looks up that `tag` in `intents.json` and selects a random response from the corresponding list.
    * This response is sent back to the frontend as a JSON object.

---

## 🛠️ Technology Stack

- **Backend (AI & API)**:
  - **Python 3**
  - **TensorFlow (Keras)**: For building and training the neural network.
  - **NLTK (Natural Language Toolkit)**: For text preprocessing (tokenizing, lemmatizing).
  - **Flask**: To create the RESTful API that serves the model.
  - **Flask-CORS**: To handle cross-origin requests from the frontend.
  - **Numpy**: For numerical operations.

- **Frontend (Chat Interface)**:
  - **HTML5**: For the chat window structure.
  - **CSS3**: For all styling of the chat bubbles and interface.
  - **JavaScript (ES6+)**: For capturing user input, calling the API (`fetch`), and displaying responses.

- **Training Environment**:
  - **Google Colab**: Used to train the neural network on a free GPU, bypassing local dependency issues.

---

## 📁 Project Structure

```
/CodeAlpha_Chatbot/
|
|-- venv/               # Virtual environment (ignored)
|-- __pycache__/        # Python cache (ignored)
|
|-- chatbot_model.h5    # The trained Keras AI model
|-- data.pkl            # The pickled vocabulary file
|-- intents.json        # The chatbot's knowledge base (patterns & responses)
|
|-- app.py              # The Flask API server (backend)
|-- train_model.py      # The script to train the model
|
|-- index.html          # The chat window (frontend)
|-- style.css           # Chat styling (frontend)
|-- app.js              # Logic for the frontend (API calls)
|
|-- .gitignore          # Tells Git what to ignore
|-- README.md           # This file
|-- requirements.txt    # List of Python dependencies
```

---

## 🚀 Getting Started

Follow these steps to get a local copy up and running.

### Prerequisites
- Python 3.8 or newer
- `pip` (Python package installer)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/CodeAlpha_Chatbot.git](https://github.com/your-username/CodeAlpha_Chatbot.git)
    cd CodeAlpha_Chatbot
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate
    
    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: `requirements.txt` should contain `tensorflow`, `nltk`, `flask`, `flask-cors`, `numpy`)*

4.  **Download NLTK Data:**
    Run `python` in your terminal to open a Python shell, then enter:
    ```python
    import nltk
    nltk.download('punkt')
    nltk.download('wordnet')
    nltk.download('punkt_tab')
    exit()
    ```

---

## 👟 Usage

The project runs in two parts: the backend server and the frontend interface.

### 1. Train the Model (If `chatbot_model.h5` is not provided)
If you want to train the model from scratch or after editing `intents.json`:
- **Recommended:** Upload `train_model.py` and `intents.json` to **Google Colab**.
- Run the notebook.
- Download the resulting `chatbot_model.h5` and `data.pkl` files into your project folder.

### 2. Run the Backend API Server
In your terminal (with `venv` active), run the Flask app:
```bash
python app.py
```
Your server will start and be listening on `http://127.0.0.1:5000`.

### 3. Launch the Frontend
Simply **double-click the `index.html` file** in your project folder. It will open in your default web browser, and you can start chatting!

---

## 📈 How to Optimize

The bot's intelligence is 100% dependent on the `intents.json` file.
If the bot gives a wrong answer:

1.  Identify the `tag` it *incorrectly* predicted.
2.  Identify the `tag` it *should* have predicted.
3.  Add the user's phrase (e.g., "how are you") to the `patterns` list of the *correct* tag (e.g., "wellbeing").
4.  Re-train the model (see Usage, Step 1).
5.  Replace the old `.h5` and `.pkl` files and restart the server.

This iterative process of testing and re-training is how modern chatbots are improved.

## Contact

For questions or suggestions, open an issue or contact [prashantk4747@gmail.com]
