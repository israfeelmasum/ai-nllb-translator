# main.py with Google Cloud Translation API compatibility and API Key Authentication
import utils.clients
import utils.http_session
import utils.transport
import utils.session
from fastapi import FastAPI, HTTPException, Depends, Query, Request, Header
from fastapi.security import APIKeyHeader
from pydantic import BaseModel
from typing import Optional, Dict, List, Tuple, Any
import os
import logging
import torch
import json
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --- Security Configuration ---
API_KEY = os.getenv("API_SECRET_KEY", "your-secret-key-here-change-in-production")
API_KEY_NAME = "X-API-Key"
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

async def verify_api_key(api_key: str = Depends(api_key_header)):
    """Verify the API key from request headers"""
    if api_key is None:
        logger.warning("Missing API key in request")
        raise HTTPException(
            status_code=401,
            detail="Missing API Key. Please provide an API key in the X-API-Key header."
        )
    if api_key != API_KEY:
        logger.warning(f"Invalid API key attempt: {api_key[:10]}...")
        raise HTTPException(
            status_code=403,
            detail="Invalid API Key. Access denied."
        )
    return api_key

# --- App & CORS ---
app = FastAPI(title="NLLB Translation API (Google Compatible)")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Constants
MODEL_NAME = "facebook/nllb-200-distilled-600M"

# GPU optimization parameters (kept, but batching now manual/lightweight)
GPU_BATCH_SIZE = 8
CPU_BATCH_SIZE = 1

# NLLB language codes - 100 languages
NLLB_LANGUAGE_CODES: Dict[str, str] = {
    "acehnese": "ace_Latn",
    "afrikaans": "afr_Latn",
    "akan": "aka_Latn",
    "albanian": "sqi_Latn",
    "amharic": "amh_Ethi",
    "arabic": "ara_Arab",
    "armenian": "hye_Armn",
    "assamese": "asm_Beng",
    "asturian": "ast_Latn",
    "awadhi": "awa_Deva",
    "azerbaijani": "azj_Latn",
    "bambara": "bam_Latn",
    "basque": "eus_Latn",
    "belarusian": "bel_Cyrl",
    "bengali": "ben_Beng",
    "bhojpuri": "bho_Deva",
    "bosnian": "bos_Latn",
    "bulgarian": "bul_Cyrl",
    "burmese": "mya_Mymr",
    "catalan": "cat_Latn",
    "cebuano": "ceb_Latn",
    "central_kurdish": "ckb_Arab",
    "chinese_simplified": "zho_Hans",
    "chinese_traditional": "zho_Hant",
    "croatian": "hrv_Latn",
    "czech": "ces_Latn",
    "danish": "dan_Latn",
    "dutch": "nld_Latn",
    "dyula": "dyu_Latn",
    "english": "eng_Latn",
    "esperanto": "epo_Latn",
    "estonian": "est_Latn",
    "ewe": "ewe_Latn",
    "filipino": "fil_Latn",
    "finnish": "fin_Latn",
    "french": "fra_Latn",
    "fulah": "ful_Latn",
    "galician": "glg_Latn",
    "georgian": "kat_Geor",
    "german": "deu_Latn",
    "greek": "ell_Grek",
    "guarani": "grn_Latn",
    "gujarati": "guj_Gujr",
    "haitian_creole": "hat_Latn",
    "hausa": "hau_Latn",
    "hebrew": "heb_Hebr",
    "hindi": "hin_Deva",
    "hungarian": "hun_Latn",
    "icelandic": "isl_Latn",
    "igbo": "ibo_Latn",
    "indonesian": "ind_Latn",
    "irish": "gle_Latn",
    "italian": "ita_Latn",
    "japanese": "jpn_Jpan",
    "javanese": "jav_Latn",
    "kannada": "kan_Knda",
    "kazakh": "kaz_Cyrl",
    "khmer": "khm_Khmr",
    "korean": "kor_Hang",
    "lao": "lao_Laoo",
    "latvian": "lav_Latn",
    "lithuanian": "lit_Latn",
    "luxembourgish": "ltz_Latn",
    "macedonian": "mkd_Cyrl",
    "maithili": "mai_Deva",
    "malagasy": "mlg_Latn",
    "malay": "msa_Latn",
    "malayalam": "mal_Mlym",
    "maltese": "mlt_Latn",
    "manipuri": "mni_Beng",
    "marathi": "mar_Deva",
    "mongolian": "mon_Cyrl",
    "nepali": "npi_Deva",
    "northern_sotho": "nso_Latn",
    "norwegian": "nob_Latn",
    "nyanja": "nya_Latn",
    "oriya": "ory_Orya",
    "oromo": "orm_Latn",
    "pashto": "pbt_Arab",
    "persian": "pes_Arab",
    "polish": "pol_Latn",
    "portuguese": "por_Latn",
    "punjabi": "pan_Guru",
    "romanian": "ron_Latn",
    "russian": "rus_Cyrl",
    "scottish_gaelic": "gla_Latn",
    "serbian": "srp_Cyrl",
    "shona": "sna_Latn",
    "sindhi": "snd_Arab",
    "sinhala": "sin_Sinh",
    "slovak": "slk_Latn",
    "slovenian": "slv_Latn",
    "somali": "som_Latn",
    "spanish": "spa_Latn",
    "swahili": "swh_Latn",
    "swedish": "swe_Latn",
    "tamil": "tam_Taml",
    "telugu": "tel_Telu",
    "thai": "tha_Thai",
    "turkish": "tur_Latn",
    "ukrainian": "ukr_Cyrl",
    "urdu": "urd_Arab",
    "uzbek": "uzn_Latn",
    "vietnamese": "vie_Latn",
    "welsh": "cym_Latn",
    "wolof": "wol_Latn",
    "yoruba": "yor_Latn",
    "zulu": "zul_Latn"
}

