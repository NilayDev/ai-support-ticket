import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def get_ai_support_response(ticket_text: str):
    """
    Sends a ticket to your fine-tuned model and returns its response.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    model_id = os.getenv("FINE_TUNED_MODEL_ID")

    if not api_key or not model_id:
        raise ValueError("API key or Fine-Tuned Model ID not found in .env file.")

    client = OpenAI(api_key=api_key)

    try:
        
        valid_categories = [
            "billing", "technical", "content", "scheduling", "cancellation", 
            "feedback", "account", "password", "coach", "membership"
        ]
        system_prompt = (
            "You are a precise support ticket classification and response system. "
            "Your goal is to analyze the user's ticket and respond with a JSON object with two keys: 'category' and 'answer'. "
            f"The 'category' value MUST be one of the following exact strings: {', '.join(valid_categories)}. "
            "The 'answer' value should be a helpful first-reply based on the ticket's content."
        )
        
        response = client.chat.completions.create(
            model=model_id,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": ticket_text}
            ],
            temperature=0.0,
            response_format={"type": "json_object"}
        )
        
        raw_response_content = response.choices[0].message.content.strip()
        parsed_response = json.loads(raw_response_content)
        return parsed_response
    
    except json.JSONDecodeError:
        print("Error: Failed to decode JSON from model response.")
        return {"category": "error", "answer": raw_response_content}

    except Exception as e:
        return f"An error occurred: {e}"

if __name__ == "__main__":
    
    test_tickets = [
        "My invoice shows an incorrect amount. Can you correct it?",
        "Can I cancel my subscription? I don't need it anymore.",
        "My invoice shows an incorrect amount. Can you correct it?",
        "The download links for the worksheets are broken.",
        "Can you confirm the penalty for canceling mid-term?",
        "What time zones are available for scheduling sessions?",
        "The recent module felt rushed. Can you slow down the pace?"
    ]

    for ticket in test_tickets:
        print(f"Customer Ticket: '{ticket}'")
        ai_answer = get_ai_support_response(ticket)
        print("\n-------------------------------------")
        print(f"Generated AI Response:\n{ai_answer}")
        print("-------------------------------------\n")

