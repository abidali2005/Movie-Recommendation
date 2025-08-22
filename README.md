# 🎬 Movie Recommendation System  

A full-stack **Movie Recommendation Web App** built with **Flask (Python)** for the backend and **React (JavaScript)** for the frontend.  
Users can **register, login, and get personalized movie recommendations** based on their preferences.  

---

## ✨ Features  

- 🔐 **User Authentication**  
  - Register with username, email & password  
  - Secure login using JWT authentication  
  - Login with **username or email**  

- 🎥 **Movie Recommendation**  
  - Enter your User ID and get predicted movies  
  - Displays **Watched Movies** and **Recommended Movies**  

- 🧠 **Recommendation Engine**  
  - Uses **SVD (Singular Value Decomposition)** for collaborative filtering  
  - Predicts user ratings for unseen movies  
  - Provides **top-N recommended movies** per user  

- 🎨 **Modern UI**  
  - Fully responsive frontend with **custom CSS styling**  
  - Gradient backgrounds, animations, attractive forms  

---

## 🛠️ Tech Stack  

**Frontend (React)**  
- React (with Hooks & React Router)  
- Axios for API calls  
- Custom CSS styling  

**Backend (Flask)**  
- Flask (REST API)  
- PostgreSQL (User authentication & data storage)  
- Pandas / Scikit-learn / Surprise (for recommendation engine)  
- Flask-JWT-Extended (for secure authentication)  

---

## 🤖 Machine Learning Model (SVD)  

Our recommendation engine is based on **Collaborative Filtering using SVD**:  

1. **Dataset**  
   - We used a ratings dataset where each record has:  
     ```
     userId | movieId | rating
     ```
   - Example: `User 1 rated Movie 50 with 4.0 stars`  

2. **Matrix Factorization (SVD)**  
   - The ratings data is represented as a **user–item interaction matrix**.  
   - Many entries are missing (because not all users rated all movies).  
   - **SVD (Singular Value Decomposition)** decomposes this matrix into:  
     - User-feature matrix  
     - Movie-feature matrix  
     - Singular values (latent factors)  

   Formula:  
	R ≈ U × Σ × Vᵀ

- Where `R` is the user-movie rating matrix.  
- `U` and `Vᵀ` capture hidden patterns (like user taste & movie characteristics).  

3. **Prediction**  
- For a given `(user, movie)` pair, we predict the rating:  
  ```
  ŷ(user, movie) = U[user] · V[movie]ᵀ
  ```
- The system recommends movies with **highest predicted ratings** for each user.  

4. **Libraries Used**  
- [`surprise`](https://surpriselib.com/) library (`SVD` model) for training & predictions.  
- `pandas` for data preprocessing.  

5. **Workflow**  
- Load ratings dataset → Train SVD model → Save trained model  
- On API request (`/recommend`):  
  - Take user ID  
  - Predict ratings for all movies the user hasn’t watched  
  - Return top N movies as recommendations  

---

## 📂 Project Structure  

Movie-Recommendation-System/  
│  
├── backend/ (Flask App)  
│   ├── app.py  
│   ├── routes/  
│   │   ├── auth.py  
│   │   └── recommend.py  
│   ├── model/  
│   │   ├── train_model.py  
│   │   └── svd_model.pkl  
│   ├── database/  
│   │   └── schema.sql  
│   └── requirements.txt  
│  
├── frontend/ (React App)  
│   ├── src/  
│   │   ├── App.js  
│   │   ├── pages/  
│   │   │   ├── Login.jsx  
│   │   │   ├── Register.jsx  
│   │   │   └── Movie.jsx  
│   │   ├── App.css  
│   │   └── index.js  
│   └── package.json  
│  
└── README.md  

---

## 🚀 Getting Started  

### 1️⃣ Clone the repository  
```bash
git clone https://github.com/abidali2005/movie-recommendation-system.git
cd movie-recommendation-system



🔑 API Endpoints

POST /register → Register a new user
POST /login → Login (with username or email)
GET /recommend → Get movie recommendations

📦 Requirements
Backend (requirements.txt)
Flask
Flask-Cors
Flask-JWT-Extended
psycopg2
pandas
scikit-learn


Frontend (package.json dependencies)
"axios": "^1.6.0",
"react": "^18.2.0",
"react-dom": "^18.2.0",
"react-router-dom": "^6.21.0"

📜 License
This project is licensed under the MIT License.

Source: https://www.kaggle.com/datasets/odedgolden/movielens-1m-dataset

👨‍💻 Author
Abid Ali Atif
📍 Faisalabad, Pakistan
📧 abidaliofficial321@gmail.com
🌐 Linkedin : https://www.linkedin.com/in/abid-ali-7a3022365/