# Create Google-compatible language codes (ISO-639)
ISO_TO_NLLB: Dict[str, str] = {
    "af": "afr_Latn", "sq": "sqi_Latn", "am": "amh_Ethi", "ar": "ara_Arab", "hy": "hye_Armn",
    "as": "asm_Beng", "az": "azj_Latn", "eu": "eus_Latn", "be": "bel_Cyrl", "bn": "ben_Beng",
    "bs": "bos_Latn", "bg": "bul_Cyrl", "my": "mya_Mymr", "ca": "cat_Latn", "ceb": "ceb_Latn",
    "zh": "zho_Hans", "zh-CN": "zho_Hans", "zh-TW": "zho_Hant", "hr": "hrv_Latn", "cs": "ces_Latn",
    "da": "dan_Latn", "nl": "nld_Latn", "en": "eng_Latn", "eo": "epo_Latn", "et": "est_Latn",
    "fil": "fil_Latn", "fi": "fin_Latn", "fr": "fra_Latn", "gl": "glg_Latn", "ka": "kat_Geor",
    "de": "deu_Latn", "el": "ell_Grek", "gu": "guj_Gujr", "ht": "hat_Latn", "ha": "hau_Latn",
    "he": "heb_Hebr", "iw": "heb_Hebr", "hi": "hin_Deva", "hu": "hun_Latn", "is": "isl_Latn",
    "ig": "ibo_Latn", "id": "ind_Latn", "ga": "gle_Latn", "it": "ita_Latn", "ja": "jpn_Jpan",
    "jv": "jav_Latn", "kn": "kan_Knda", "kk": "kaz_Cyrl", "km": "khm_Khmr", "ko": "kor_Hang",
    "lo": "lao_Laoo", "lv": "lav_Latn", "lt": "lit_Latn", "lb": "ltz_Latn", "mk": "mkd_Cyrl",
    "mg": "mlg_Latn", "ms": "msa_Latn", "ml": "mal_Mlym", "mt": "mlt_Latn", "mr": "mar_Deva",
    "mn": "mon_Cyrl", "ne": "npi_Deva", "no": "nob_Latn", "or": "ory_Orya", "ps": "pbt_Arab",
    "fa": "pes_Arab", "pl": "pol_Latn", "pt": "por_Latn", "pa": "pan_Guru", "ro": "ron_Latn",
    "ru": "rus_Cyrl", "gd": "gla_Latn", "sr": "srp_Cyrl", "sn": "sna_Latn", "sd": "snd_Arab",
    "si": "sin_Sinh", "sk": "slk_Latn", "sl": "slv_Latn", "so": "som_Latn", "es": "spa_Latn",
    "sw": "swh_Latn", "sv": "swe_Latn", "ta": "tam_Taml", "te": "tel_Telu", "th": "tha_Thai",
    "tr": "tur_Latn", "uk": "ukr_Cyrl", "ur": "urd_Arab", "uz": "uzn_Latn", "vi": "vie_Latn",
    "cy": "cym_Latn", "yi": "heb_Hebr", "yo": "yor_Latn", "zu": "zul_Latn",
}
NLLB_TO_ISO: Dict[str, str] = {v: k for k, v in ISO_TO_NLLB.items()}
for nllb_code, iso_code in list(NLLB_TO_ISO.items()):
    if iso_code == "zh-CN":
        NLLB_TO_ISO[nllb_code] = "zh"

# RTL languages
RTL_LANGUAGES = ["ara_Arab", "heb_Hebr", "urd_Arab", "pes_Arab", "snd_Arab", "pbt_Arab", "ckb_Arab"]

