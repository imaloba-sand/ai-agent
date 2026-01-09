import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    # Set the argument parser
    parser = argparse.ArgumentParser(description="AI agent powered by Google Gemini")
    parser.add_argument("user_prompt", type=str, help="The prompt to send to the AI model")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    # Initialize conversation with user's prompt
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)

    # Agent loop - iterate up to 20 times
    for iteration in range(20):
        if args.verbose:
            print(f"--- Iteration {iteration + 1} ---")

        # Generate response from the model
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0
            ),
        )

        # Check if usage metadata is available
        if response.usage_metadata is None:
            raise RuntimeError("API request failed - no usage metadata available")

        # Print verbose output if flag is set
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        # Add model's response candidates to conversation history
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        # Check for function calls in the response
        function_calls = []
        if response.candidates and response.candidates[0].content.parts:
            for part in response.candidates[0].content.parts:
                if hasattr(part, 'function_call') and part.function_call:
                    function_calls.append(part.function_call)
        
        if function_calls:
            # Handle function calls
            if not args.verbose:
                print("Response:")
            
            function_responses = []
            
            for function_call in function_calls:
                # Actually call the function
                function_call_result = call_function(function_call, verbose=args.verbose)
                
                # Validate function call result
                if not function_call_result.parts:
                    raise RuntimeError("Function call returned empty parts")
                
                if function_call_result.parts[0].function_response is None:
                    raise RuntimeError("Function call returned None function_response")
                
                if function_call_result.parts[0].function_response.response is None:
                    raise RuntimeError("Function call returned None response")
                
                # Add to function responses
                function_responses.append(function_call_result.parts[0])
                
                # Print result if verbose
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            
            # Add function responses to conversation as user message
            messages.append(types.Content(role="user", parts=function_responses))
            
            # Continue the loop to let the model process the function results
            continue
        else:
            # No function calls - this is the final response
            print("Final response:")
            print(response.text)
            return

    # If we've reached the maximum iterations without a final response
    print("Error: Agent reached maximum iterations (20) without providing a final response.")
    print("The agent may be stuck in a loop or the task may be too complex.")
    exit(1)


if __name__ == "__main__":
    main()