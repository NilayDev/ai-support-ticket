# AI Support Ticket Classifier & Responder

This project provides a Python-based system that uses a fine-tuned OpenAI model to automatically process customer support tickets. It performs two key functions:

1.  **Classifies** the incoming ticket into a predefined category (e.g., `billing`, `technical`, `account`).
2.  **Generates** a structured JSON response containing the category and a helpful, context-aware "first-touch" reply based on your training data.

This allows for streamlined support workflows, automated ticket routing, and faster initial response times.

## Features

-   **Dual-Task AI:** Classifies and generates a response in a single API call.
-   **Structured JSON Output:** Returns a reliable JSON object (`{"category": "...", "answer": "..."}`) for easy integration into other applications.
-   **Customizable Tone & Answers:** The model's tone and knowledge are based entirely on the `Support Ticket Category.xlsx` file you provide.
-   **Scalable:** Easily improve the model's accuracy by adding more examples to your training data and re-running the fine-tuning script.

## Tech Stack

-   **Python 3.8+**
-   **OpenAI API:** For fine-tuning `gpt-3.5-turbo` and for inference.
-   **Pandas:** For reading and processing the training data from a CSV file.
-   **python-dotenv:** For managing environment variables securely.
  

## Setup & Execution Guide

Follow these steps to get the system up and running.

### Prerequisites

-   Python 3.8 or newer.
-   An active OpenAI API key. You can get one from the [OpenAI Platform](https://platform.openai.com/account/api-keys).

### Step 1: Installation

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/NilayDev/ai-support-ticket-classifier.git
    ```

    ```bash
    cd ai-support-ticket-classifier/python
    ```

2.  **Create and Activate a Virtual Environment (Recommended):**
    ```bash
    # Create the environment
    python3 -m venv venv

    # Activate it (on macOS/Linux)
    source venv/bin/activate

    # On Windows, use:
    # venv\Scripts\activate
    ```

3.  **Install Dependencies:**
    Install all the required Python packages from the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

### Step 2: Configuration

1.  **Create the Environment File:**
    Create a file named `.env` in the root of your project.

2.  **Add Your API Key:**
    Open the `.env` file and add your OpenAI API key. The `FINE_TUNED_MODEL_ID` will be filled in a later step.
    ```
    # Get this from https://platform.openai.com/account/api-keys
    OPENAI_API_KEY="sk-YourSecretOpenAIKeyGoesHere"

    # This will be filled in after Step 4
    FINE_TUNED_MODEL_ID=""
    ```

### Step 3: Prepare Your Training Data

1.  **Edit the Data File:**
    Open `scripts/data/Support Ticket Category.xlsx`. This file is the "brain" of your AI.

2.  **Ensure Correct Format:**
    The file **must** contain three columns with the exact names: `ticket_text`, `category`, and `answer`. Add or modify rows to match your company's specific support scenarios. More high-quality examples will result in a better model.

### Step 4: Fine-Tune the AI Model

This process will create a new, custom model on OpenAI's servers trained specifically on your data.

1.  **Run the Fine-Tuning Script:**
    Execute the `fine_tune.py` script from your terminal. This will prepare your data, upload it, and start the training job.
    ```bash
    python scripts/fine_tune.py
    ```

2.  **Monitor the Job:**
    The script will output a **Job ID**. The fine-tuning process can take several minutes. You can check its status by running the command provided in the script's output:
    ```bash
    # Replace YOUR_JOB_ID with the actual ID from the script's output
    python3 scripts/retrive_fine_tune_model.py
    ```
    Wait until the `status` field in the output shows `succeeded`.

3.  **Get Your Custom Model ID:**
    Once the job has succeeded, the output of the command above will contain your unique model ID. Find the `retrive_fine_tune_model.py` key and copy its value.
    ```json
    {
      
      "fine_tuned_model": "ft:gpt-3.5-turbo-0125:personal::BhEKKy3s",
      "status": "succeeded",
      
    }
    ```

4.  **Update Your `.env` File:**
    Paste the new model ID into your `.env` file.
    ```
    OPENAI_API_KEY="sk-YourSecretOpenAIKeyGoesHere"
    FINE_TUNED_MODEL_ID="ft:gpt-3.5-turbo-0125:personal::BhEKKy3s"
    ```

### Step 5: Test Your Custom Model

Now you can test how well your new model performs.

1.  **Run the Test Script:**
    The `test_model.py` script will send a sample ticket to your fine-tuned model and print the structured response.
    ```bash
    python test_model.py
    ```

2.  **Check the Output:**
    You should see an output similar to this, with a clearly detected category and a context-aware answer.
    ```
    Customer Ticket: 'My account dashboard isn't displaying correctly.'

    -------------------------------------
    Detected Category: account
    Generated AI Response:
    Try clearing your browser cache. If the issue persists, please let us know which browser you're using.
    -------------------------------------
    ```
