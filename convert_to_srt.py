import json

def format_time(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

# Replace with your real filename
json_file = "output/audio2.mp3.json"

with open(json_file, "r", encoding="utf-8") as f:
    data = json.load(f)

entries = data["diarized_transcript"]["entries"]

with open("output.srt", "w", encoding="utf-8") as srt:
    for i, entry in enumerate(entries):
        start = format_time(entry["start_time_seconds"])
        end = format_time(entry["end_time_seconds"])
        speaker = entry["speaker_id"]
        text = entry["transcript"]

        srt.write(f"{i+1}\n")
        srt.write(f"{start} --> {end}\n")
        srt.write(f"Speaker {speaker}: {text}\n\n")

print("SRT file created successfully!")
