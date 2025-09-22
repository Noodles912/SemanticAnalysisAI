# sentiment-analysis/sentiment_toolkit.py
from modules.model_loader import load_sentiment_model
from modules.interactive_mode import run_interactive_mode
from modules.file_analysis import analyze_file

def main():
    # Load the model once at the start
    classifier = load_sentiment_model()
    if classifier is None:
        return  # Exit if model failed to load

    while True:
        # Print the menu
        print("\nPlease choose a mode:")
        print("1. Interactive Chat")
        print("2. Analyze a text file")
        print("3. Quit")
        choice = input("\nEnter your choice (1-3): ")

        # Mode 1: Interactive Chat
        if choice == '1':
            run_interactive_mode(classifier)

        # Mode 2: Analyze a file
        elif choice == '2':
            analyze_file(classifier)

        # Mode 3: Quit
        elif choice == '3':
            print("Goodbye!")
            break

        # Handle invalid choices
        else:
            print("Invalid choice. Please enter a number between 1 and 3.")

        print("\n" + "="*50)  # Add a separator before showing the menu again

if __name__ == "__main__":
    main()