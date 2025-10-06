# Utility functions for Advanced Translator

import requests
import json
import re
from datetime import datetime
import streamlit as st
from config import TRANSLATION_APIS, DETECTION_API, APP_CONFIG

class TranslationService:
    """Advanced translation service with multiple API support"""
    
    def __init__(self):
        self.apis = TRANSLATION_APIS
        self.detection_api = DETECTION_API
    
    def translate_text(self, text, source_lang, target_lang, api_preference='mymemory'):
        """Translate text with fallback APIs"""
        
        # Try primary API
        result = self._try_mymemory(text, source_lang, target_lang)
        if result:
            return result
        
        # Try fallback API
        result = self._try_libretranslate(text, source_lang, target_lang)
        if result:
            return result
        
        return None
    
    def _try_mymemory(self, text, source_lang, target_lang):
        """MyMemory API translation"""
        try:
            url = self.apis['mymemory']['url']
            params = {
                'q': text,
                'langpair': f"{source_lang}|{target_lang}"
            }
            
            response = requests.get(
                url, 
                params=params, 
                timeout=self.apis['mymemory']['timeout']
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('responseStatus') == 200:
                    return data['responseData']['translatedText']
        except Exception as e:
            st.error(f"MyMemory API error: {str(e)}")
        
        return None
    
    def _try_libretranslate(self, text, source_lang, target_lang):
        """LibreTranslate API translation"""
        try:
            url = self.apis['libretranslate']['url']
            data = {
                'q': text,
                'source': source_lang,
                'target': target_lang,
                'format': 'text'
            }
            
            response = requests.post(
                url, 
                data=data, 
                timeout=self.apis['libretranslate']['timeout']
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('translatedText')
        except Exception as e:
            st.error(f"LibreTranslate API error: {str(e)}")
        
        return None
    
    def detect_language(self, text):
        """Detect language of input text"""
        try:
            url = self.detection_api['url']
            data = {'q': text[:100]}  # Limit text for detection
            
            response = requests.post(
                url, 
                data=data, 
                timeout=self.detection_api['timeout']
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('data', {}).get('detections'):
                    return result['data']['detections'][0]['language']
        except Exception as e:
            st.warning(f"Language detection failed: {str(e)}")
        
        return 'en'  # Default to English
    
    def batch_translate(self, texts, source_lang, target_lang, progress_callback=None):
        """Translate multiple texts with progress tracking"""
        results = []
        total = len(texts)
        
        for i, text in enumerate(texts):
            if text.strip():
                result = self.translate_text(text.strip(), source_lang, target_lang)
                results.append({
                    'original': text.strip(),
                    'translated': result or 'Translation failed',
                    'success': result is not None
                })
            else:
                results.append({
                    'original': text,
                    'translated': text,
                    'success': True
                })
            
            if progress_callback:
                progress_callback((i + 1) / total)
        
        return results

class HistoryManager:
    """Manage translation history and favorites"""
    
    @staticmethod
    def add_to_history(original, translated, source_lang, target_lang):
        """Add translation to history"""
        if 'translation_history' not in st.session_state:
            st.session_state.translation_history = []
        
        entry = {
            'id': len(st.session_state.translation_history),
            'timestamp': datetime.now().isoformat(),
            'original': original,
            'translated': translated,
            'source_lang': source_lang,
            'target_lang': target_lang,
            'character_count': len(original)
        }
        
        st.session_state.translation_history.insert(0, entry)
        
        # Limit history size
        max_items = APP_CONFIG['max_history_items']
        if len(st.session_state.translation_history) > max_items:
            st.session_state.translation_history = st.session_state.translation_history[:max_items]
    
    @staticmethod
    def search_history(query):
        """Search in translation history"""
        if 'translation_history' not in st.session_state:
            return []
        
        query = query.lower()
        results = []
        
        for item in st.session_state.translation_history:
            if (query in item['original'].lower() or 
                query in item['translated'].lower() or
                query in item['source_lang'].lower() or
                query in item['target_lang'].lower()):
                results.append(item)
        
        return results
    
    @staticmethod
    def export_history():
        """Export history as JSON"""
        if 'translation_history' not in st.session_state:
            return None
        
        return json.dumps(st.session_state.translation_history, indent=2)
    
    @staticmethod
    def clear_history():
        """Clear translation history"""
        st.session_state.translation_history = []

class FileProcessor:
    """Handle file operations for translation"""
    
    @staticmethod
    def process_text_file(file_content, max_chars=5000):
        """Process uploaded text file"""
        if len(file_content) > max_chars:
            st.warning(f"File too large. Processing first {max_chars} characters.")
            return file_content[:max_chars]
        
        return file_content
    
    @staticmethod
    def split_text_for_translation(text, chunk_size=1000):
        """Split large text into smaller chunks for translation"""
        # Split by sentences first
        sentences = re.split(r'[.!?]+', text)
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk + sentence) < chunk_size:
                current_chunk += sentence + ". "
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + ". "
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks

class Analytics:
    """Analytics and statistics for the translator"""
    
    @staticmethod
    def get_usage_stats():
        """Get usage statistics"""
        if 'translation_history' not in st.session_state:
            return {
                'total_translations': 0,
                'total_characters': 0,
                'most_used_languages': {},
                'daily_usage': {}
            }
        
        history = st.session_state.translation_history
        
        # Calculate stats
        total_translations = len(history)
        total_characters = sum(item.get('character_count', 0) for item in history)
        
        # Language usage
        lang_usage = {}
        for item in history:
            source = item.get('source_lang', 'Unknown')
            target = item.get('target_lang', 'Unknown')
            lang_usage[source] = lang_usage.get(source, 0) + 1
            lang_usage[target] = lang_usage.get(target, 0) + 1
        
        # Daily usage
        daily_usage = {}
        for item in history:
            date = item.get('timestamp', '').split('T')[0]
            daily_usage[date] = daily_usage.get(date, 0) + 1
        
        return {
            'total_translations': total_translations,
            'total_characters': total_characters,
            'most_used_languages': dict(sorted(lang_usage.items(), key=lambda x: x[1], reverse=True)[:5]),
            'daily_usage': daily_usage
        }
    
    @staticmethod
    def get_language_pairs():
        """Get most common language pairs"""
        if 'translation_history' not in st.session_state:
            return {}
        
        pairs = {}
        for item in st.session_state.translation_history:
            pair = f"{item.get('source_lang', 'Unknown')} → {item.get('target_lang', 'Unknown')}"
            pairs[pair] = pairs.get(pair, 0) + 1
        
        return dict(sorted(pairs.items(), key=lambda x: x[1], reverse=True)[:10])

# Text processing utilities
def clean_text(text):
    """Clean and prepare text for translation"""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove special characters that might cause issues
    text = re.sub(r'[^\w\s\.,!?;:\-\'"()]', '', text)
    return text.strip()

def validate_text_length(text, max_length=5000):
    """Validate text length"""
    if len(text) > max_length:
        return False, f"Text too long. Maximum {max_length} characters allowed."
    return True, "Valid"

def format_timestamp(timestamp_str):
    """Format timestamp for display"""
    try:
        dt = datetime.fromisoformat(timestamp_str)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except:
        return timestamp_str