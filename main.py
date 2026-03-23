import os
import argparse
import prompts
import call_function
from dotenv import load_dotenv
from google import genai
from google.genai import types




def main():
    user_input = argparse.ArgumentParser(description="BootAIAgent")
    user_input.add_argument("user_input", type=str, help="User prompt")
    user_input.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = user_input.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_input)])]
    function_call_results = []

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Cannot find API key")

    client = genai.Client(api_key=api_key)

    c_max = False
    for c in range(20):
        if c == 19:
            c_max = True
        
        response = client.models.generate_content(
            model = 'gemini-2.5-flash', 
            contents = messages  ,
            config = types.GenerateContentConfig(
                tools = [call_function.available_functions],
                system_instruction = prompts.system_prompt,
                temperature = 0
                )
        )
        if response.candidates:
            for canditate in response.candidates:
                messages.append(canditate.content)
        
        if response.usage_metadata is None:
            raise RuntimeError("Metadata is None")
        if args.verbose:
            print(f"User prompt: {user_input}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        if response.function_calls != None:
            for call in response.function_calls:
                function_call_result = call_function.call_function(call, args.verbose)
                if function_call_result.parts == []:
                    raise Exception("Function call: No parts")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("Function call: function_response is None")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("Function call: function_response response is None")
                
                function_call_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                
            #for call in response.function_calls:
                #print(f"Calling function: {call.name}({call.args})")
        else:
            print(f"Response:\n{response.text}")
            break
        
        messages.append(types.Content(role="user", parts=function_call_results))
    
    if c_max:
        print("Couldn't find a solution within dayly usage limit")
        exit(1)
    
    
if __name__ == "__main__":
    main()
