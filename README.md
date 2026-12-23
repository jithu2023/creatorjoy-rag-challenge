# Ask Your Documents: a RAG demo

Upload a PDF, DOCX or TXT file, or add a YouTube video, then ask questions. Answers stream in and cite the passage they came from. If the content does not contain the answer, the app is instructed to say so.

- **Demo:** https://creatorjoy-rag-challenge.vercel.app
- **API docs:** https://creatorjoy-rag-api-95x3.onrender.com/docs

The backend sleeps when idle, so the first request can take about a minute.

## How it works

1. FastAPI extracts the text and splits it into overlapping passages of about 180 words.
2. ChromaDB embeds and stores the passages (all-MiniLM-L6-v2).
3. A question retrieves the five closest passages from the visitor's own content.
4. A Groq-hosted model answers from those passages only, with numbered citations.
5. The Next.js page streams the answer and lists the passages it cites.

## Limits

- Scanned PDFs need OCR, which is not included.
- YouTube often refuses caption requests from cloud servers. When that happens the app says so and shows only the video's statistics.
- Uploads are limited to 5 MB. There are no accounts, so do not upload private files.
- Storage is temporary on the free hosting plan.

## Run it locally

You need Python 3.11+, Node.js 20+, a Groq API key and, for videos, a YouTube Data API key.

```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # add your keys
uvicorn app.main:app --reload --port 8000
```

```bash
cd frontend
npm install
echo "NEXT_PUBLIC_BACKEND_URL=http://localhost:8000" > .env.local
npm run dev
```

Set `GROQ_MODEL` to force a specific model. Otherwise the app uses the first model on its preferred list that your account can access.

## Background

The first version was a solo coding challenge built in about 20 hours in May and June 2026. It compared YouTube and Instagram videos. Document upload was added in December 2026.
