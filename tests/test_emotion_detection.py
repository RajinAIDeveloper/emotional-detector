"""Unit tests for the EmotionDetection package."""

import unittest

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Tests for emotion_detector."""

    def test_joy(self):
        """Test dominant emotion joy."""
        result = emotion_detector("I am glad this happened.")
        self.assertEqual(result["dominant_emotion"], "joy")

    def test_anger(self):
        """Test dominant emotion anger."""
        result = emotion_detector("I am really mad about this.")
        self.assertEqual(result["dominant_emotion"], "anger")

    def test_disgust(self):
        """Test dominant emotion disgust."""
        result = emotion_detector("I feel disgusted just hearing about that.")
        self.assertEqual(result["dominant_emotion"], "disgust")

    def test_sadness(self):
        """Test dominant emotion sadness."""
        result = emotion_detector("I am so sad about this situation.")
        self.assertEqual(result["dominant_emotion"], "sadness")

    def test_fear(self):
        """Test dominant emotion fear."""
        result = emotion_detector("I am afraid that something bad will happen.")
        self.assertEqual(result["dominant_emotion"], "fear")


if __name__ == "__main__":
    unittest.main()