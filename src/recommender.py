from typing import List, Dict, Any
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.preprocess import preprocess_vietnamese


class NewsRecommender:
    def __init__(self, ngram_range=(1, 2)):
        self.vectorizer = TfidfVectorizer(ngram_range=ngram_range)
        self.df: pd.DataFrame = pd.DataFrame()
        self.tfidf_matrix = None

    def fit(self, df: pd.DataFrame, title_col: str = "title", content_col: str = "content") -> None:
        """Huấn luyện ma trận TF-IDF từ danh sách tin tức."""
        if df.empty:
            raise ValueError("Dữ liệu tin tức đang rỗng.")

        self.df = df.reset_index(drop=True).copy()
        self.df["_title_clean"] = self.df[title_col].fillna("")
        self.df["_content_clean"] = self.df[content_col].fillna("")

        # Tăng trọng số tiêu đề bằng cách lặp lại 2 lần
        combined_raw = (
            self.df["_title_clean"] + " " + self.df["_title_clean"] + " " + self.df["_content_clean"]
        )
        self.df["_processed_text"] = combined_raw.apply(preprocess_vietnamese)
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df["_processed_text"])

    def recommend_by_index(self, article_idx: int, top_k: int = 5) -> List[Dict[str, Any]]:
        """Gợi ý top_k bài báo tương đồng với bài báo tại vị trí article_idx."""
        if self.tfidf_matrix is None:
            raise RuntimeError("Cần gọi fit() trước khi gợi ý.")

        if article_idx < 0 or article_idx >= len(self.df):
            raise IndexError("Chỉ số bài báo không hợp lệ.")

        query_vec = self.tfidf_matrix[article_idx]
        scores = cosine_similarity(query_vec, self.tfidf_matrix).flatten()

        # Sắp xếp giảm dần, loại trừ chính bài báo đang chọn
        ranked_indices = scores.argsort()[::-1]
        results = []
        for idx in ranked_indices:
            if idx == article_idx:
                continue
            row = self.df.iloc[idx]
            results.append({
                "index": int(idx),
                "title": row.get("title", ""),
                "category": row.get("category", "Không rõ"),
                "content": row.get("content", ""),
                "similarity": float(scores[idx]),
            })
            if len(results) >= top_k:
                break

        return results

    def recommend_by_text(self, query_text: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Gợi ý top_k bài báo tương đồng với đoạn văn bản/tiêu đề nhập mới."""
        if self.tfidf_matrix is None:
            raise RuntimeError("Cần gọi fit() trước khi gợi ý.")

        processed_query = preprocess_vietnamese(query_text)
        if not processed_query:
            return []

        query_vec = self.vectorizer.transform([processed_query])
        scores = cosine_similarity(query_vec, self.tfidf_matrix).flatten()

        ranked_indices = scores.argsort()[::-1][:top_k]
        results = []
        for idx in ranked_indices:
            row = self.df.iloc[idx]
            results.append({
                "index": int(idx),
                "title": row.get("title", ""),
                "category": row.get("category", "Không rõ"),
                "content": row.get("content", ""),
                "similarity": float(scores[idx]),
            })

        return results