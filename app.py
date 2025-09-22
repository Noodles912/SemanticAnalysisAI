# sentiment-analysis/app.py
from flask import Flask, render_template, request, jsonify
from modules.model_loader import load_sentiment_model
import webbrowser
import threading
import time
import os

# Create Flask app
app = Flask(__name__)

# Global variable to control server shutdown
shutdown_flag = False

# Load the model when the app starts
classifier = load_sentiment_model()
# Store session history for multi-sentence analysis
session_history = []

@app.route('/')
def home():
    """Render the main page"""
    return render_template('advanced.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze single text sent from the web form"""
    try:
        # Get text from the form
        text = request.json.get('text', '')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Analyze the text
        result = classifier(text[:512])[0]
        
        # Format the response
        response = {
            'text': text,
            'sentiment': result['label'],
            'confidence': f"{result['score']:.2%}",
            'analysis': f"I am {result['score']*100:.0f}% sure this is {result['label']}."
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/analyze_multi', methods=['POST'])
def analyze_multi():
    """Analyze multiple sentences and maintain session history"""
    try:
        data = request.json
        text = data.get('text', '')
        action = data.get('action', 'analyze')  # 'analyze', 'save', or 'reset'
        
        if action == 'reset':
            # Clear session history
            session_history.clear()
            return jsonify({'status': 'reset', 'message': 'Session cleared'})
        
        elif action == 'save':
            # Save session to file
            try:
                with open('session_results.txt', 'w') as file:
                    for user_sentence, analysis in session_history:
                        file.write(f"Sentence: {user_sentence}\n")
                        file.write(f"Result: {analysis}\n")
                        file.write("-" * 50 + "\n")
                return jsonify({
                    'status': 'saved', 
                    'message': 'Session saved to session_results.txt',
                    'file_created': True
                })
            except Exception as e:
                return jsonify({'error': f'Save failed: {str(e)}'}), 500
        
        else:  # analyze action
            if not text:
                return jsonify({'error': 'No text provided'}), 400
            
            # Analyze the text
            result = classifier(text[:512])[0]
            analysis_result = f"I am {result['score']*100:.0f}% sure this is {result['label']}."
            
            # Add to session history
            session_history.append((text, analysis_result))
            
            response = {
                'status': 'analyzed',
                'text': text,
                'sentiment': result['label'],
                'confidence': f"{result['score']:.2%}",
                'analysis': analysis_result,
                'session_count': len(session_history)
            }
            
            return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/analyze_file', methods=['POST'])
def analyze_file():
    """Analyze text from an uploaded file"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file:
            # Read file content
            text = file.read().decode('utf-8')
            
            # Analyze the text
            result = classifier(text[:512])[0]
            
            response = {
                'filename': file.filename,
                'sentiment': result['label'],
                'confidence': f"{result['score']:.2%}",
                'analysis': f"I am {result['score']*100:.0f}% sure this is {result['label']}.",
                'preview': text[:200] + '...' if len(text) > 200 else text
            }
            
            return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/shutdown', methods=['POST'])
def shutdown():
    """Endpoint to shutdown the server"""
    global shutdown_flag
    shutdown_flag = True
    # Use a thread to shutdown after responding to the request
    threading.Thread(target=delayed_shutdown).start()
    return jsonify({'message': 'Server shutting down...'})

def delayed_shutdown():
    """Shutdown the server after a brief delay"""
    time.sleep(2)  # Give time for the response to be sent
    os._exit(0)

def open_browser():
    """Open the browser after a short delay to ensure server is running"""
    time.sleep(1.5)  # Wait for server to start
    webbrowser.open('http://127.0.0.1:8080')

if __name__ == '__main__':
    # Open browser automatically
    print("Starting server and opening browser...")
    threading.Thread(target=open_browser, daemon=True).start()
    
    # Start Flask server
    app.run(debug=True, host='127.0.0.1', port=8080, use_reloader=False)