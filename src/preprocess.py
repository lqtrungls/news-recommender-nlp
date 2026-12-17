import re
import unicodedata

try:
    from pyvi import ViTokenizer
    HAS_PYVI = True
except ImportError:
    HAS_PYVI = False

# Danh sách từ dừng (stopwords) tiếng Việt cơ bản để tham khảo
VIETNAMESE_STOPWORDS = {
    "và", "là", "của", "có", "cho", "với", "trong", "ở", "các", "những",
    "một", "được", "đã", "sẽ", "đang", "khi", "để", "từ", "về", "này",
    "đó", "như", "nhưng", "hay", "hoặc", "thì", "mà", "cũng", "ra", "vào",
    "lên", "xuống", "đến", "trên", "dưới", "sau", "trước", "nên", "bị", "do"
}


def clean_text(text: str) -> str:
    """Chuẩn hóa Unicode, xóa HTML/URL/ký tự đặc biệt, đưa về chữ thường."""
    if not isinstance(text, str) or not text.strip():
        return ""

    # Chuẩn hóa Unicode NFC cho tiếng Việt
    text = unicodedata.normalize("NFC", text)
    text = text.lower()

    # Xóa thẻ HTML và URL
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"http\S+|www\.\S+", " ", text)

    # Giữ lại chữ cái tiếng Việt, chữ số và khoảng trắng
    text = re.sub(r"[^0-9a-zàáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def preprocess_vietnamese(text: str, use_word_tokenize: bool = True, remove_stopwords: bool = True) -> str:
    """Tiền xử lý hoàn chỉnh cho bài toán gợi ý tin tức."""
    cleaned = clean_text(text)
    if not cleaned:
        return ""

    if use_word_tokenize and HAS_PYVI:
        # ViTokenizer nối từ ghép bằng dấu gạch dưới, ví dụ: "trí_tuệ_nhân_tạo"
        tokenized = ViTokenizer.tokenize(cleaned)
    else:
        tokenized = cleaned

    tokens = tokenized.split()
    if remove_stopwords:
        tokens = [t for t in tokens if t not in VIETNAMESE_STOPWORDS and len(t) > 1]

    return " ".join(tokens)