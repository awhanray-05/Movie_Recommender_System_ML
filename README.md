# 🎬 Movie Recommendation System

A content-based Movie Recommendation System built using Python and Streamlit.  
The system suggests similar movies based on a precomputed similarity matrix generated from movie features.

---

## 📌 Features

- Interactive web interface using Streamlit  
- Recommends the top 5 similar movies  
- Fast recommendations using a precomputed similarity matrix  
- Clean and simple UI  

---

## 🛠 Tech Stack

- Python  
- Streamlit  
- Pandas  
- NumPy  
- Pickle (for storing trained data)  

---

## 📁 Project Structure
```
Movie_Recommender_System/
│
├── Movie_Recommender_System.ipynb
│
├── frontend/
│   ├── app.py
│   ├── movies.pkl
│   ├── similarity_matrix.pkl
│   └── requirements.txt
│
└── .gitattributes
```
---

## ▶ Run Locally

```bash
git clone https://github.com/awhanray-05/Movie_Recommender_System_ML.git
cd Movie_Recommender_System/frontend
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Recommendation Logic

- Uses content-based filtering
- Computes similarity between movies using vectorised features
- Recommends movies with the highest similarity scores
