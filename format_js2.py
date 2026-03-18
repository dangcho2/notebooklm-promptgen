import json

with open("C:/Users/LEE/.gemini/antigravity/brain/df882d83-ccfb-4a92-9692-1eb1e6f6999d/categories_utf8.json", "r", encoding="utf-8") as f:
    data = json.load(f)

with open("C:/Users/LEE/.gemini/antigravity/brain/df882d83-ccfb-4a92-9692-1eb1e6f6999d/output.txt", "w", encoding="utf-8") as out:
    out.write("const CATEGORY_DATA = [\n")
    for row in data:
        cat = row["카테고리"]
        styles = [s.strip() for s in row["주요 디자인 스타일"].split(",")]
        out.write(f"    {{ category: '{cat}', styles: {json.dumps(styles, ensure_ascii=False)} }},\n")
    out.write("];\n")
