import pandas as pd
import json
import sys

file_path = r"d:\study\프롬프트\노트북LM프롬프트생성기\카테고리정리.xlsx"
out_path = r"C:\Users\LEE\.gemini\antigravity\brain\df882d83-ccfb-4a92-9692-1eb1e6f6999d\categories_utf8.json"

try:
    df = pd.read_excel(file_path)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(df.to_json(orient="records", force_ascii=False))
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
