# book-recommender-system
# 📚 Book Recommender System

A Flask-based Book Recommender System that suggests books to users based on similarity scores generated using collaborative filtering techniques.

## 🚀 Features

- Display Top 50 Popular Books
- Book Recommendation System
- Clean and Responsive UI
- Book Cover Images
- Author Information
- Average Ratings and Vote Counts
- Flask Web Application

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Pickle
- HTML
- Bootstrap

## 📂 Project Structure

```
BOOK-REC/
│
├── app.py
├── books.pkl
├── popular.pkl
├── pt.pkl
├── similarity_scores.pkl
│
├── templates/
│   ├── index.html
│   └── recommend.html
│
└── README.md
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/swati24624/book-recommender-system.git
cd book-recommender-system
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install flask pandas numpy
```

### 5. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🎯 How It Works

1. User enters a book name.
2. The system finds the selected book in the pivot table.
3. Similarity scores are used to identify related books.
4. Top recommended books are displayed with:
   - Book Cover
   - Title
   - Author

## 📸 Screenshots

### Home Page
(Add screenshot here)

### Recommendation Page
(Add screenshot here)

## 📊 Dataset

This project uses the Book-Crossing Dataset containing:

- Books
- Users
- Ratings

The recommendation engine is built using collaborative filtering and cosine similarity.

## 👩‍💻 Author

**Swati**

GitHub: https://github.com/swati24624

## ⭐ Future Improvements

- Search Autocomplete
- User Login System
- Personalized Recommendations
- Deploy on Render/Heroku
- Improved UI Design

---

If you found this project useful, consider giving it a ⭐ on GitHub.
