# AI Smart Study Planner (Full-Stack)

A full-stack educational web application built with **React.js + Vite + Tailwind CSS + Recharts** on the frontend and **Python + FastAPI + Scikit-Learn + MongoDB + ReportLab** on the backend.

## Project Structure

- `frontend/` — React.js + Vite + Tailwind CSS + React Router + Recharts + Lucide icons
- `backend/` — FastAPI REST API, Random Forest Regression & KMeans Clustering services, MongoDB persistence (with local JSON fallback), and ReportLab PDF generation
- `data (1).csv` — Original 100k student study dataset
- `app.py` — Original Streamlit application kept as backup

## Backend Setup

```powershell
cd backend
pip install -r requirements.txt
copy .env.example .env
uvicorn main:app --reload
```

API docs will be available at `http://localhost:8000/docs`.

## Frontend Setup

```powershell
cd frontend
npm install
copy .env.example .env
npm run dev
```

Frontend will be available at `http://localhost:5173`.
