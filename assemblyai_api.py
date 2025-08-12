# import assemblyai as aai
# from pytube import YouTube
# import os
# import time

# # Load API key
# aai.settings.api_key = "48e2afc0fb994c67a8a9967e66a3aa8c"

# def download_audio(youtube_url, output_path="audio.mp3"):
#     yt = YouTube(youtube_url)
#     audio_stream = yt.streams.filter(only_audio=True).first()
#     audio_stream.download(filename=output_path)
#     return output_path

# def transcribe_audio(file_path):
#     transcriber = aai.Transcriber()
#     transcript = transcriber.transcribe(file_path)

#     while transcript.status not in ["completed", "error"]:
#         time.sleep(3)
#         transcript = aai.Transcript.get(transcript.id)

#     if transcript.status == "error":
#         raise Exception(f"Transcription failed: {transcript.error}")

#     return transcript.text

# def summarize_text(text):
#     # Simple keyword-based summarizer
#     sentences = text.split(".")
#     summary = ". ".join(sentences[:5])  # first 5 sentences
#     return summary
