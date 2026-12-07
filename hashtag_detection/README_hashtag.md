# Hashtag Detection

Real-time trending hashtag tracker over a rolling 60-minute window in Python.

## Features
- Extracts and normalizes `#hashtags` from incoming posts with timestamps.
- Maintains live hashtag counts within the last 60 minutes.
- Evicts expired posts outside the 60-minute window.
- Displays the top 5 trending hashtags as new posts arrive.

## Run
```bash
python hashtag_detection.py
