from sarvamai import SarvamAI

client = SarvamAI(api_subscription_key="sk_tsev3638_ZMOpBstERKmJLarj7DHXdJrG")

job = client.speech_to_text_job.create_job(
    model="saaras:v3",
    language_code="hi-IN",
    mode="transcribe",
    with_diarization=True,
    with_timestamps=True
)

job.upload_files(file_paths=["audio2.mp3"])
job.start()
job.wait_until_complete()

# Download JSON directly to current folder
job.download_outputs(output_dir=".")

print("JSON file downloaded!")