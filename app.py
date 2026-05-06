from pathlib import Path
from flask import Flask, request, jsonify
from flask_cors import CORS
from transformers import AutoTokenizer, BertForSequenceClassification
import torch
from googleapiclient.discovery import build
import re
import os
import gdown

app = Flask(__name__)
CORS(app)

YOUTUBE_API_KEY = "AIzaSyD1DXf06bp3QNfAYpb1KRHz27V0VfQHsxM"

# Google Drive folder ID
DRIVE_FOLDER_ID = "1QowCBygfWWFdwInth7g2HPgnGhk3Y80J"
MODEL_PATH = Path("cybershield_model")

def download_model():
    if not MODEL_PATH.exists() or not any(MODEL_PATH.iterdir()):
        print("Downloading model from Google Drive...")
        MODEL_PATH.mkdir(exist_ok=True)
        url = f"https://drive.google.com/drive/folders/{DRIVE_FOLDER_ID}"
        gdown.download_folder(url, output=str(MODEL_PATH), quiet=False, use_cookies=False)
        print("Model downloaded!")
    else:
        print("Model already exists, skipping download.")

download_model()

print("Loading model...")
tokenizer = AutoTokenizer.from_pretrained(str(MODEL_PATH))
model = BertForSequenceClassification.from_pretrained(str(MODEL_PATH), ignore_mismatched_sizes=True)
model.eval()
print("Model loaded!")

LABELS = {0: "Normal", 1: "Bullying"}

def predict(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True,
                       padding=True, max_length=128)
    with torch.no_grad():
        outputs = model(**inputs)
    probs = torch.softmax(outputs.logits, dim=1)[0]
    pred = torch.argmax(probs).item()
    confidence = round(probs[pred].item() * 100, 2)
    label = LABELS[pred]
    print(f"Text: {text[:50]} | Label: {label} | Conf: {confidence}")
    return label, confidence

def get_video_id(url):
    match = re.search(r"(?:v=|youtu\.be/)([a-zA-Z0-9_-]{11})", url)
    return match.group(1) if match else None

@app.route("/analyze", methods=["POST"])
def analyze_text():
    data = request.json
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "No text provided"}), 400
    label, confidence = predict(text)
    return jsonify({"text": text, "label": label, "confidence": confidence})

@app.route("/analyze-url", methods=["POST"])
def analyze_url():
    data = request.json
    url = data.get("url", "").strip()
    video_id = get_video_id(url)
    if not video_id:
        return jsonify({"error": "Invalid YouTube URL"}), 400

    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

    all_comments = []
    next_page_token = None

    while True:
        response = youtube.commentThreads().list(
            part="snippet",
            videoId=video_id,
            maxResults=100,
            pageToken=next_page_token,
            textFormat="plainText"
        ).execute()

        for item in response.get("items", []):
            comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
            all_comments.append(comment)

        next_page_token = response.get("nextPageToken")
        if not next_page_token:
            break

    print(f"Total comments fetched: {len(all_comments)}")

    results = []
    for comment in all_comments:
        label, confidence = predict(comment)
        results.append({"comment": comment, "label": label, "confidence": confidence})

    bullying = [r for r in results if r["label"] == "Bullying"]
    return jsonify({
        "video_id": video_id,
        "total": len(results),
        "bullying_count": len(bullying),
        "normal_count": len(results) - len(bullying),
        "comments": results
    })

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "CyberShield Backend Running!"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
