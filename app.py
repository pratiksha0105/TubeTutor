# app.py
import os
from flask import Flask, render_template, request, redirect, url_for
from utils.download import download_audio_from_youtube
from utils.transcribe import transcribe_and_summarize
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    youtube_url = request.form.get("youtube_url", "").strip()
    if not youtube_url:
        return render_template("index.html", error="Please enter a YouTube URL.")

    try:
        # 1) download audio
        audio_path = download_audio_from_youtube(youtube_url)

        # 2) upload + transcribe + summarize
        result = transcribe_and_summarize(audio_path, enable_summary=True)

        # 3) cleanup audio
        try:
            os.remove(audio_path)
        except Exception:
            pass

        transcript = result.get("text", "")
        summary = result.get("summary", "")

        return render_template("result.html",
                               video_url=youtube_url,
                               transcript=transcript,
                               summary=summary)
    except Exception as e:
        # show friendly error on the index page
        return render_template("index.html", error=str(e))

if __name__ == "__main__":
    app.run(debug=True)



# from flask import Flask, render_template, request, jsonify
# from assemblyai_api import download_audio, transcribe_audio, summarize_text
# import os

# app = Flask(__name__)

# @app.route("/")
# def index():
#     return render_template("index.html")

# @app.route("/summarize", methods=["POST"])
# def summarize():
#     try:
#         youtube_url = request.form.get("youtube_url")

#         if not youtube_url:
#             return jsonify({"error": "No URL provided"}), 400

#         audio_file = "audio.mp3"
#         download_audio(youtube_url, audio_file)

#         transcription = transcribe_audio(audio_file)
#         summary = summarize_text(transcription)

#         os.remove(audio_file)  # cleanup

#         return jsonify({"summary": summary})

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500

# if __name__ == "__main__":
#     app.run(debug=True)