# Map scripts to language codes (preserve original functionality)
SCRIPT_TO_LANGUAGE = {
    'Latin': "eng_Latn",
    'Devanagari': "hin_Deva",
    'Bengali': "ben_Beng",
    'Arabic': "ara_Arab",
    'Cyrillic': "rus_Cyrl",
    'CJK': "zho_Hans",
    'Hangul': "kor_Hang",
    'Japanese': "jpn_Jpan",
    'Thai': "tha_Thai",
    'Greek': "ell_Grek",
    'Hebrew': "heb_Hebr",
    'Tamil': "tam_Taml",
    'Telugu': "tel_Telu",
    'Kannada': "kan_Knda",
    'Malayalam': "mal_Mlym",
    'Gujarati': "guj_Gujr",
    'Gurmukhi': "pan_Guru",
    'Georgian': "kat_Geor",
    'Armenian': "hye_Armn",
    'Sinhala': "sin_Sinh",
    'Khmer': "khm_Khmr",
    'Lao': "lao_Laoo",
    'Myanmar': "mya_Mymr",
    'Ethiopic': "amh_Ethi",
    'Oriya': "ory_Orya",
}

# Latin script language patterns (preserved)
LATIN_LANGUAGE_PATTERNS = [
    ("spa_Latn", "áéíóúüñ¿¡", 0.02),
    ("fra_Latn", "àâçéèêëîïôùûü", 0.02),
    ("deu_Latn", "äöüß", 0.02),
    ("ita_Latn", "àèéìíîòóùú", 0.02),
    ("por_Latn", "áàâãçéêíóôõú", 0.02),
    ("tur_Latn", "ğıöüşç", 0.02),
    ("nld_Latn", "àáèéêëïíìîóôöòúü", 0.02),
    ("ron_Latn", "ăâîșț", 0.02),
    ("pol_Latn", "ąćęłńóśźż", 0.02),
    ("ces_Latn", "áčďéěíňóřšťúůýž", 0.02),
    ("vie_Latn", "ăâáàạảãđéèẻẽẹêếềểễệôốồổỗộơớờởỡợưứừửữự", 0.02),
]

# --- Pydantic models ---
class TranslationRequest(BaseModel):
    text: str
    source_lang: Optional[str] = None
    target_lang: str

class DetectionRequest(BaseModel):
    text: str

class TranslateToRequest(BaseModel):
    text: str
    source_lang: Optional[str] = None

class TranslationResponse(BaseModel):
    translated_text: str
    detected_language: Optional[str] = None
    source_lang: str
    target_lang: str
    source_lang_iso: Optional[str] = None
    target_lang_iso: Optional[str] = None
    detected_language_iso: Optional[str] = None

class DetectionResponse(BaseModel):
    detected_language: str
    confidence: float

class ISODetectionResponse(BaseModel):
    language_code: str
    script_code: Optional[str] = None
    full_code: str
    confidence: float

class LanguagesResponse(BaseModel):
    languages: Dict[str, str]

# Google-compatible models (kept)
class GoogleTranslateRequest(BaseModel):
    q: str
    target: str
    source: Optional[str] = None
    format: Optional[str] = "text"
    model: Optional[str] = None

class GoogleTranslateResponse(BaseModel):
    data: Dict[str, Any]

class GoogleDetectRequest(BaseModel):
    q: List[str]

class GoogleLanguagesRequest(BaseModel):
    target: Optional[str] = None

# --- Helpers ---
def get_optimized_translation_params(is_rtl=False, use_gpu=False) -> Dict[str, Any]:
    """
    Optimized generation params (NO use_fp16 here).
    """
    params: Dict[str, Any] = {
        "max_new_tokens": 400,
    }
    if is_rtl:
        params["max_new_tokens"] = 600
        params["num_beams"] = 5
        params["no_repeat_ngram_size"] = 2
    # Batch size remains informative; actual batching is manual/loop-based here.
    params["batch_size"] = GPU_BATCH_SIZE if use_gpu else CPU_BATCH_SIZE
    return params

