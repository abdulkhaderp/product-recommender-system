from crews.qa_crew import run_qa
from crews.product_research_crew import run_product_research
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def ask_question(question: str):
    """Run the modular QA crew and handle errors gracefully."""
    try:
        return run_product_research(question)
    except Exception as e:
        msg = str(e)
        if "insufficient_quota" in msg.lower():
            return (
                "Provider API error: insufficient quota. Ensure your API key has active billing/credits "
                "and access to the selected model. You can configure Mistral via MISTRAL_API_KEY or OpenAI via OPENAI_API_KEY in .env."
            )
        return f"Failed to get an answer due to an API error: {msg}"

# Main function
def main():
    print("Welcome to the Research Assistant!")
    print("Type 'exit' to quit.")
    
    while True:
        question = input("\nWhat would you like to know? ")
        
        if question.lower() == 'exit':
            print("Goodbye!")
            break
         
        if question.strip() == '':
            print("Please enter a valid question.")
            continue
         
        print("\nThinking...")
        answer = ask_question(question)
        print(f"\nAnswer: {answer}")

if __name__ == "__main__":
    main()
