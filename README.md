# 🎭 Sentiment Analysis AI Web App

A powerful, full-stack web application that performs real-time sentiment analysis using state-of-the-art AI models. Analyze text sentiment through an intuitive web interface with features like dark mode, session management, and file uploads.

![Sentiment Analysis](https://img.shields.io/badge/Python-3.9%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.3-green)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Transformers-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

## ✨ Features

- **🤖 AI-Powered Analysis**: Uses Hugging Face's DistilBERT model for accurate sentiment detection
- **🌙 Dark Mode**: Toggle between light and dark themes for comfortable use
- **📁 Multiple Input Methods**: 
  - Single text analysis
  - Multi-session analysis with save/load
  - File upload and analysis
- **⌨️ Keyboard Friendly**: Enter key shortcuts for quick analysis
- **📊 Confidence Scores**: Shows AI confidence levels for each analysis
- **💾 Session Management**: Save and review analysis sessions

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Modern web browser

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Noodles912/SemanticAnalysisAI.git
   cd SemanticAnalysisAI
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - **Mac/Linux:**
     ```bash
     source .venv/bin/activate
     ```
   - **Windows:**
     ```bash
     .venv\Scripts\activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   The application will automatically open at `http://localhost:8080`
   (If it doesn't open automatically, manually navigate to that address)

## 🎮 How to Use

### Single Analysis Tab
1. Type or paste text into the text area
2. Press `Enter` or click "Analyze Text"
3. View the sentiment result (Positive/Negative) with confidence percentage

### Multi-Session Tab  
1. Type sentences one by one, pressing `Enter` after each
2. Build a collection of analyzed texts
3. Use "Save Session" to export results to a file
4. Use "Reset Session" to start fresh

### File Analysis Tab
1. Click "Choose File" to select a text file (.txt)
2. Press `Enter` or click "Analyze File" 
3. View the overall sentiment of the file content

### Keyboard Shortcuts
- `Enter`: Analyze text in current tab
- `Ctrl+Q` / `Cmd+Q`: Shutdown server
- `Alt+D`: Toggle dark mode
- `Tab`: Navigate between interface elements

## 🛠️ Technical Details

### Built With
- **Backend**: Python, Flask, Hugging Face Transformers, PyTorch
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **AI Model**: `distilbert-base-uncased-finetuned-sst-2-english`
- **Architecture**: Modular design with separate components for model handling, UI, and business logic

### Project Structure
```
SemanticAnalysisAI/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── modules/              # Python modules
│   ├── model_loader.py   # AI model loading and management
│   ├── interactive_mode.py # Session handling logic
│   └── file_analysis.py  # File processing utilities
├── templates/
│   └── advanced.html     # Main web interface
└── README.md            # This file
```

## 🔧 Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Edit app.py to use a different port (e.g., 8081)
   app.run(debug=True, host='127.0.0.1', port=8081)
   ```

2. **Model download issues**
   - Check your internet connection
   - The app will automatically retry downloads

3. **Browser doesn't open automatically**
   - Manually navigate to `http://localhost:8080`

### Getting Help

If you encounter issues:
1. Check that all dependencies are installed: `pip list`
2. Ensure your virtual environment is activated (you should see `(.venv)` in your terminal)
3. Check that Python 3.9+ is installed: `python --version`

## 📈 Example Usage

```python
# Example of what the AI can analyze:
- "I absolutely love this product! It's amazing!" → Positive (99.8%)
- "This is the worst service I've ever experienced." → Negative (99.9%)
- "The weather is nice today but I have to work." → Mixed analysis
```

## 🤝 Contributing

This project is open for improvements! Feel free to:
- Report bugs or issues
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋‍♂️ Support

If you find this project useful, please give it a ⭐ on GitHub!

---

**Note**: This project uses AI models that require an internet connection for the first-time download. Subsequent runs will use the locally cached model.