def detect_language(text: str) -> Tuple[str, float]:
    """
    Script-based heuristic detection retained from your original.
    Returns (NLLB_code, confidence)
    """
    if not text or len(text.strip()) == 0:
        return "eng_Latn", 0.0

    script_counts = {
        'Latin': 0, 'Devanagari': 0, 'Bengali': 0, 'Arabic': 0, 'Cyrillic': 0,
        'CJK': 0, 'Hangul': 0, 'Japanese': 0, 'Thai': 0, 'Greek': 0, 'Hebrew': 0,
        'Tamil': 0, 'Telugu': 0, 'Kannada': 0, 'Malayalam': 0, 'Gujarati': 0,
        'Gurmukhi': 0, 'Georgian': 0, 'Armenian': 0, 'Sinhala': 0, 'Khmer': 0,
        'Lao': 0, 'Myanmar': 0, 'Ethiopic': 0, 'Oriya': 0, 'Other': 0
    }
    latin_char_counts = {code: 0 for code, _, _ in LATIN_LANGUAGE_PATTERNS}
    total_chars = 0
    latin_chars = 0

    for char in text:
        if char.isspace():
            continue
        total_chars += 1
        code_point = ord(char)

        if (0x0041 <= code_point <= 0x007A) or (0x00C0 <= code_point <= 0x024F):
            script_counts['Latin'] += 1
            latin_chars += 1
            for lang_code, chars, _ in LATIN_LANGUAGE_PATTERNS:
                if char in chars:
                    latin_char_counts[lang_code] += 1
        elif 0x0900 <= code_point <= 0x097F:
            script_counts['Devanagari'] += 1
        elif 0x0980 <= code_point <= 0x09FF:
            script_counts['Bengali'] += 1
        elif 0x0600 <= code_point <= 0x06FF or 0x0750 <= code_point <= 0x077F:
            script_counts['Arabic'] += 1
        elif 0x0400 <= code_point <= 0x04FF:
            script_counts['Cyrillic'] += 1
        elif 0x4E00 <= code_point <= 0x9FFF:
            script_counts['CJK'] += 1
        elif 0x3040 <= code_point <= 0x30FF:
            script_counts['Japanese'] += 1
        elif 0xAC00 <= code_point <= 0xD7A3:
            script_counts['Hangul'] += 1
        elif 0x0E00 <= code_point <= 0x0E7F:
            script_counts['Thai'] += 1
        elif 0x0370 <= code_point <= 0x03FF:
            script_counts['Greek'] += 1
        elif 0x0590 <= code_point <= 0x05FF:
            script_counts['Hebrew'] += 1
        elif 0x0B80 <= code_point <= 0x0BFF:
            script_counts['Tamil'] += 1
        elif 0x0C00 <= code_point <= 0x0C7F:
            script_counts['Telugu'] += 1
        elif 0x0C80 <= code_point <= 0x0CFF:
            script_counts['Kannada'] += 1
        elif 0x0D00 <= code_point <= 0x0D7F:
            script_counts['Malayalam'] += 1
        elif 0x0A80 <= code_point <= 0x0AFF:
            script_counts['Gujarati'] += 1
        elif 0x0A00 <= code_point <= 0x0A7F:
            script_counts['Gurmukhi'] += 1
        elif 0x10A0 <= code_point <= 0x10FF:
            script_counts['Georgian'] += 1
        elif 0x0530 <= code_point <= 0x058F:
            script_counts['Armenian'] += 1
        elif 0x0D80 <= code_point <= 0x0DFF:
            script_counts['Sinhala'] += 1
        elif 0x1780 <= code_point <= 0x17FF:
            script_counts['Khmer'] += 1
        elif 0x0E80 <= code_point <= 0x0EFF:
            script_counts['Lao'] += 1
        elif 0x1000 <= code_point <= 0x109F:
            script_counts['Myanmar'] += 1
        elif 0x1200 <= code_point <= 0x137F:
            script_counts['Ethiopic'] += 1
        elif 0x0B00 <= code_point <= 0x0B7F:
            script_counts['Oriya'] += 1
        else:
            script_counts['Other'] += 1

    if total_chars == 0:
        return "eng_Latn", 0.0

    dominant_script = max(script_counts, key=script_counts.get)
    script_char_count = script_counts[dominant_script]
    script_confidence = script_char_count / total_chars

    if dominant_script == 'Latin' and latin_chars > 0:
        for lang_code, _, threshold in LATIN_LANGUAGE_PATTERNS:
            if latin_char_counts[lang_code] / max(latin_chars, 1) >= threshold:
                return lang_code, (latin_char_counts[lang_code] / latin_chars)
        return "eng_Latn", script_confidence

    if dominant_script in SCRIPT_TO_LANGUAGE:
        return SCRIPT_TO_LANGUAGE[dominant_script], script_confidence

    return "eng_Latn", 0.0

def get_language_code(language_name: str) -> str:
    language_name = language_name.lower()
    if language_name in NLLB_LANGUAGE_CODES:
        return NLLB_LANGUAGE_CODES[language_name]
    if language_name in NLLB_LANGUAGE_CODES.values():
        return language_name
    if language_name in ISO_TO_NLLB:
        return ISO_TO_NLLB[language_name]
    return "eng_Latn"

