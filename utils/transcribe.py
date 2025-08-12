# utils/transcribe.py
import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ASSEMBLYAI_API_KEY")
if not API_KEY:
    raise RuntimeError("ASSEMBLYAI_API_KEY not set in .env")

BASE_URL = "https://api.assemblyai.com/v2"
HEADERS_JSON = {
    "authorization": API_KEY,
    "content-type": "application/json"
}
HEADERS_UPLOAD = {"authorization": API_KEY}

def upload_audio_file(filepath):
    """Uploads local audio file bytes to AssemblyAI /upload endpoint, returns upload_url."""
    upload_endpoint = f"{BASE_URL}/upload"
    with open(filepath, "rb") as f:
        resp = requests.post(upload_endpoint, headers=HEADERS_UPLOAD, data=f)
    resp.raise_for_status()
    return resp.json().get("upload_url")

def request_transcription_with_summary(upload_url, summary=True):
    """
    Creates a transcript job with optional built-in AssemblyAI summarization.
    Returns the transcript id.
    """
    endpoint = f"{BASE_URL}/transcript"
    payload = {"audio_url": upload_url}
    if summary:
        payload.update({
            "summarization": True,
            "summary_model": "informative",
            "summary_type": "bullets"   # options: "bullets","paragraph","gist","headline"
        })
    resp = requests.post(endpoint, json=payload, headers=HEADERS_JSON)
    resp.raise_for_status()
    return resp.json().get("id")

def poll_transcript(transcript_id, timeout=900, interval=5):
    """
    Polls the transcript endpoint until status==completed or error.
    Returns the JSON response (contains 'text' and 'summary' if requested).
    """
    endpoint = f"{BASE_URL}/transcript/{transcript_id}"
    elapsed = 0
    while True:
        resp = requests.get(endpoint, headers=HEADERS_JSON)
        resp.raise_for_status()
        data = resp.json()
        status = data.get("status")
        if status == "completed":
            return data
        if status == "error":
            raise RuntimeError(f"AssemblyAI error: {data.get('error')}")
        time.sleep(interval)
        elapsed += interval
        if elapsed >= timeout:
            raise RuntimeError("Transcription timed out. Try a shorter audio or increase timeout.")

def transcribe_and_summarize(filepath, enable_summary=True):
    """
    Full flow for a single local file:
      1) upload
      2) request transcription (with optional summary)
      3) poll until done
      4) return dict with 'text' and 'summary' (summary may be None)
    """
    upload_url = upload_audio_file(filepath)
    transcript_id = request_transcription_with_summary(upload_url, summary=enable_summary)
    result = poll_transcript(transcript_id)
    transcript_text = result.get("text", "")
    summary = result.get("summary")  # may be string, or None
    return {"text": transcript_text, "summary": summary}
