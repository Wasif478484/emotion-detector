"""Emotion detection using the Watson NLP library."""
import json

import requests


def emotion_detector(text_to_analyze):
    """Detect the emotions in a piece of text with the Watson NLP library.

    Returns a dictionary with the scores for anger, disgust, fear, joy and
    sadness, plus the dominant emotion. Every value is None when the input is
    blank or invalid (HTTP status code 400).
    """
    url = ("https://sn-watson-emotion.labs.skills.network/"
           "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict")
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    payload = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, json=payload, headers=headers, timeout=10)

    if response.status_code == 400:
        return {"anger": None, "disgust": None, "fear": None,
                "joy": None, "sadness": None, "dominant_emotion": None}

    emotions = json.loads(response.text)["emotionPredictions"][0]["emotion"]
    result = {name: emotions[name]
              for name in ("anger", "disgust", "fear", "joy", "sadness")}
    result["dominant_emotion"] = max(result, key=result.get)
    return result
