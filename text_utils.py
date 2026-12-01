import re
import unicodedata
from pathlib import Path

import emoji

#danh sách tên trường được sinh từ tập train 
FIELD_FILE = Path(__file__).parent / "resources" / "field_names.txt"
FIELD_NAMES = sorted(FIELD_FILE.read_text(encoding="utf-8").splitlines(), key=len, reverse=True)

# NGỒI TÌM TEENCODE CHO TAOOOOOOO
TEENCODE = {
    "ko": "không", "k": "không", "kh": "không", "hok": "không", "hông": "không",
    "dc": "được", "đc": "được", "sp": "sản phẩm", "mn": "mọi người",
    "tks": "cảm ơn", "thanks": "cảm ơn", "j": "gì", "vs": "với",
    "bt": "bình thường", "oke": "ok", "okela": "ok",
}


def emoji_to_word(text):
    # Thư viện emoji tự nhận ra tất cả emoji
    return emoji.replace_emoji(
        text, replace=lambda e, data: " emo_" + data["en"].strip(":").replace("-", "_").lower() + " ")


def clean_text(text):
    text = unicodedata.normalize("NFC", str(text))      # thống nhất cách gõ dấu
    text = text.lower()                                  # chữ thường
    for name in FIELD_NAMES:                             # bỏ tên trường mẫu, giữ giá trị
        if name:
            text = text.replace(name + ":", " ")
    text = re.sub(r"http\S+|www\.\S+", " ", text)        # bỏ đường link
    text = emoji_to_word(text)                           # emoji -> từ
    text = re.sub(r"(\w)\1{2,}", r"\1", text)            # "đẹppppp" -> "đẹp"
    text = re.sub(r"[^\w\s]", " ", text)                 # bỏ dấu câu, ký tự lạ
    words = [TEENCODE.get(w, w) for w in text.split()]   # sửa teencode
    return " ".join(words)