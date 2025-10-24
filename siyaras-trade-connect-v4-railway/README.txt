Siyaras Trade Connect (Railway-ready)
------------------------------------
- Backend: FastAPI (backend/)
- Frontend: React (frontend/ using Vite)
- No login required. PWA-ready for iPhone (Add to Home Screen).
- To deploy: upload repo to Railway and deploy backend. Deploy frontend as static site and set REACT_APP_API_URL to backend URL.

Local dev:
Backend:
  cd backend
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  uvicorn app:app --reload --port 8000

Frontend:
  cd frontend
  npm install
  npm run dev
