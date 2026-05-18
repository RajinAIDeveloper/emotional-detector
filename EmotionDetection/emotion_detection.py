"""Emotion detection module using HuggingFace Transformers."""

from transformers import pipeline


_classifier = None


def _get_classifier():
    global _classifier
    if _classifier is None:
        _classifier = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            top_k=None,
        )
    return _classifier


def emotion_detector(text_to_analyze):
    """Analyze text and return emotion scores with the dominant emotion.

    Args:
        text_to_analyze (str): Text entered by the user.

    Returns:
        dict: Emotion scores for anger, disgust, fear, joy, sadness,
              and the dominant emotion. Returns None for all values if
              the input is blank.
    """
    if not text_to_analyze or not text_to_analyze.strip():
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    classifier = _get_classifier()
    results = classifier(text_to_analyze)[0]

    emotion_scores = {
        "anger": 0.0,
        "disgust": 0.0,
        "fear": 0.0,
        "joy": 0.0,
        "sadness": 0.0,
    }

    for item in results:
        label = item["label"]
        score = item["score"]
        if label in emotion_scores:
            emotion_scores[label] = round(score, 6)

    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    return {
        **emotion_scores,
        "dominant_emotion": dominant_emotion,
    }
