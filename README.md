# Emotion Detector

Final project for the course *Developing AI Applications with Python and Flask*.

The application analyzes text with the Watson NLP library and reports the
scores for the emotions **anger**, **disgust**, **fear**, **joy** and
**sadness**, together with the **dominant emotion**. It is packaged as the
`EmotionDetection` Python package, served with Flask, covered by unit tests,
and checked with static code analysis.

## Project structure

```
EmotionDetection/
    __init__.py            # imports the emotion_detection module
    emotion_detection.py   # emotion_detector(): Watson NLP call, output
                           # formatting and HTTP 400 error handling
server.py                  # Flask web deployment and blank input handling
test_emotion_detection.py  # unit tests for the dominant emotion
templates/index.html       # web interface
static/mywebscript.js      # front-end request script
```

## Run the application

```bash
pip install flask requests
python server.py
```

Then open <http://localhost:5000>, enter a sentence such as
*"I am glad this happened"* and select **Run Sentiment Analysis**.

## Run the unit tests

```bash
python -m unittest test_emotion_detection.py
```

## Static code analysis

```bash
pylint server.py
```
