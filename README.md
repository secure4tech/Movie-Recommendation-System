# 🎬 AI-Powered Movie Recommendation System

A professional **Machine Learning-based Movie Recommendation System** developed using **Python, Flask, Scikit-learn, HTML, CSS, and JavaScript**. The application recommends movies based on content similarity by analyzing movie metadata such as genres, keywords, overview, cast, and director. The project features a modern **Netflix-inspired user interface** with a responsive design and an intelligent recommendation engine.

---

# 📌 Project Overview

The AI-Powered Movie Recommendation System is designed to help users discover movies similar to their favorite titles. Unlike traditional recommendation systems that depend on user ratings, this project implements a **Content-Based Filtering** approach. The recommendation engine compares movie characteristics and returns the most relevant results based on textual similarity.

The project demonstrates the practical integration of **Machine Learning** with **Web Development**, making it suitable for academic projects, portfolios, and real-world applications.

---

# 🚀 Features

* 🎯 AI-Based Movie Recommendation
* 🎬 Content-Based Filtering Algorithm
* 📊 TF-IDF Vectorization
* 🔍 Cosine Similarity Matching
* ⭐ Weighted Movie Ranking
* 🌐 Flask Backend
* 💻 Netflix-Style Responsive User Interface
* 🎨 Modern Glassmorphism Design
* ⚡ Fast Recommendation Generation
* 📱 Mobile-Friendly Layout
* 🛠 Modular Project Structure

---

# 🛠 Technologies Used

## Backend

* Python 3.x
* Flask

## Machine Learning

* Scikit-learn
* TF-IDF Vectorizer
* Cosine Similarity

## Data Processing

* Pandas
* NumPy
* AST (Abstract Syntax Tree)

## Frontend

* HTML5
* CSS3
* JavaScript

## Dataset

* TMDB 5000 Movies Dataset
* TMDB 5000 Credits Dataset

---

# 🧠 Machine Learning Workflow

The recommendation engine follows the workflow below:

1. Load TMDB Movies and Credits datasets.
2. Merge datasets using the movie title.
3. Extract important features:

   * Overview
   * Genres
   * Keywords
   * Cast
   * Director
4. Combine all extracted features into a single **Tags** column.
5. Convert textual data into numerical vectors using **TF-IDF Vectorization**.
6. Calculate similarity scores using **Cosine Similarity**.
7. Rank movies using a **Weighted Rating Formula**.
8. Display the top recommended movies through the Flask web application.

---

# 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── requirements.txt
│
├── datasets/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md
```

---

# ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/movie-recommendation-system.git
```

### 2. Navigate to the Project Folder

```bash
cd movie-recommendation-system
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

```
http://127.0.0.1:5000
```

---

# 📊 Dataset Information

## TMDB 5000 Movies

Contains:

* Movie Title
* Overview
* Genres
* Keywords
* Vote Average
* Vote Count
* Runtime
* Release Date

## TMDB 5000 Credits

Contains:

* Movie ID
* Cast
* Crew
* Director Information

---

# 🔍 Recommendation Algorithm

The recommendation engine uses **Content-Based Filtering**.

### Step 1

User enters a movie title.

↓

### Step 2

Movie metadata is retrieved.

↓

### Step 3

Features are combined into a single text representation.

↓

### Step 4

TF-IDF converts text into numerical vectors.

↓

### Step 5

Cosine Similarity calculates similarity scores.

↓

### Step 6

Movies are ranked using the weighted rating formula.

↓

### Step 7

Top recommended movies are displayed.

---

# 📈 Machine Learning Components

| Component           | Purpose                |
| ------------------- | ---------------------- |
| Pandas              | Data Processing        |
| NumPy               | Numerical Operations   |
| AST                 | JSON Parsing           |
| Feature Engineering | Tag Generation         |
| TF-IDF Vectorizer   | Text Vectorization     |
| Cosine Similarity   | Similarity Calculation |
| Weighted Rating     | Movie Ranking          |
| Flask               | Backend Framework      |

---

# 💻 User Interface

The application provides a modern Netflix-inspired interface with:

* Dark Theme
* Responsive Layout
* Animated Search Bar
* Glassmorphism Cards
* Hover Effects
* Recommendation Cards
* Smooth Animations
* Mobile Optimization

---

# 🔮 Future Enhancements

* TMDB API Integration
* Movie Posters
* Movie Trailers
* User Authentication
* Personalized Recommendations
* Collaborative Filtering
* Hybrid Recommendation System
* Deep Learning Models
* Watchlist Functionality
* Cloud Deployment

---

# 👨‍💻 Developer

**Project:** AI-Powered Movie Recommendation System

**Technologies:** Python, Flask, Scikit-learn, HTML, CSS, JavaScript

**Machine Learning Technique:** Content-Based Filtering

---

# 📄 License

This project is developed for educational, research, and portfolio purposes. It may be modified and extended for personal or commercial learning with appropriate attribution.

---

## ⭐ If you find this project useful, consider giving it a star on GitHub and contributing to future improvements.