def iso_to_nllb_code(iso_code: str) -> str:
    return ISO_TO_NLLB.get(iso_code, "eng_Latn")

def nllb_to_iso_code(nllb_code: str) -> str:
    return NLLB_TO_ISO.get(nllb_code, "en")

# --- Model lifecycle using lifespan (replaces deprecated on_event) ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Initialize tokenizer/model once, store on app.state, and clean up on shutdown.
    """
    try:
        if torch.cuda.is_available():
            device = "cuda"
            device_index = 0
            dtype = torch.float16
            logger.info(f"GPU detected! Using CUDA device: {torch.cuda.get_device_name(device_index)}")
        else:
            device = "cpu"
            device_index = -1
            dtype = torch.float32
            logger.info("No GPU detected. Using CPU for inference.")

        logger.info("Loading NLLB model and tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME, torch_dtype=dtype)
        model = model.to(device)

        app.state.tokenizer = tokenizer
        app.state.model = model
        app.state.device = device
        app.state.dtype = dtype
        app.state.device_index = device_index

        logger.info(f"NLLB model loaded successfully on device: {device}!")
        logger.info(f"API Key Authentication enabled. Use header '{API_KEY_NAME}' with your secret key.")
        yield
    finally:
        # Explicit cleanup if desired
        if hasattr(app.state, "model"):
            del app.state.model
        if hasattr(app.state, "tokenizer"):
            del app.state.tokenizer

app.router.lifespan_context = lifespan

# --- Translation core (NLLB-correct) ---
def nllb_translate(
    tokenizer: AutoTokenizer,
    model: AutoModelForSeq2SeqLM,
    text: str,
    src_lang: str,
    tgt_lang: str,
    device: str = "cpu",
    max_new_tokens: int = 400,
    num_beams: Optional[int] = None,
    no_repeat_ngram_size: Optional[int] = None,
) -> str:
    """
    Correct NLLB usage:
      - set tokenizer.src_lang
      - set forced_bos_token_id to target
      - generate()
    """
    tokenizer.src_lang = src_lang
    inputs = tokenizer(text, return_tensors="pt")
    if device == "cuda":
        inputs = {k: v.to(device) for k, v in inputs.items()}

    forced_bos_token_id = tokenizer.convert_tokens_to_ids(tgt_lang)
    gen_kwargs: Dict[str, Any] = {
        "forced_bos_token_id": forced_bos_token_id,
        "max_new_tokens": max_new_tokens,
    }
    if num_beams is not None:
        gen_kwargs["num_beams"] = num_beams
    if no_repeat_ngram_size is not None:
        gen_kwargs["no_repeat_ngram_size"] = no_repeat_ngram_size

    outputs = model.generate(**inputs, **gen_kwargs)
    return tokenizer.batch_decode(outputs, skip_special_tokens=True)[0]

# --- API endpoints ---
@app.get("/")
async def root(api_key: str = Depends(verify_api_key)):
    return {
        "message": "NLLB Translation API (Google Compatible) - Supporting 100 languages",
        "authentication": "API Key required",
        "header": API_KEY_NAME
    }

#################################
# Original NLLB API Endpoints  #
#################################

@app.get("/languages")
async def get_languages(api_key: str = Depends(verify_api_key)):
    return {"languages": NLLB_LANGUAGE_CODES}

@app.post("/translate", response_model=TranslationResponse)
async def translate(request: TranslationRequest, http_request: Request, api_key: str = Depends(verify_api_key)):
    app_state = http_request.app.state
    tokenizer = getattr(app_state, "tokenizer", None)
    model = getattr(app_state, "model", None)
    device = getattr(app_state, "device", "cpu")

    if tokenizer is None or model is None:
        raise HTTPException(status_code=503, detail="Translation model not loaded")

    try:
        source_lang = None
        detected_language = None

        if request.source_lang:
            source_lang = ISO_TO_NLLB.get(request.source_lang, get_language_code(request.source_lang))
        else:
            detected_language, confidence = detect_language(request.text)
            source_lang = detected_language
            logger.info(f"Detected language: {detected_language} with confidence: {confidence}")

        target_lang = ISO_TO_NLLB.get(request.target_lang, get_language_code(request.target_lang))

        if not request.text or len(request.text.strip()) == 0:
            source_lang_iso = nllb_to_iso_code(source_lang)
            target_lang_iso = nllb_to_iso_code(target_lang)
            detected_language_iso = nllb_to_iso_code(detected_language) if detected_language else None
            return TranslationResponse(
                translated_text="",
                detected_language=None if request.source_lang else detected_language,
                source_lang=source_lang,
                target_lang=target_lang,
                source_lang_iso=source_lang_iso,
                target_lang_iso=target_lang_iso,
                detected_language_iso=detected_language_iso if detected_language else None
            )

        is_rtl = target_lang in RTL_LANGUAGES
        use_gpu = (device == "cuda")
        params = get_optimized_translation_params(is_rtl, use_gpu)

        translation = nllb_translate(
            tokenizer, model, request.text, source_lang, target_lang, device=device,
            max_new_tokens=params.get("max_new_tokens", 400),
            num_beams=params.get("num_beams"),
            no_repeat_ngram_size=params.get("no_repeat_ngram_size"),
        )

        if not translation and request.text.strip():
            logger.error(f"Empty translation result for: {request.text[:100]}...")
            raise HTTPException(
                status_code=500,
                detail="Translation failed: empty result. Try with a shorter text or different language pair."
            )

        source_lang_iso = nllb_to_iso_code(source_lang)
        target_lang_iso = nllb_to_iso_code(target_lang)
        detected_language_iso = nllb_to_iso_code(detected_language) if detected_language else None

        return TranslationResponse(
            translated_text=translation,
            detected_language=None if request.source_lang else detected_language,
            source_lang=source_lang,
            target_lang=target_lang,
            source_lang_iso=source_lang_iso,
            target_lang_iso=target_lang_iso,
            detected_language_iso=detected_language_iso if detected_language else None
        )
    except Exception as e:
        logger.error(f"Translation error: {e}")
        raise HTTPException(status_code=500, detail=f"Translation error: {str(e)}")

@app.post("/translate-to/{language}", response_model=TranslationResponse)
async def translate_to(language: str, request: TranslateToRequest, http_request: Request, api_key: str = Depends(verify_api_key)):
    app_state = http_request.app.state
    tokenizer = getattr(app_state, "tokenizer", None)
    model = getattr(app_state, "model", None)
    device = getattr(app_state, "device", "cpu")

    if tokenizer is None or model is None:
        raise HTTPException(status_code=503, detail="Translation model not loaded")

    try:
        target_lang = ISO_TO_NLLB.get(language, get_language_code(language))

        source_lang = None
        detected_language = None
        if request.source_lang:
            source_lang = ISO_TO_NLLB.get(request.source_lang, get_language_code(request.source_lang))
        else:
            detected_language, confidence = detect_language(request.text)
            source_lang = detected_language
            logger.info(f"Detected language: {detected_language} with confidence: {confidence}")

        if not request.text or len(request.text.strip()) == 0:
            source_lang_iso = nllb_to_iso_code(source_lang)
            target_lang_iso = nllb_to_iso_code(target_lang)
            detected_language_iso = nllb_to_iso_code(detected_language) if detected_language else None
            return TranslationResponse(
                translated_text="",
                detected_language=None if request.source_lang else detected_language,
                source_lang=source_lang,
                target_lang=target_lang,
                source_lang_iso=source_lang_iso,
                target_lang_iso=target_lang_iso,
                detected_language_iso=detected_language_iso if detected_language else None
            )

        is_rtl = target_lang in RTL_LANGUAGES
        use_gpu = (device == "cuda")
        params = get_optimized_translation_params(is_rtl, use_gpu)

        translation = nllb_translate(
            tokenizer, model, request.text, source_lang, target_lang, device=device,
            max_new_tokens=params.get("max_new_tokens", 400),
            num_beams=params.get("num_beams"),
            no_repeat_ngram_size=params.get("no_repeat_ngram_size"),
        )

        if not translation and request.text.strip():
            logger.error(f"Empty translation result for: {request.text[:100]}...")
            raise HTTPException(
                status_code=500,
                detail="Translation failed: empty result. Try with a shorter text or different language pair."
            )

        source_lang_iso = nllb_to_iso_code(source_lang)
        target_lang_iso = nllb_to_iso_code(target_lang)
        detected_language_iso = nllb_to_iso_code(detected_language) if detected_language else None

        return TranslationResponse(
            translated_text=translation,
            detected_language=None if request.source_lang else detected_language,
            source_lang=source_lang,
            target_lang=target_lang,
            source_lang_iso=source_lang_iso,
            target_lang_iso=target_lang_iso,
            detected_language_iso=detected_language_iso if detected_language else None
        )
    except Exception as e:
        logger.error(f"Translation error: {e}")
        raise HTTPException(status_code=500, detail=f"Translation error: {str(e)}")

@app.post("/detect-language", response_model=DetectionResponse)
async def detect_language_endpoint(request: DetectionRequest, api_key: str = Depends(verify_api_key)):
    try:
        lang_code, confidence = detect_language(request.text)
        return DetectionResponse(detected_language=lang_code, confidence=confidence)
    except Exception as e:
        logger.error(f"Language detection error: {e}")
        raise HTTPException(status_code=500, detail=f"Language detection error: {str(e)}")

@app.post("/detect-language-iso", response_model=ISODetectionResponse)
async def detect_language_iso_endpoint(request: DetectionRequest, api_key: str = Depends(verify_api_key)):
    try:
        nllb_lang_code, confidence = detect_language(request.text)
        iso_lang_code = nllb_to_iso_code(nllb_lang_code)
        script_code = None
        if "_" in nllb_lang_code:
            script_code = nllb_lang_code.split("_")[1]
        logger.info(f"Detected language: NLLB={nllb_lang_code}, ISO={iso_lang_code}, Script={script_code} with confidence: {confidence}")
        return ISODetectionResponse(
            language_code=iso_lang_code,
            script_code=script_code,
            full_code=nllb_lang_code,
            confidence=confidence
        )
    except Exception as e:
        logger.error(f"Language detection error: {e}")
        raise HTTPException(status_code=500, detail=f"Language detection error: {str(e)}")

#################################
# Google Translation API Endpoints #
#################################

@app.get("/language/translate/v2/languages")
async def google_get_languages(target: Optional[str] = None, api_key: str = Depends(verify_api_key)):
    languages = []
    for iso_code, nllb_code in ISO_TO_NLLB.items():
        if iso_code in ["zh-TW", "iw"]:
            continue
        language_entry = {"language": iso_code}
        languages.append(language_entry)
    return {"data": {"languages": languages}}

@app.post("/language/translate/v2/detect")
async def google_detect_language(request: Request, api_key: str = Depends(verify_api_key)):
    try:
        content_type = request.headers.get("Content-Type", "")
        if "application/json" in content_type:
            data = await request.json()
            query_texts = data.get("q", [])
            if isinstance(query_texts, str):
                query_texts = [query_texts]
        else:
            form = await request.form()
            query_texts = form.getall("q")

        if not query_texts:
            raise HTTPException(status_code=400, detail="No text provided for detection")

        detections = []
        for text in query_texts:
            nllb_lang_code, confidence = detect_language(text)
            iso_lang_code = nllb_to_iso_code(nllb_lang_code)
            detections.append({
                "language": iso_lang_code,
                "isReliable": confidence > 0.7,
                "confidence": confidence,
            })

        return {"data": {"detections": [detections]}}
    except Exception as e:
        logger.error(f"Google language detection error: {e}")
        raise HTTPException(status_code=500, detail=f"Language detection error: {str(e)}")

@app.post("/language/translate/v2")
async def google_translate(request: Request, api_key: str = Depends(verify_api_key)):
    app_state = request.app.state
    tokenizer = getattr(app_state, "tokenizer", None)
    model = getattr(app_state, "model", None)
    device = getattr(app_state, "device", "cpu")

    if tokenizer is None or model is None:
        raise HTTPException(status_code=503, detail="Translation model not loaded")

    try:
        content_type = request.headers.get("Content-Type", "")
        query_texts: List[str] = []
        target_lang: Optional[str] = None
        source_lang: Optional[str] = None
        format_type = "text"
        model_name = None

        if "application/json" in content_type:
            data = await request.json()
            query_texts = data.get("q", [])
            if isinstance(query_texts, str):
                query_texts = [query_texts]
            target_lang = data.get("target")
            source_lang = data.get("source")
            format_type = data.get("format", "text")
            model_name = data.get("model")
        else:
            form = await request.form()
            query_texts = form.getall("q")
            target_lang = form.get("target")
            source_lang = form.get("source")
            format_type = form.get("format", "text")
            model_name = form.get("model")

        if not query_texts:
            raise HTTPException(status_code=400, detail="No text provided for translation")
        if not target_lang:
            raise HTTPException(status_code=400, detail="Target language must be specified")

        nllb_target_lang = iso_to_nllb_code(target_lang)
        translations: List[str] = []
        detected_languages: List[Optional[str]] = []

        is_rtl = nllb_target_lang in RTL_LANGUAGES
        use_gpu = (device == "cuda")
        params = get_optimized_translation_params(is_rtl, use_gpu)

        for text in query_texts:
            if not text or len(text.strip()) == 0:
                translations.append("")
                detected_languages.append(None if source_lang else None)
                continue

            if source_lang:
                nllb_source_lang = iso_to_nllb_code(source_lang)
            else:
                detected_nllb_lang, confidence = detect_language(text)
                nllb_source_lang = detected_nllb_lang
                detected_languages.append(nllb_to_iso_code(detected_nllb_lang))
                logger.info(f"Detected language: {detected_nllb_lang} with confidence: {confidence}")

            translation = nllb_translate(
                tokenizer, model, text, nllb_source_lang, nllb_target_lang, device=device,
                max_new_tokens=params.get("max_new_tokens", 400),
                num_beams=params.get("num_beams"),
                no_repeat_ngram_size=params.get("no_repeat_ngram_size"),
            )
            translations.append(translation)

        translation_objects = []
        for i, translation in enumerate(translations):
            translation_obj = {
                "translatedText": translation,
                "model": model_name or "nllb-200-distilled-600M"
            }
            if not source_lang and len(detected_languages) > i and detected_languages[i]:
                translation_obj["detectedSourceLanguage"] = detected_languages[i]
            translation_objects.append(translation_obj)

        return {"data": {"translations": translation_objects}}
    except Exception as e:
        logger.error(f"Google translation error: {e}")
        raise HTTPException(status_code=500, detail=f"Translation error: {str(e)}")

# Google Cloud Translation API v3
@app.post("/v3/projects/{project_id}/locations/{location}:translateText")
async def google_v3_translate(project_id: str, location: str, request: Request, api_key: str = Depends(verify_api_key)):
    app_state = request.app.state
    tokenizer = getattr(app_state, "tokenizer", None)
    model = getattr(app_state, "model", None)
    device = getattr(app_state, "device", "cpu")

    if tokenizer is None or model is None:
        raise HTTPException(status_code=503, detail="Translation model not loaded")

    try:
        data = await request.json()
        contents = data.get("contents", [])
        if not contents:
            raise HTTPException(status_code=400, detail="No text provided for translation")

        target_language_code = data.get("targetLanguageCode")
        if not target_language_code:
            raise HTTPException(status_code=400, detail="Target language must be specified")

        source_language_code = data.get("sourceLanguageCode")
        mime_type = data.get("mimeType", "text/plain")

        nllb_target_lang = iso_to_nllb_code(target_language_code)
        translations = []

        is_rtl = nllb_target_lang in RTL_LANGUAGES
        use_gpu = (device == "cuda")
        params = get_optimized_translation_params(is_rtl, use_gpu)

        for text in contents:
            if not text or len(text.strip()) == 0:
                translations.append({
                    "translatedText": "",
                    "model": f"projects/{project_id}/locations/{location}/models/general/nllb-200-distilled-600M"
                })
                continue

            if source_language_code:
                nllb_source_lang = iso_to_nllb_code(source_language_code)
                detected_source = None
            else:
                detected_nllb_lang, confidence = detect_language(text)
                nllb_source_lang = detected_nllb_lang
                detected_source = nllb_to_iso_code(detected_nllb_lang)
                logger.info(f"Detected language: {detected_nllb_lang} with confidence: {confidence}")

            translation = nllb_translate(
                tokenizer, model, text, nllb_source_lang, nllb_target_lang, device=device,
                max_new_tokens=params.get("max_new_tokens", 400),
                num_beams=params.get("num_beams"),
                no_repeat_ngram_size=params.get("no_repeat_ngram_size"),
            )

            translation_obj = {
                "translatedText": translation,
                "model": f"projects/{project_id}/locations/{location}/models/general/nllb-200-distilled-600M"
            }
            if detected_source:
                translation_obj["detectedLanguageCode"] = detected_source
            translations.append(translation_obj)

        return {"translations": translations}
    except Exception as e:
        logger.error(f"Google v3 translation error: {e}")
        raise HTTPException(status_code=500, detail=f"Translation error: {str(e)}")

@app.post("/v3/projects/{project_id}/locations/{location}:detectLanguage")
async def google_v3_detect_language(project_id: str, location: str, request: Request, api_key: str = Depends(verify_api_key)):
    try:
        data = await request.json()
        content = data.get("content")
        if not content:
            raise HTTPException(status_code=400, detail="No text provided for detection")

        mime_type = data.get("mimeType", "text/plain")
        nllb_lang_code, confidence = detect_language(content)
        iso_lang_code = nllb_to_iso_code(nllb_lang_code)

        return {"languages": [{"languageCode": iso_lang_code, "confidence": confidence}]}
    except Exception as e:
        logger.error(f"Google v3 language detection error: {e}")
        raise HTTPException(status_code=500, detail=f"Language detection error: {str(e)}")

@app.get("/v3/projects/{project_id}/locations/{location}/supportedLanguages")
async def google_v3_get_supported_languages(project_id: str, location: str, display_language_code: Optional[str] = None, api_key: str = Depends(verify_api_key)):
    languages = []
    for iso_code, nllb_code in ISO_TO_NLLB.items():
        if iso_code in ["zh-TW", "iw"]:
            continue
        language_obj = {"languageCode": iso_code, "supportSource": True, "supportTarget": True}
        languages.append(language_obj)
    return {"languages": languages}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)