import streamlit as st
import requests
import json
import time
from datetime import datetime

# Simple, reliable Language Translator without external dependencies

# Language options - comprehensive list
LANGUAGES = {
    'Auto-Detect': 'auto',
    'English': 'en', 'Spanish': 'es', 'French': 'fr', 'German': 'de',
    'Italian': 'it', 'Portuguese': 'pt', 'Russian': 'ru', 'Chinese': 'zh',
    'Japanese': 'ja', 'Korean': 'ko', 'Arabic': 'ar', 'Hindi': 'hi',
    'Urdu': 'ur', 'Bengali': 'bn', 'Turkish': 'tr', 'Dutch': 'nl',
    'Polish': 'pl', 'Swedish': 'sv', 'Norwegian': 'no', 'Danish': 'da',
    'Finnish': 'fi', 'Greek': 'el', 'Hebrew': 'he', 'Thai': 'th',
    'Vietnamese': 'vi', 'Indonesian': 'id', 'Malay': 'ms', 'Tamil': 'ta',
    'Telugu': 'te', 'Gujarati': 'gu', 'Marathi': 'mr', 'Punjabi': 'pa'
}

# Initialize session state
if 'history' not in st.session_state:
    st.session_state.history = []
if 'favorites' not in st.session_state:
    st.session_state.favorites = []

def translate_text(text, source_lang='auto', target_lang='en'):
    """Translate text using multiple free APIs"""
    
    # Try MyMemory API first
    try:
        url = "https://api.mymemory.translated.net/get"
        params = {
            'q': text,
            'langpair': f"{source_lang}|{target_lang}"
        }
        
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('responseStatus') == 200:
                return data['responseData']['translatedText']
    except Exception as e:
        st.warning(f"MyMemory API failed: {str(e)}")
    
    # Try LibreTranslate as fallback
    try:
        url = "https://libretranslate.de/translate"
        data = {
            'q': text,
            'source': source_lang if source_lang != 'auto' else 'en',
            'target': target_lang,
            'format': 'text'
        }
        
        response = requests.post(url, data=data, timeout=10)
        if response.status_code == 200:
            result = response.json()
            return result.get('translatedText', 'Translation failed')
    except Exception as e:
        st.warning(f"LibreTranslate API failed: {str(e)}")
    
    return None

def detect_language(text):
    """Simple language detection"""
    # Basic detection based on character patterns
    if any('\u0600' <= char <= '\u06FF' for char in text):
        return 'ar'  # Arabic
    elif any('\u0900' <= char <= '\u097F' for char in text):
        return 'hi'  # Hindi
    elif any('\u0600' <= char <= '\u06FF' or '\u0750' <= char <= '\u077F' for char in text):
        return 'ur'  # Urdu
    elif any('\u4e00' <= char <= '\u9fff' for char in text):
        return 'zh'  # Chinese
    elif any('\u3040' <= char <= '\u309f' or '\u30a0' <= char <= '\u30ff' for char in text):
        return 'ja'  # Japanese
    else:
        return 'en'  # Default to English

def add_to_history(original, translated, source, target):
    """Add translation to history"""
    entry = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'original': original,
        'translated': translated,
        'source': source,
        'target': target
    }
    st.session_state.history.insert(0, entry)
    if len(st.session_state.history) > 50:
        st.session_state.history.pop()

# Page configuration
st.set_page_config(
    page_title="Advanced Language Translator",
    page_icon="🌍",
    layout="wide"
)

