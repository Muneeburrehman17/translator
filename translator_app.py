import streamlit as st
import requests
import json
import time
from datetime import datetime
import base64
from io import BytesIO
import urllib.parse

# Enhanced language options with more languages
languages = {
    'Auto-Detect': 'auto',
    'English': 'en', 'Urdu': 'ur', 'Arabic': 'ar', 'Spanish': 'es',
    'French': 'fr', 'German': 'de', 'Chinese': 'zh', 'Japanese': 'ja',
    'Hindi': 'hi', 'Russian': 'ru', 'Portuguese': 'pt', 'Italian': 'it',
    'Korean': 'ko', 'Dutch': 'nl', 'Turkish': 'tr', 'Polish': 'pl',
    'Swedish': 'sv', 'Norwegian': 'no', 'Danish': 'da', 'Finnish': 'fi',
    'Greek': 'el', 'Hebrew': 'he', 'Thai': 'th', 'Vietnamese': 'vi',
    'Indonesian': 'id', 'Malay': 'ms', 'Bengali': 'bn', 'Tamil': 'ta'
}

# Initialize session state
if 'translation_history' not in st.session_state:
    st.session_state.translation_history = []
if 'favorites' not in st.session_state:
    st.session_state.favorites = []

def translate_text(text, source_lang, target_lang):
    """Advanced translation with multiple API fallbacks"""
    # Primary API - MyMemory
    try:
        url = "https://api.mymemory.translated.net/get"
        params = {'q': text, 'langpair': f"{source_lang}|{target_lang}"}
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        if data['responseStatus'] == 200:
            return data['responseData']['translatedText']
    except:
        pass
    
    # Fallback API - LibreTranslate (if available)
    try:
        url = "https://libretranslate.de/translate"
        data = {
            'q': text,
            'source': source_lang,
            'target': target_lang,
            'format': 'text'
        }
        response = requests.post(url, data=data, timeout=10)
        result = response.json()
        return result['translatedText']
    except:
        return None

def detect_language(text):
    """Detect language of input text"""
    try:
        url = "https://ws.detectlanguage.com/0.2/detect"
        data = {'q': text}
        response = requests.post(url, data=data, timeout=5)
        result = response.json()
        if result['data']['detections']:
            return result['data']['detections'][0]['language']
    except:
        return 'en'

def save_to_history(original, translated, source_lang, target_lang):
    """Save translation to history"""
    entry = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'original': original,
        'translated': translated,
        'source': source_lang,
        'target': target_lang
    }
    st.session_state.translation_history.insert(0, entry)
    if len(st.session_state.translation_history) > 50:
        st.session_state.translation_history.pop()

def export_history():
    """Export translation history as JSON"""
    if st.session_state.translation_history:
        json_str = json.dumps(st.session_state.translation_history, indent=2)
        b64 = base64.b64encode(json_str.encode()).decode()
        return f"data:application/json;base64,{b64}"
    return None

