import pandas as pd
import joblib 
from pathlib import Path
import argparse

model_path = Path(__file__).parent / "models" / "best_model.joblib"

def predict(texts, model):
    """Trả về bảng gồm review, nhãn dự đoán và độ tin cậy"""
    labels = model.predict(texts)
    confidence = model.predict_proba(texts).max(axis=1)
    return pd.DataFrame({
        "review": texts,
        "du_doan": labels,
        "do_tin_cay": confidence.round(2),
    })

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("text", nargs="?", help="một câu review cần dự đoán")
    parser.add_argument("-f", "--file", help="file CSV có cột 'review' (tuỳ chọn cột 'expected')")
    args = parser.parse_args()

    #load model
    model = joblib.load(model_path)

    if args.file:
        #nếu có file đầu vào, đọc dữ liệu từ file
        df = pd.read_csv(args.file)
        result = predict(df["review"].tolist(), model)
        if "expected" in df.columns:
            result["ky_vong"] = df["expected"]
            result["dung"] = result["du_doan"] == result["ky_vong"]
        result["review"] = result["review"].str.slice(0, 55)
        print(result.to_string(index=False))
        if "expected" in df.columns:
            print(f"\nĐúng {result['dung'].sum()}/{len(result)} câu")
    elif args.text:
        row = predict([args.text], model).iloc[0]
        print(f"{row['du_doan']} (độ tin cậy {row['do_tin_cay']:.2f})")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()