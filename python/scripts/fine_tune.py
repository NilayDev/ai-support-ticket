import os
import pandas as pd
import json
from openai import OpenAI
from dotenv import load_dotenv

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
dotenv_path = os.path.join(project_root, '.env')
load_dotenv(dotenv_path=dotenv_path)
 
INPUT_XLSX_PATH = os.path.join(project_root, "scripts/data/Support Ticket Category.xlsx")
PREPARED_JSONL_PATH = os.path.join(project_root, "scripts/data/support_tickets_prepared.jsonl")

MODEL_TO_TUNE = "gpt-3.5-turbo-0125"


def prepare_data_for_finetuning():
    """
    Reads an Excel file and converts it into the JSONL format required by the OpenAI API.
    Returns True on success, False on failure.
    """
    try:
        print(f"Reading data from '{INPUT_XLSX_PATH}'...")
        df = pd.read_excel(INPUT_XLSX_PATH)
        
        required_columns = ['ticket_text', 'category', 'answer']
        if not all(col in df.columns for col in required_columns):
            print(f"Error: Excel file must contain columns named 'ticket_text' and 'answer'.")
            print(f"Found columns: {list(df.columns)}")
            return False 
        
    except FileNotFoundError:
        print(f"Error: The file '{INPUT_XLSX_PATH}' was not found.")
        return False 
    except Exception as e:
        print(f"An error occurred while reading the Excel file: {e}")
        return False

    print("Formatting data into JSONL format...")
    try:
        with open(PREPARED_JSONL_PATH, "w") as f:
            for _, row in df.iterrows():
                system_message = {
                    "role": "system",
                    "content": "You are a polite and helpful customer support assistant for a coaching company. Your goal is to classify the user's request and provide a direct, helpful first-reply."
                }
                user_message = {
                    "role": "user",
                    "content": str(row['ticket_text'])
                }
                structured_answer = {
                    "category": str(row['category']),
                    "answer": str(row['answer'])
                }
                assistant_message = {
                    "role": "assistant",
                    "content": json.dumps(structured_answer)
                }
                json_line = {"messages": [system_message, user_message, assistant_message]}
                f.write(json.dumps(json_line) + "\n")
                
        print(f"Data successfully prepared and saved to '{PREPARED_JSONL_PATH}'")
        return True 

    except KeyError as e:
        print(f"Error: A required column is missing from a row in your Excel file: {e}")
        return False
    except Exception as e:
        print(f"An error occurred during JSONL creation: {e}")
        return False

def start_finetuning_job():
    """
    Uploads the prepared data and initiates the fine-tuning job with OpenAI.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY not found. Please ensure it's set in your .env file.")
        return None
        
    client = OpenAI(api_key=api_key)

    print("Uploading training file to OpenAI...")
    try:
        with open(PREPARED_JSONL_PATH, "rb") as f:
            training_file = client.files.create(file=f, purpose="fine-tune")
        print(f"File uploaded successfully. File ID: {training_file.id}")
    except Exception as e:
        print(f"Error during file upload: {e}")
        return None

    print(f"Creating fine-tuning job using model '{MODEL_TO_TUNE}'...")
    try:
        job = client.fine_tuning.jobs.create(
            training_file=training_file.id,
            model=MODEL_TO_TUNE,
            hyperparameters={"n_epochs": "auto"}
        )
        print(f"Fine-tuning job started successfully. Job ID: {job.id}")
        return job.id
    except Exception as e:
        print(f"Error starting fine-tuning job: {e}")
        return None

if __name__ == "__main__":
    print("--- Step 1: Preparing Data ---")
    if prepare_data_for_finetuning():
        print("Data preparation successful.")
        print("\n--- Step 2: Starting Fine-Tuning Job ---")
        job_id = start_finetuning_job()
        if job_id:
            print(f"Fine-tuning job submitted.")
        else:
            print("Failed to start the fine-tuning job.")
    else:
        print("Data preparation failed. Please check the errors above.")