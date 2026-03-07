# 📚 Book Recommender System

A machine learning-powered book recommendation system that suggests titles similar to a user-selected book. Built using collaborative filtering and cosine similarity, the system identifies books with matching user rating patterns and serves them through an interactive Flask web application.

For Demo, click on this link: https://web-production-1c723.up.railway.app/
---

## 🚀 Features

- 📖 Book recommendations based on a selected title
- 🤖 Collaborative filtering recommendation engine
- 📊 Popular books ranking by ratings and vote count
- 🧠 Cosine similarity for book-to-book comparison
- 🌐 Clean, interactive web interface built with Flask
- ☁️ Cloud-deployable (Railway)

---

## 🛠️ Tech Stack

| Layer | Tools |
|---|---|
| Language | Python |
| ML & Data | Pandas, NumPy, Scikit-learn |
| Backend | Flask |
| Frontend | HTML, CSS, Bootstrap |
| Model Storage | Joblib |
| Deployment | Railway |

---

## 📂 Dataset

Built on the [Book Recommendation Dataset](https://www.kaggle.com/datasets/arashnic/book-recommendation-dataset), comprising three files:

| File | Description |
|---|---|
| `Books.csv` | Book metadata — title, author, cover image URL |
| `Ratings.csv` | User-to-book ratings |
| `Users.csv` | User demographic information |

---

## ⚙️ How It Works

**1. Data Preprocessing**
Merges book and rating datasets, then filters out users and books with insufficient rating data.

**2. Popularity Ranking**
Top books are surfaced based on total number of ratings and average rating score.

**3. Pivot Table**
A user-book matrix is constructed with books as rows, users as columns, and ratings as values.

**4. Similarity Computation**
Cosine similarity is computed across book vectors:

$$Similarity = cosine\_similarity(book\_vectors)$$

**5. Recommendation Generation**
Given a selected book, the system retrieves the most similar titles, ranks them by score, and returns the top results.

---

## 🖥️ Application Pages

**Homepage** — Displays the Top 50 popular books ranked by ratings and votes.

**Recommendation Page** — Enter any book title to receive similar book suggestions, each showing the cover image, author, and rating.

---

## 📁 Project Structure

```
Book-Recommender/
│
├── templates/
│   ├── index.html
│   └── recommend.html
│
├── app.py
├── Book_Recommender.ipynb
│
├── book.joblib
├── popular.joblib
├── pt.joblib
├── recommend.joblib
├── similarity_score.joblib
│
├── Books.csv
├── Ratings.csv
├── Users.csv
│
├── requirements.txt
└── README.md
```

---

## ▶️ Running Locally

**1. Clone the repository**
```bash
git clone https://github.com/waqas-404/Book-Recommender.git
cd Book-Recommender
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / Mac
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Start the application**
```bash
python app.py
```

Visit `http://127.0.0.1:5000` in your browser.

---

## ☁️ Deploying on Railway

1. Push the project to GitHub
2. Go to [Railway](https://railway.app) and create a new project
3. Select **Deploy from GitHub Repository** and choose your repo
4. Railway will auto-install dependencies and deploy the app

> Ensure Flask is configured to run with `app.run(host="0.0.0.0", port=5000)`

---

## 🧠 Model Files

| File | Purpose |
|---|---|
| `pt.joblib` | User-book pivot table |
| `similarity_score.joblib` | Cosine similarity matrix |
| `popular.joblib` | Popular books dataset |
| `recommend.joblib` | Recommendation dataset |
| `book.joblib` | Processed book metadata |

Pre-built model files allow the app to load instantly without retraining.

---

## 📈 Potential Improvements

- Personalized recommendations based on user profiles
- Hybrid collaborative + content-based filtering
- Search autocomplete
- React / Tailwind CSS frontend
- Docker deployment
- Real-time book API integration

---

## 👨‍💻 Author

**Waqas** — AI / Machine Learning Engineer building intelligent applications with ML, Generative AI, and Agentic AI systems.

[![GitHub](https://img.shields.io/badge/GitHub-waqas--404-181717?style=flat&logo=github)](https://github.com/waqas-404)

---

⭐ If you found this project useful, consider giving it a star on [GitHub](https://github.com/waqas-404/Book-Recommender)!
