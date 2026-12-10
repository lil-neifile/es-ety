import csv
import os

# import namespaces
from .config import openai_client, model_deployment, ROOT

SYSTEM_PROMPT = (ROOT / "src" / "es_ety" / "agent_prompt_system.txt").read_text()
LOG_PATH = ROOT / "chat_log.csv"


def save_exchange(question: str, answer: str) -> None:
    is_new = not LOG_PATH.exists()
    with LOG_PATH.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Input", "Output"])
        if is_new:
            writer.writeheader()
        writer.writerow({"Input": question, "Output": answer})

def main(): 
    # Clear the console
    os.system('cls' if os.name == 'nt' else 'clear')

    try:    
        # Loop until the user wants to quit
        # Track responses
        last_response_id = None 
        while True:
            input_text = input('\n Ask me anything about Spanish language (or type "quit" to exit): ')
            if input_text.lower() == "quit":
                break
            if len(input_text) == 0:
                print("Please enter a prompt.")
                continue
            # Get a response
            response = openai_client.responses.create(
                        model=model_deployment,
                        instructions=SYSTEM_PROMPT,
                        input=input_text,
                        previous_response_id=last_response_id,
                        tools=[                    {
                        "type": "web_search"
                    }],
                        include=["web_search_call.action.sources"]
            )
            print(response.output_text)
            save_exchange(input_text, response.output_text)
            last_response_id = response.id
            

    except Exception as ex:
        print(ex)

if __name__ == '__main__': 
    main()
