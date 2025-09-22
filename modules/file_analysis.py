def analyze_file(classifier):
    """Analyzes sentiment from a text file."""
    print("\n--- File Analysis Mode ---")
    file_name = input("Enter the name of the file to analyze (e.g., 'review.txt'): ")
    try:
        with open(file_name, 'r') as file:
            review_text = file.read()
        print(f"Analysis for '{file_name}':")
        result = classifier(review_text[:512])[0]
        print(f"Sentiment: {result['label']} (Confidence: {result['score']:.2%})")
        return True
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found. Please check the name.")
        return False