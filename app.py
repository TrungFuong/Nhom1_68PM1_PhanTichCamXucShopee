from pathlib import Path

import gradio as gr
import pandas as pd
import joblib

from text_utils import clean_text

ROOT = Path(__file__).parent
model =  joblib.load(ROOT / "models" / "best_model.joblib")
examples = pd.read_csv(ROOT / "data" / "new_reviews.csv")["review"].head(10).tolist()

def analyze(text):
    """Trả về xác suất của từng nhãn và câu sau khi làm sạch"""
    if not text or not text.strip():
        return {}, ""
    proba = model.predict_proba([text])[0]
    scores = {label: float(p) for label, p in zip(model.classes_, proba)}
    return scores, clean_text(text)

demo = gr.Interface(
    fn=analyze,
    inputs=gr.Textbox(lines=4, label="Nhập review", placeholder="Ví dụ: Hàng đẹp, giao nhanh, rất hài lòng"),
    outputs=[
        gr.Label(label="Kết quả dự đoán"),
        gr.Textbox(label="Câu sau khi làm sạch"),
    ],
    examples=[[e] for e in examples],
    title="Phân tích cảm xúc review Shopee",
    description="TF-IDF + Logistic Regression, huấn luyện trên 7.679 review Shopee. "
                "Mô hình trả về xác suất review là khen (positive) hay chê (negative).",
    flagging_mode="never",
    submit_btn="Phân tích",
    clear_btn="Xóa",
)

if __name__ == "__main__":
    demo.launch()     