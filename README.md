# 🛡️ CyberShield — AI-Based Cyberbullying Detection System

> An intelligent real-time web application that automatically detects cyberbullying in online comments using a fine-tuned **Multilingual BERT (mBERT)** model — supporting both **English** and **Roman Urdu**.

---

## 📋 Table of Contents

- [About The Project](#about-the-project)
- [What Makes It Advanced](#what-makes-it-advanced)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [AI / ML Model](#ai--ml-model)
- [Project Structure](#project-structure)
- [API Reference](#api-reference)
- [How To Use](#how-to-use)
- [Deployment](#deployment)

---

## 📌 About The Project

Cyberbullying is one of the most serious challenges in today's digital world. With millions of comments posted every second on social media platforms, manual moderation has become impossible. **CyberShield** solves this problem using Artificial Intelligence.

CyberShield is a fully deployed web application that:
- Analyzes text comments and classifies them as **Normal** or **Cyberbullying**
- Fetches real comments from any **YouTube video** automatically
- Shows results in a beautiful **interactive dashboard** with charts and statistics
- Works with both **English** and **Roman Urdu** — making it suitable for Pakistani social media

---

## 🚀 What Makes It Advanced

| Feature | Description |
|---------|-------------|
| 🤖 **Multilingual BERT** | Used `bert-base-multilingual-cased` — a state-of-the-art Transformer model supporting 104 languages, fine-tuned specifically for cyberbullying detection |
| 🌍 **Bilingual Support** | Detects cyberbullying in both English and Roman Urdu |
| 🎥 **YouTube API Integration** | Real-time fetching of all top-level comments from any public YouTube video using YouTube Data API v3 with full pagination support |
| ⚡ **REST API Backend** | Flask-based REST API with CORS support — clean separation of frontend and backend |
| 📊 **Interactive Dashboard** | Real-time charts, threat level indicators, confidence scores and detailed comment analysis |
| ☁️ **Cloud Deployed** | Fully deployed on cloud platforms — accessible from anywhere in the world without any local setup |
| 🧠 **Transfer Learning** | Used pre-trained mBERT and fine-tuned it on a custom combined dataset — advanced ML technique |
| 📦 **Auto Model Download** | Backend automatically downloads the trained model from Google Drive on first startup |

---

## ✨ Features

- ✅ Real-time cyberbullying detection using fine-tuned mBERT
- ✅ Manual comment analysis — enter one or multiple comments
- ✅ YouTube URL analysis — paste any video link, get all comments analyzed
- ✅ Supports English and Roman Urdu text
- ✅ Interactive dashboard with doughnut chart and threat level
- ✅ Detailed comment-by-comment results table
- ✅ Filter results by All / Normal Only / Bullying Only
- ✅ Confidence percentage for each prediction
- ✅ Responsive professional dark-themed UI
- ✅ Contact form with email integration

---

## 🛠️ Tech Stack

### 🎨 Frontend
| Technology | Purpose |
|-----------|---------|
| HTML5 | Page structure and markup |
| CSS3 | Styling, animations, dark theme |
| JavaScript ES6+ | Interactivity, API calls, data handling |
| Chart.js | Doughnut chart for data visualization |
| DM Sans / DM Mono | Professional typography |

### ⚙️ Backend
| Technology | Purpose |
|-----------|---------|
| Python 3.13 | Core programming language |
| Flask | Lightweight REST API framework |
| Flask-CORS | Cross-Origin Resource Sharing |
| PyTorch | Deep learning model inference |
| HuggingFace Transformers | mBERT model loading and tokenization |
| Google API Python Client | YouTube Data API v3 integration |
| gdown | Automatic model download from Google Drive |

### 🤖 AI / Machine Learning
| Technology | Purpose |
|-----------|---------|
| Multilingual BERT (mBERT) | Core classification model |
| HuggingFace Trainer API | Model fine-tuning |
| Google Colab GPU T4 | Training environment |
| Kaggle Datasets | Training data source |

### ☁️ Deployment
| Platform | Purpose |
|---------|---------|
| Hugging Face Spaces | Backend API hosting |
| Netlify | Frontend hosting |
| Google Drive | Model file storage |
| Docker | Container for Hugging Face deployment |

---

## 🧠 AI / ML Model

### Model Details
- **Base Model:** `bert-base-multilingual-cased`
- **Task:** Binary Sequence Classification
- **Classes:** `0 = Normal` | `1 = Cyberbullying`
- **Languages:** English + Roman Urdu

### Training Details
| Parameter | Value |
|-----------|-------|
| Total Dataset | 16,188 samples |
| Train Split | 12,947 samples |
| Evaluation Split | 3,237 samples |
| Epochs | 4 |
| Training Environment | Google Colab GPU T4 |
| Evaluation Accuracy | 75.72% |
| Evaluation Precision | 76.99% |
| Evaluation Loss | 1.244 |

### Why mBERT?
- Processes text **bidirectionally** — understands full context of a sentence
- Supports **104 languages** — perfect for multilingual Pakistani social media content
- **Transfer Learning** — pre-trained on massive data, fine-tuned on our specific task
- Better than SVM, Random Forest, and LSTM for this use case

### Training Process
1. **Data Collection** — English cyberbullying dataset + Roman Urdu dataset from Kaggle
2. **Data Labeling** — 0 (Normal) / 1 (Cyberbullying)
3. **Preprocessing** — tokenization, lowercasing, special character removal
4. **Fine-tuning** — HuggingFace Trainer API on Google Colab GPU T4
5. **Evaluation** — accuracy, precision, loss metrics

---

## 📁 Project Structure

```
cybershield-backend/
│
├── app.py                  # Flask backend — REST API endpoints
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker config for Hugging Face Spaces
├── README.md               # Project documentation
│
└── cybershield_model/      # Fine-tuned mBERT model (auto-downloaded)
    ├── config.json         # Model configuration
    ├── model.safetensors   # Model weights (711MB)
    ├── tokenizer.json      # Tokenizer
    └── tokenizer_config.json

cybershield/ (Frontend)
│
├── index.html              # Home page
│
├── css/
│   └── style.css           # Global styles — dark theme
│
├── js/
│   └── main.js             # All JavaScript — API calls, dashboard, charts
│
└── pages/
    ├── manual.html         # Manual comment analysis page
    ├── link.html           # YouTube URL analysis page
    ├── dashboard.html      # Results dashboard with charts
    ├── details.html        # Comment-by-comment details table
    ├── about.html          # About the project
    └── contact.html        # Contact form
```

---

## 🔌 API Reference

### Base URL
```
https://iqranazeer-cybershield-backend.hf.space
```

### Endpoints

#### `GET /`
Health check — returns backend status.

**Response:**
```json
{
  "status": "CyberShield Backend Running!"
}
```

#### `POST /analyze`
Analyze a text comment.

**Request:**
```json
{
  "text": "You are so stupid and worthless"
}
```

**Response:**
```json
{
  "text": "You are so stupid and worthless",
  "label": "Bullying",
  "confidence": 98.76
}
```

#### `POST /analyze-url`
Fetch and analyze all comments from a YouTube video.

**Request:**
```json
{
  "url": "https://www.youtube.com/watch?v=example"
}
```

**Response:**
```json
{
  "video_id": "example",
  "total": 150,
  "bullying_count": 23,
  "normal_count": 127,
  "comments": [
    {
      "comment": "Great video!",
      "label": "Normal",
      "confidence": 99.12
    }
  ]
}
```

---

## 📖 How To Use

### Manual Comment Analysis
1. Open the website
2. Click **"Manual Analysis"**
3. Enter one or more comments (one per line)
4. Click **"Analyze"**
5. View results on Dashboard and Details page

### YouTube URL Analysis
1. Click **"Post Link Analysis"**
2. Paste any YouTube video URL
3. Click **"Fetch Comments"**
4. System automatically fetches and analyzes all comments
5. View complete results on Dashboard

---

## ☁️ Deployment

| Service | Platform |
|---------|----------|
| Frontend | Netlify |
| Backend API | Hugging Face Spaces |
| Model Storage | Google Drive — auto-downloaded on startup |
