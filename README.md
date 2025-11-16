# AI Wiki Quiz Generator - Starter Scaffold

This repository is a complete starter scaffold that implements the assignment:
- Backend: FastAPI (Python) using BeautifulSoup for scraping and LangChain placeholder for LLM.
- Frontend: React + Vite + Tailwind (minimal UI).
- Database: SQLAlchemy (configurable via DATABASE_URL environment variable).

## What I included
- `backend/` with FastAPI app, scraper, a stub LLM generator and SQLAlchemy models.
- `frontend/` minimal React app (Vite) with Generate and History tabs and a reusable QuizDisplay component.
- `sample_data/` contains example URLs and sample JSON output.
- `README.md` (this file) and `.env.example`.

## How to run (backend)
1. Create virtualenv and install dependencies:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and set appropriate `DATABASE_URL` and `GEMINI_API_KEY`.
3. Run the API:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

## How to run (frontend)
1. From `frontend/` folder:
   ```bash
   npm install
   npm run dev
   ```
2. The frontend expects the backend at `VITE_API_HOST` or `http://localhost:8000`.

## Notes & Next steps to reach "production" assignment expectations
- The LLM integration in `backend/llm_quiz_generator.py` is a **stub** to allow offline testing.
  Replace `generate_quiz_from_text` with actual LangChain + Gemini initialization. Example steps:
  - Use `langchain-google-genai` to initialize the Gemini model.
  - Use `StructuredOutputParser` / `JsonOutputParser` with a Pydantic schema to enforce valid JSON output.
  - Carefully craft prompt templates to ground answers and reduce hallucinations.
- Add unit tests and screenshots (use a headless browser or manual screenshots) to `sample_data/`.
- For DB use Postgres/MySQL, update `DATABASE_URL` accordingly.
- Optional bonuses implemented easily by extending frontend (Take Quiz mode), caching, and storing raw HTML.

## Files of interest
- `backend/scraper.py` : scraping & cleaning logic
- `backend/llm_quiz_generator.py` : prompt template + generator (stub)
- `backend/main.py` : API endpoints / persistence
- `frontend/src/` : React components and tabs

## LangChain prompt templates
- `backend/llm_quiz_generator.py` includes the PROMPT constant with instructions and schema; refine this prompt when integrating a real LLM.

## Packaging
This scaffold is zipped in `/mnt/data/ai-quiz-generator.zip` for download.

