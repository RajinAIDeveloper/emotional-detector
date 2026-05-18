# Emotion Detector

A Flask web application that uses the Watson NLP Emotion Detection API to analyze text and return emotion scores plus the dominant emotion.

## Project structure

```text
emotion-detector/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── static/
│   └── mywebscript.js
├── templates/
│   └── index.html
├── tests/
│   └── test_emotion_detection.py
├── server.py
├── requirements.txt
└── README.md
```

### Setup

```text
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Run Locally

```text
python3 server.py
```

##### Test Package Imports

python3
>>> from EmotionDetection import emotion_detector
>>> emotion_detector("I love this new technology.")

###### Run Unit Tests

python3 -m unittest discover tests

###### Run Static Code Analysis

pylint server.py
pylint EmotionDetection/emotion_detection.py
