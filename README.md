# Hệ thống gợi ý tin tức tiếng Việt (TF-IDF + Cosine Similarity)

Bài tập lớn môn Xử lý Ngôn ngữ Tự nhiên.

## Cấu trúc thư mục

- `app.py`: Giao diện demo trực tiếp bằng Streamlit.
- `src/preprocess.py`: Tiền xử lý và làm sạch văn bản tiếng Việt.
- `src/recommender.py`: Trích xuất đặc trưng TF-IDF và tính độ tương đồng Cosine.
- `data/`: Dữ liệu mẫu (`sample_news.csv`, `clean_news.csv`).

## Cài đặt thư viện

```bash
pip install pandas numpy scikit-learn streamlit
```

## Chạy ứng dụng demo

**Bash**

```shell
streamlit run app.py
```
