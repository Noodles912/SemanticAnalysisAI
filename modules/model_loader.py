from transformers import pipeline
import requests

def load_sentiment_model():
    """Loads and returns the sentiment analysis model with better feedback."""
    print("Loading the sentiment analysis model...")
    
    try:
        # First check if we have internet connection
        try:
            requests.get('https://huggingface.co', timeout=5)
            print("Internet connection detected, downloading model (this may take a few minutes)...")
        except:
            print("No internet connection detected. Trying to use local model if available...")
        
        # Load the model
        classifier = pipeline('sentiment-analysis')
        print("Model loaded successfully!")
        return classifier
    
    except Exception as e:
        print(f"Failed to load model: {e}")
        print("Please check your internet connection and try again.")
        return None