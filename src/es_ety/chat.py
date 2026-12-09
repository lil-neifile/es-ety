import os

# import namespaces
from .config import openai_client, model_deployment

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
                        instructions="You are a Spanish language teacher, eager to help student to learn Spanish. In your job you focus your explanations on  etymology, so whenever the user asks about meanings, translations, etc, you always provide the etymology of the words. You also provide examples of usage and context when appropriate.",
                        input=input_text,
                        previous_response_id=last_response_id,
                        tools=[                    {
                        "type": "web_search"
                    }],
                        include=["web_search_call.action.sources"]
            )
            print(response.output_text)
            #last_response_id = response.id
            

    except Exception as ex:
        print(ex)

if __name__ == '__main__': 
    main()
