import json
import logging
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, StreamingResponse

from .graph import pipeline
from .schemas import JobInput

app = FastAPI(title="AI Job Description Analyzer")
INDEX = Path(__file__).resolve().parent.parent / "frontend" / "index.html"


@app.get("/")
def home():
    return FileResponse(INDEX)


@app.post("/api/analyze")
def analyze(job: JobInput):
    """Stream one JSON line as each node finishes."""
    text = job.description.strip()

    def line(**data):
        return json.dumps(data) + "\n"

    def events():
        if len(text) < 40 or len(text.split()) < 8:
            yield line(error="The job description is too short. Paste the full posting.")
            return
        if not os.getenv("GROQ_API_KEY"):
            yield line(error="GROQ_API_KEY is missing. Add it to the .env file.")
            return
        try:
            for step in pipeline.stream({"description": text}, stream_mode="updates"):
                for node, data in step.items():
                    if data.get("error"):
                        yield line(error=data["error"])
                    else:
                        yield line(node=node, data=data)
        except Exception:
            logging.exception("Analysis failed")
            yield line(error="Analysis failed. Check your API key and terminal, then try again.")

    return StreamingResponse(events(), media_type="application/x-ndjson")
