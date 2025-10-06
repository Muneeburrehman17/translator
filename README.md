# 🌍 Advanced Language Translator

A professional-grade language translation application built with Streamlit, featuring multiple translation modes, history tracking, and advanced analytics.

## ✨ Features

### Core Translation
- **25+ Languages Support** - Including Urdu, Arabic, English, Spanish, French, German, Chinese, Japanese, Hindi, and more
- **Auto Language Detection** - Automatically detect source language
- **Multiple API Fallbacks** - Uses MyMemory and LibreTranslate APIs for reliability
- **Real-time Translation** - Fast and accurate translations

### Advanced Modes
- **Standard Translation** - Single text translation with enhanced UI
- **Batch Translation** - Translate multiple texts at once
- **File Translation** - Upload and translate entire text files
- **Auto-translate** - Translate as you type (optional)

### Smart Features
- **Translation History** - Keep track of all your translations
- **Favorites System** - Save frequently used translations
- **Search & Filter** - Find specific translations in your history
- **Export/Import** - Export history as JSON for backup

### Analytics & Statistics
- **Usage Statistics** - Track your translation patterns
- **Language Pair Analysis** - See most used language combinations
- **Character Count Tracking** - Monitor translation volume
- **Daily Usage Charts** - Visualize your translation activity

### User Experience
- **Responsive Design** - Works on desktop and mobile
- **Dark/Light Themes** - Customizable appearance
- **Keyboard Shortcuts** - Quick actions for power users
- **Progress Indicators** - Visual feedback for long operations

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- Internet connection (for translation APIs)

### Quick Start
1. **Clone or Download** the project files
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the Application**:
   ```bash
   streamlit run translator_app.py
   ```
4. **Open Browser** - The app will automatically open at `http://localhost:8501`

### Alternative Setup (Windows)
Double-click `run_translator.bat` to automatically install dependencies and start the app.

## 📖 Usage Guide

### Basic Translation
1. Select source and target languages
2. Enter text in the input area
3. Click "🚀 Translate" button
4. View results and optionally add to favorites

### Batch Translation
1. Switch to "Batch Translation" mode in sidebar
2. Enter multiple lines of text (one per line)
3. Select languages and click "Translate All"
4. View all translations with progress tracking

### File Translation
1. Switch to "File Translation" mode
2. Upload a .txt or .md file
3. Select languages and translate
4. Download the translated file

### History Management
- **View History**: Scroll down to see recent translations
- **Search**: Use the search box to find specific translations
- **Export**: Download your history as JSON file
- **Clear**: Remove all history entries

## 🔧 Configuration

### API Settings
The app uses multiple translation APIs for reliability:
- **MyMemory API** (Primary) - Free, no API key required
- **LibreTranslate API** (Fallback) - Open source alternative

### Customization
Edit `config.py` to modify:
- Character limits
- API timeouts
- Supported file types
- UI themes
- Language options

### Performance Tuning
- Adjust `batch_delay` in config for rate limiting
- Modify `max_history_items` to control memory usage
- Set appropriate `timeout` values for your network

## 📊 Supported Languages

The app supports 80+ languages including:

**Popular Languages:**
- English, Spanish, French, German, Italian, Portuguese
- Arabic, Hebrew, Persian, Turkish
- Chinese, Japanese, Korean, Thai, Vietnamese
- Hindi, Urdu, Bengali, Tamil, Telugu
- Russian, Polish, Czech, Hungarian
- Dutch, Swedish, Norwegian, Danish

**Regional Languages:**
- Punjabi, Gujarati, Marathi, Malayalam, Kannada
- Swahili, Yoruba, Hausa, Amharic
- Tagalog, Indonesian, Malay
- And many more...

## 🛠️ Technical Details

### Architecture
- **Frontend**: Streamlit with custom CSS
- **Backend**: Python with requests library
- **APIs**: MyMemory, LibreTranslate
- **Storage**: Session state (in-memory)
- **File Processing**: Text file support with chunking

### File Structure
```
translator_app/
├── translator_app.py    # Main application
├── config.py           # Configuration settings
├── utils.py            # Utility functions and classes
├── requirements.txt    # Python dependencies
├── run_translator.bat  # Windows launcher
└── README.md          # This file
```

### Key Classes
- `TranslationService`: Handles API calls and fallbacks
- `HistoryManager`: Manages translation history
- `FileProcessor`: Handles file operations
- `Analytics`: Provides usage statistics

## 🔒 Privacy & Security

- **No Data Storage**: All data is stored locally in browser session
- **No API Keys**: Uses free, public APIs
- **No User Tracking**: No personal information collected
- **Secure Connections**: All API calls use HTTPS

## 🐛 Troubleshooting

### Common Issues

**Translation Fails**:
- Check internet connection
- Try different text (some APIs have content restrictions)
- Wait a moment and retry (rate limiting)

**App Won't Start**:
- Ensure Python 3.8+ is installed
- Install requirements: `pip install -r requirements.txt`
- Check for port conflicts (default: 8501)

**Slow Performance**:
- Reduce character limit in settings
- Clear translation history
- Check network connection speed

### Error Messages
- **"Translation failed"**: API temporarily unavailable
- **"Text too long"**: Reduce text length or use file mode
- **"Rate limit exceeded"**: Wait before making more requests

## 🚀 Future Enhancements

### Planned Features
- **Voice Input/Output** - Speech-to-text and text-to-speech
- **Image Translation** - OCR and translate text in images
- **Offline Mode** - Local translation models
- **API Key Support** - Premium translation services
- **Collaboration** - Share translations with teams
- **Mobile App** - Native mobile application

### Contributing
This is an open-source project. Contributions are welcome!

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **MyMemory API** - Primary translation service
- **LibreTranslate** - Open source translation API
- **Streamlit** - Amazing web app framework
- **Community** - Thanks to all users and contributors

---

**Made with ❤️ for the global community**

*Breaking language barriers, one translation at a time.*