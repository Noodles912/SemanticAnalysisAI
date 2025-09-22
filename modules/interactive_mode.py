def run_interactive_mode(classifier):
    """Runs the interactive chat mode where user types sentences."""
    session_history = []
    session_history.clear()  # Reset the history for a new session
    
    print("\n--- Interactive Mode --- (type 'quit' to finish and save)")
    while True:
        user_input = input("\nType a sentence for me to analyze: ")
        if user_input.lower() == 'quit':
            break

        # Analyze the input
        result = classifier(user_input[:512])[0]
        analysis_result = f">>> I am {result['score']*100:.0f}% sure this is {result['label']}."
        
        # Print to screen
        print(analysis_result)
        # Also save the question and answer to our history
        session_history.append((user_input, analysis_result))

    # After the user quits, ask if they want to save the session.
    if session_history:
        save_choice = input("\nWould you like to save this session to a file? (y/n): ")
        if save_choice.lower() == 'y':
            with open('results.txt', 'w') as file:
                for user_sentence, analysis in session_history:
                    file.write(f"Sentence: {user_sentence}\n")
                    file.write(f"Result: {analysis}\n")
                    file.write("-" * 50 + "\n")
            print("Session saved to 'results.txt'.")
    print("Returning to main menu.")
    return True