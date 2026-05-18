# Emotion Detector

A Flask web application that uses the Watson NLP Emotion Detection API to analyze text and return emotion scores (anger, disgust, fear, joy, sadness) plus the dominant emotion.

## Architecture

- **EmotionDetection/** — Python package with the core `emotion_detector()` function that calls Watson NLP
- **server.py** — Flask server with `/` (UI) and `/emotionDetector` (API) routes
- **static/** — Frontend JavaScript that calls the API and displays results
- **templates/** — HTML template served by Flask
- **tests/** — Unit tests covering all five emotions

## How it works

1. User enters text in the browser
2. JavaScript sends a GET request to `/emotionDetector?textToAnalyze=...`
3. Flask calls `emotion_detector()` which hits the Watson NLP EmotionPredict endpoint
4. Watson returns emotion scores; the module picks the dominant emotion
5. Results are returned as a formatted string displayed on the page
