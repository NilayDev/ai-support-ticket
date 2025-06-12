import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY is not set.")

client = OpenAI(api_key=api_key)

fine_tune_job_id = os.getenv("FINE_TUNE_JOB_ID")

# Retrieve fine-tuning job info
try:
    job = client.fine_tuning.jobs.retrieve(fine_tune_job_id)
    print("Fine-tuning job retrieved successfully:")
    print(f"Status       : {job.status}")
    print(f"Model        : {job.fine_tuned_model}")
    print(f"Created At   : {job.created_at}")
    print(f"Finished At  : {job.finished_at}")
    print(f"Training File: {job.training_file}")
    print(f"Base Model   : {job.model}")
except Exception as e:
    print(f"Failed to retrieve fine-tuning job: {e}")