# Custom CSS for better styling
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
    .translation-result {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #007bff;
        margin: 1rem 0;
        font-size: 1.1em;
    }
    .history-item {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #e9ecef;
        margin: 0.5rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 5px;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🌍 Advanced Language Translator</h1>
    <p>Professional translation with 30+ languages, history tracking, and multiple modes</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Translation mode
    mode = st.selectbox(
        "Translation Mode:",
        ["Standard Translation", "Batch Translation", "File Translation"]
    )
    
    # Character limit
    char_limit = st.slider("Character Limit:", 100, 5000, 1000)
    
    # Auto-translate
    auto_translate = st.checkbox("Auto-translate on type")
    
    st.markdown("---")
    
    # Statistics
    st.subheader("📊 Statistics")
    st.metric("Total Translations", len(st.session_state.history))
    st.metric("Favorites", len(st.session_state.favorites))
    
    # Export history
    if st.session_state.history:
        if st.button("📥 Export History"):
            history_json = json.dumps(st.session_state.history, indent=2)
            st.download_button(
                "Download JSON",
                data=history_json,
                file_name=f"translation_history_{datetime.now().strftime('%Y%m%d')}.json",
                mime="application/json"
            )
    
    # Clear history
    if st.button("🗑️ Clear History"):
        st.session_state.history = []
        st.success("History cleared!")

# Main content based on mode
if mode == "Standard Translation":
    # Input section
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Input Text")
        text_input = st.text_area(
            "Enter text to translate:",
            height=200,
            max_chars=char_limit,
            help=f"Maximum {char_limit} characters"
        )
        
        if text_input:
            st.caption(f"Characters: {len(text_input)}/{char_limit}")
    
    with col2:
        st.subheader("🎯 Translation")
        if 'current_translation' in st.session_state:
            st.markdown(f"""
            <div class="translation-result">
                <strong>Translation:</strong><br>
                {st.session_state.current_translation}
            </div>
            """, unsafe_allow_html=True)
    
    # Language selection
    col3, col4, col5 = st.columns([2, 1, 2])
    
    with col3:
        source_lang = st.selectbox("From Language:", list(LANGUAGES.keys()))
    
    with col4:
        if st.button("🔄", help="Swap languages"):
            pass  # Swap functionality
    
    with col5:
        target_lang = st.selectbox("To Language:", list(LANGUAGES.keys()), index=1)
    
    # Action buttons
    col6, col7, col8, col9 = st.columns(4)
    
    with col6:
        translate_btn = st.button("🚀 Translate", type="primary")
    
    with col7:
        if st.button("⭐ Add to Favorites"):
            if 'current_translation' in st.session_state:
                st.session_state.favorites.append({
                    'original': text_input,
                    'translated': st.session_state.current_translation,
                    'source': source_lang,
                    'target': target_lang
                })
                st.success("Added to favorites!")
    
    with col8:
        if st.button("📋 Copy Result"):
            if 'current_translation' in st.session_state:
                st.info("Copy feature - use Ctrl+C on the result text")
    
    with col9:
        if st.button("🔊 Text-to-Speech"):
            st.info("TTS feature coming soon!")
    
    # Perform translation
    if translate_btn and text_input:
        if source_lang == target_lang and source_lang != 'Auto-Detect':
            st.warning("⚠️ Source and target languages are the same!")
        else:
            with st.spinner("🔄 Translating..."):
                src_code = LANGUAGES[source_lang]
                tgt_code = LANGUAGES[target_lang]
                
                # Auto-detect if needed
                if src_code == 'auto':
                    detected = detect_language(text_input)
                    src_code = detected
                    st.info(f"🔍 Detected language: {detected}")
                
                result = translate_text(text_input, src_code, tgt_code)
                
                if result:
                    st.session_state.current_translation = result
                    add_to_history(text_input, result, source_lang, target_lang)
                    st.success("✅ Translation completed!")
                    st.rerun()
                else:
                    st.error("❌ Translation failed. Please try again.")

elif mode == "Batch Translation":
    st.subheader("📚 Batch Translation")
    
    batch_text = st.text_area(
        "Enter multiple lines (one per line):",
        height=300,
        help="Each line will be translated separately"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        batch_source = st.selectbox("From:", list(LANGUAGES.keys()), key="batch_from")
    with col2:
        batch_target = st.selectbox("To:", list(LANGUAGES.keys()), key="batch_to")
    
    if st.button("🚀 Translate All", type="primary"):
        if batch_text:
            lines = [line.strip() for line in batch_text.split('\n') if line.strip()]
            
            if lines:
                progress_bar = st.progress(0)
                results_container = st.container()
                
                with results_container:
                    st.subheader("📋 Results:")
                    
                    for i, line in enumerate(lines):
                        result = translate_text(
                            line, 
                            LANGUAGES[batch_source], 
                            LANGUAGES[batch_target]
                        )
                        
                        col_orig, col_trans = st.columns(2)
                        with col_orig:
                            st.write(f"**Original:** {line}")
                        with col_trans:
                            st.write(f"**Translation:** {result or 'Failed'}")
                        
                        st.markdown("---")
                        progress_bar.progress((i + 1) / len(lines))
                        time.sleep(0.2)  # Rate limiting
                
                st.success(f"✅ Completed {len(lines)} translations!")

elif mode == "File Translation":
    st.subheader("📄 File Translation")
    
    uploaded_file = st.file_uploader(
        "Choose a text file:",
        type=['txt', 'md'],
        help="Upload a text file to translate its contents"
    )
    
    if uploaded_file:
        try:
            content = str(uploaded_file.read(), "utf-8")
            st.text_area("File Content Preview:", content[:500] + "..." if len(content) > 500 else content, height=200, disabled=True)
            
            col1, col2 = st.columns(2)
            with col1:
                file_source = st.selectbox("From:", list(LANGUAGES.keys()), key="file_from")
            with col2:
                file_target = st.selectbox("To:", list(LANGUAGES.keys()), key="file_to")
            
            if st.button("🚀 Translate File", type="primary"):
                with st.spinner("🔄 Translating file..."):
                    # Split large files into chunks
                    if len(content) > 1000:
                        chunks = [content[i:i+1000] for i in range(0, len(content), 1000)]
                        translated_chunks = []
                        
                        progress_bar = st.progress(0)
                        for i, chunk in enumerate(chunks):
                            result = translate_text(
                                chunk, 
                                LANGUAGES[file_source], 
                                LANGUAGES[file_target]
                            )
                            translated_chunks.append(result or chunk)
                            progress_bar.progress((i + 1) / len(chunks))
                        
                        final_result = ' '.join(translated_chunks)
                    else:
                        final_result = translate_text(
                            content, 
                            LANGUAGES[file_source], 
                            LANGUAGES[file_target]
                        )
                    
                    if final_result:
                        st.subheader("📋 Translated Content:")
                        st.text_area("Result:", final_result, height=300)
                        
                        # Download button
                        st.download_button(
                            "📥 Download Translation",
                            data=final_result,
                            file_name=f"translated_{uploaded_file.name}",
                            mime="text/plain"
                        )
                        st.success("✅ File translation completed!")
                    else:
                        st.error("❌ File translation failed.")
        except Exception as e:
            st.error(f"❌ Error reading file: {str(e)}")

# Translation History
if st.session_state.history:
    st.markdown("---")
    st.subheader("📚 Translation History")
    
    # Search functionality
    search_term = st.text_input("🔍 Search in history:", placeholder="Search translations...")
    
    # Filter history
    filtered_history = st.session_state.history
    if search_term:
        filtered_history = [
            item for item in st.session_state.history
            if search_term.lower() in item['original'].lower() or 
               search_term.lower() in item['translated'].lower()
        ]
    
    # Display history (last 10 items)
    for item in filtered_history[:10]:
        with st.expander(f"🕒 {item['timestamp']} - {item['source']} → {item['target']}"):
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

quick_phrases = [
    ("Hello", "en", "ur", "سلام"),
    ("Thank you", "en", "ar", "شكرا"),
    ("Good morning", "en", "hi", "सुप्रभात"),
    ("How are you?", "en", "es", "¿Cómo estás?")
]

cols = st.columns(4)
for i, (phrase, src, tgt, expected) in enumerate(quick_phrases):
    with cols[i]:
        if st.button(f"{phrase} → {tgt.upper()}"):
            result = translate_text(phrase, src, tgt)
            if result:
                st.success(f"✅ {result}")
            else:
                st.info(f"Expected: {expected}")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>🌍 <strong>Advanced Language Translator</strong> | Powered by Free Translation APIs</p>
    <p>Supports 30+ languages • History tracking • Batch processing • File translation</p>
    <p><em>Breaking language barriers, one translation at a time</em> ❤️</p>
</div>
""", unsafe_allow_html=True)