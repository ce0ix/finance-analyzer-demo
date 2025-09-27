# Finance Analyzer - Demo (FastAPI + React)

This is a demo project prepared for GitHub profile. It uses Binance public API for crypto data.
The project contains:
- backend/ (FastAPI) - endpoints for /prices, /ticker, /portfolio
- frontend/ (React + Vite + Tailwind) - demo dashboard
- notebooks/ - simple Prophet demo notebook
- docker-compose.yml - to run backend + frontend together (optional)

## Quick run (dev)
- Backend:
  ```
  cd backend
  pip install -r requirements.txt
  uvicorn app.main:app --reload
  ```
- Frontend:
  ```
  cd frontend
  npm install
  npm run dev
  ```