# Page config
st.set_page_config(
    page_title="Advanced Language Translator",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.main-header {
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    padding: 2rem;
    border-radius: 10px;
    color: white;
    text-align: center;
    margin-bottom: 2rem;
}
.translation-box {
    background: #f8f9fa;
    padding: 1rem;
    border-radius: 8px;
    border-left: 4px solid #007bff;
    margin: 1rem 0;
}
.history-item {
    background: #ffffff;
    padding: 1rem;
    border-radius: 8px;
    border: 1px solid #e9ecef;
    margin: 0.5rem 0;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🌍 Advanced Language Translator</h1>
    <p>Professional translation with history, favorites, and multiple language support</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Translation mode
    mode = st.selectbox(
        "Translation Mode:",
        ["Standard", "Batch Translation", "File Translation"]
    )
    
    # Character limit
    char_limit = st.slider("Character Limit:", 100, 5000, 1000)
    
    # Auto-translate toggle
    auto_translate = st.checkbox("Auto-translate on type", False)
    
    st.markdown("---")
    
    # Statistics
    st.subheader("📊 Statistics")
    st.metric("Total Translations", len(st.session_state.translation_history))
    st.metric("Favorites", len(st.session_state.favorites))
    
    # Export history
    if st.session_state.translation_history:
        download_link = export_history()
        if download_link:
            st.download_button(
                "📥 Export History",
                data=json.dumps(st.session_state.translation_history, indent=2),
                file_name=f"translation_history_{datetime.now().strftime('%Y%m%d')}.json",
                mime="application/json"
            )
    
    # Clear history
    if st.button("🗑️ Clear History"):
        st.session_state.translation_history = []
        st.success("History cleared!")

# Main content
if mode == "Standard":
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Input Text")
        text_input = st.text_area(
            "Enter text to translate:", 
            height=200,
            max_chars=char_limit,
            help=f"Maximum {char_limit} characters"
        )
        
        # Character count
        if text_input:
            st.caption(f"Characters: {len(text_input)}/{char_limit}")
    
    with col2:
        st.subheader("🎯 Translation")
        translation_output = st.empty()
    
    # Language selection
    col3, col4, col5 = st.columns([2, 1, 2])
    
    with col3:
        source_lang = st.selectbox("From:", list(languages.keys()), index=1)
    
    with col4:
        if st.button("🔄", help="Swap languages"):
            # Swap logic would go here
            pass
    
    with col5:
        target_lang = st.selectbox("To:", list(languages.keys()), index=2)
    
    # Translation controls
    col6, col7, col8, col9 = st.columns(4)
    
    with col6:
        translate_btn = st.button("🚀 Translate", type="primary")
    
    with col7:
        if st.button("⭐ Add to Favorites") and 'current_translation' in st.session_state:
            st.session_state.favorites.append(st.session_state.current_translation)
            st.success("Added to favorites!")
    
    with col8:
        if st.button("🔊 Text-to-Speech"):
            st.info("TTS feature would be implemented here")
    
    with col9:
        if st.button("📋 Copy Result"):
            st.info("Copy feature would be implemented here")
    
    # Perform translation
    if translate_btn and text_input:
        if source_lang == target_lang and source_lang != 'Auto-Detect':
            st.warning("Source and target languages are the same!")
        else:
            with st.spinner("Translating..."):
                src_code = languages[source_lang]
                tgt_code = languages[target_lang]
                
                # Auto-detect if needed
                if src_code == 'auto':
                    src_code = detect_language(text_input)
                
                result = translate_text(text_input, src_code, tgt_code)
                
                if result:
                    with translation_output.container():
                        st.markdown(f"""
                        <div class="translation-box">
                            <h4>Translation Result:</h4>
                            <p style="font-size: 1.2em; margin: 0;">{result}</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Save to history
                    save_to_history(text_input, result, source_lang, target_lang)
                    st.session_state.current_translation = {
                        'original': text_input,
                        'translated': result,
                        'source': source_lang,
                        'target': target_lang
                    }
                    
                    st.success("Translation completed!")
                else:
                    st.error("Translation failed. Please try again.")

elif mode == "Batch Translation":
    st.subheader("📚 Batch Translation")
    
    batch_text = st.text_area(
        "Enter multiple lines (one per line):",
        height=300,
        help="Each line will be translated separately"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        batch_source = st.selectbox("From:", list(languages.keys()), key="batch_from")
    with col2:
        batch_target = st.selectbox("To:", list(languages.keys()), key="batch_to")
    
    if st.button("🚀 Translate All", type="primary"):
        if batch_text:
            lines = batch_text.strip().split('\n')
            results = []
            
            progress_bar = st.progress(0)
            for i, line in enumerate(lines):
                if line.strip():
                    result = translate_text(
                        line.strip(), 
                        languages[batch_source], 
                        languages[batch_target]
                    )
                    results.append(f"{line.strip()} → {result or 'Translation failed'}")
                    progress_bar.progress((i + 1) / len(lines))
                    time.sleep(0.1)  # Rate limiting
            
            st.subheader("Results:")
            for result in results:
                st.write(result)

elif mode == "File Translation":
    st.subheader("📄 File Translation")
    
    uploaded_file = st.file_uploader(
        "Choose a text file",
        type=['txt', 'md'],
        help="Upload a text file to translate its contents"
    )
    
    if uploaded_file:
        content = str(uploaded_file.read(), "utf-8")
        st.text_area("File Content:", content, height=200, disabled=True)
        
        col1, col2 = st.columns(2)
        with col1:
            file_source = st.selectbox("From:", list(languages.keys()), key="file_from")
        with col2:
            file_target = st.selectbox("To:", list(languages.keys()), key="file_to")
        
        if st.button("🚀 Translate File", type="primary"):
            with st.spinner("Translating file..."):
                result = translate_text(
                    content, 
                    languages[file_source], 
                    languages[file_target]
                )
                
                if result:
                    st.subheader("Translated Content:")
                    st.text_area("Result:", result, height=300)
                    
                    # Download button
                    st.download_button(
                        "📥 Download Translation",
                        data=result,
                        file_name=f"translated_{uploaded_file.name}",
                        mime="text/plain"
                    )

# Translation History
if st.session_state.translation_history:
    st.markdown("---")
    st.subheader("📚 Translation History")
    
    # Search in history
    search_term = st.text_input("🔍 Search in history:", placeholder="Search translations...")
    
    # Filter history
    filtered_history = st.session_state.translation_history
    if search_term:
        filtered_history = [
            item for item in st.session_state.translation_history
            if search_term.lower() in item['original'].lower() or 
               search_term.lower() in item['translated'].lower()
        ]
    
    # Display history
    for i, item in enumerate(filtered_history[:10]):  # Show last 10
        with st.expander(f"{item['timestamp']} - {item['source']} → {item['target']}"):
            col1, col2 = st.columns(2)
            with col1:
                st.write("**Original:**")
                st.write(item['original'])
            with col2:
                st.write("**Translation:**")
                st.write(item['translated'])

# Quick Actions
st.markdown("---")
st.subheader("⚡ Quick Translations")

col1, col2, col3, col4 = st.columns(4)

quick_phrases = [
    ("Hello", "en", "ur"),
    ("Thank you", "en", "ar"), 
    ("Good morning", "en", "hi"),
    ("How are you?", "en", "es")
]

for i, (phrase, src, tgt) in enumerate(quick_phrases):
    with [col1, col2, col3, col4][i]:
        if st.button(f"{phrase} → {tgt.upper()}"):
            result = translate_text(phrase, src, tgt)
            if result:
                st.success(f"{phrase} → {result}")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>🌍 Advanced Language Translator | Powered by Multiple Translation APIs</p>
    <p>Supports 25+ languages with history, favorites, and batch processing</p>
</div>
""", unsafe_allow_html=True)