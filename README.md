# 🍽️ Restaurant Revenue Prediction (FastAPI + Streamlit + Docker)

A machine learning web service and interactive frontend that predicts restaurant revenue using a Scikit-Learn **Lasso Regression** pipeline (with imputation, scaling, and one-hot encoding), served via **FastAPI**, containerized with **Docker**, and paired with a **Streamlit** UI.

---

## 🛠️ Tech Stack
- **Backend:** FastAPI, Uvicorn, Pydantic
- **Frontend:** Streamlit
- **Machine Learning:** Scikit-Learn (`Pipeline`, `ColumnTransformer`, `Lasso`), Pandas
- **Deployment:** Docker, Docker Hub

---

## 📁 Internship_project
      ├── app.py                 # FastAPI backend & /predict endpoint
      ├── frontend.py            # Streamlit user interface
      ├── schema/
      │   └── user_input.py      # Pydantic input validation schema
      ├── model.pkl              # Trained Scikit-Learn Lasso pipeline
      ├── Dockerfile             # Docker configuration for FastAPI
      ├── requirements.txt       # Python dependencies
      └── .dockerignore

---

## 🚀 Step-by-Step Setup

### Option 1: Run with Docker (Recommended)
1. **Pull and run directly from Docker Hub:**
   ```bash
   docker run -p 8000:8000 rushikeshvora/revenue-api:latest
   ```
2. **Or build and run locally:**
   ```bash
   docker build -t revenue-api .
   docker run -p 8000:8000 revenue-api
   ```
3. **Test the API in browser (Swagger UI):**
   `http://localhost:8000/docs`

### Option 2: Run Locally (Without Docker)
1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   pip install streamlit requests
   ```
2. **Start the FastAPI backend:**
   ```bash
   python -m uvicorn app:app --reload
   ```
3. **Start the Streamlit frontend (in a new terminal):**
   ```bash
   python -m streamlit run frontend.py
   ```

---

## 📡 API Usage (`POST /predict`)

**Sample Request Body (JSON):**
```json
{
  "Number_of_Customers": 50,
  "Menu_Price": 25.5,
  "Marketing_Spend": 12.0,
  "Cuisine_Type": "Italian",
  "Average_Customer_Spending": 32.0,
  "Promotions": 1,
  "Reviews": 65
}
```

**Allowed `Cuisine_Type` values:** `"Italian"`, `"Japanese"`, `"American"`, `"Mexican"`

**Sample Response:**
```json
{
  "response": 342.15
}

## 🐳 Docker Hub
[rushikeshvora/revenue-api](https://hub.docker.com/r/rushikeshvora/revenue-api)
