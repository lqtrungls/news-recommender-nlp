import os
import pandas as pd

VNTC_ROOT = r"C:\Users\Admin\OneDrive\Desktop\Train_Full"
OUTPUT_CSV = r"E:\xử lí ngôn ngữ tự nhiên\news-recommender-nlp\data\vntc_news.csv"

MAX_PER_CATEGORY = 100


def read_txt_smart(file_path: str) -> str:
    """Đọc file txt tiếng Việt theo nhiều bảng mã phổ biến."""
    for enc in ("utf-8-sig", "utf-8", "cp1258", "cp1252", "latin-1"):
        try:
            with open(file_path, "r", encoding=enc, errors="strict") as f:
                return f.read()
        except Exception:
            continue
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def find_category_dirs(root: str):
    """Tìm các thư mục chủ đề chứa file .txt."""
    candidates = []
    for dirpath, dirnames, filenames in os.walk(root):
        txt_files = [f for f in filenames if f.lower().endswith(".txt")]
        if txt_files and dirpath != root:
            has_child_txt = False
            for _, _, child_files in os.walk(dirpath):
                if any(f.lower().endswith(".txt") for f in child_files):
                    has_child_txt = True
            if not has_child_txt:
                candidates.append((os.path.basename(dirpath), dirpath, txt_files))
    return candidates


def build_vntc_csv():
    os.makedirs(os.path.dirname(OUTPUT_CSV), exist_ok=True)
    cat_dirs = find_category_dirs(VNTC_ROOT)
    rows = []

    for category, folder_path, files in sorted(cat_dirs):
        count = 0
        for fname in sorted(files):
            if MAX_PER_CATEGORY is not None and count >= MAX_PER_CATEGORY:
                break
            fpath = os.path.join(folder_path, fname)
            raw = read_txt_smart(fpath)
            lines = [line.strip() for line in raw.splitlines() if line.strip()]
            if not lines:
                continue

            title = lines[0]
            content = " ".join(lines[1:]) if len(lines) > 1 else title
            rows.append({
                "title": title,
                "content": content,
                "category": category
            })
            count += 1

    df = pd.DataFrame(rows)
    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
    print(f"Đã tạo thành công {len(df)} bài báo tại: {OUTPUT_CSV}")
    if not df.empty:
        print("Số bài theo chuyên mục:")
        print(df["category"].value_counts())


if __name__ == "__main__":
    build_vntc_csv()