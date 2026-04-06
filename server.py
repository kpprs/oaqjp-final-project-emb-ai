"""Flask server to detect emotions in text input."""

from flask import Flask, request, jsonify
from emotion_detection import emotion_detector  # Adjust import as needed

app = Flask(__name__)


@app.route('/emotionDetector', methods=['POST'])
def emotion_detector_route():
    """
    Handle POST requests to analyze emotions in text.

    Expects JSON with 'text' key.
    Returns formatted string or error message.
    """
    data = request.get_json(force=True)
    text = data.get('text', '').strip()

    if not text:
        emotions = {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }
        return jsonify(emotions), 400

    emotions = emotion_detector(text)

    if emotions.get('dominant_emotion') is None:
        return "Invalid text! Please try again!", 400

    response_text = (
        f"For the given statement, the system response is "
        f"'anger': {emotions['anger']}, "
        f"'disgust': {emotions['disgust']}, "
        f"'fear': {emotions['fear']}, "
        f"'joy': {emotions['joy']} and "
        f"'sadness': {emotions['sadness']}. "
        f"The dominant emotion is {emotions['dominant_emotion']}."
    )
    return response_text


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    