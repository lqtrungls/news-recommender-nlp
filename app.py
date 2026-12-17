import os
import pandas as pd
import streamlit as st

from src.recommender import NewsRecommender

st.set_page_config(page_title="Hệ thống gợi ý tin tức - NLP", layout="wide")

SAMPLE_DATA_PATH = "data/sample_news.csv"


def load_default_data() -> pd.DataFrame:
    """Tạo dữ liệu mẫu nếu chưa có file CSV."""
    os.makedirs("data", exist_ok=True)
    if os.path.exists(SAMPLE_DATA_PATH):
        return pd.read_csv(SAMPLE_DATA_PATH)

    sample_rows = [
        {
            "title": "Ứng dụng trí tuệ nhân tạo trong chẩn đoán hình ảnh y tế",
            "category": "Công nghệ",
            "content": "Nhiều bệnh viện triển khai mô hình học sâu và trí tuệ nhân tạo để hỗ trợ bác sĩ đọc phim X-quang, MRI nhanh và chính xác hơn."
        },
        {
            "title": "Doanh nghiệp chuyển đổi số và tối ưu quy trình bằng AI",
            "category": "Công nghệ",
            "content": "Các giải pháp trí tuệ nhân tạo, xử lý ngôn ngữ tự nhiên và tự động hóa giúp doanh nghiệp giảm chi phí vận hành và chăm sóc khách hàng tốt hơn."
        },
        {
            "title": "Giá vàng trong nước biến động mạnh theo thị trường thế giới",
            "category": "Kinh tế",
            "content": "Giá vàng miếng và vàng nhẫn sáng nay điều chỉnh tăng giảm trái chiều trước thông tin lãi suất và tỷ giá quốc tế."
        },
        {
            "title": "Lãi suất ngân hàng và xu hướng tín dụng cuối năm",
            "category": "Kinh tế",
            "content": "Chuyên gia tài chính nhận định mặt bằng lãi suất huy động và cho vay tiếp tục ổn định để hỗ trợ doanh nghiệp và thị trường vốn."
        },
        {
            "title": "Đội tuyển bóng đá Việt Nam tập trung chuẩn bị giải đấu khu vực",
            "category": "Thể thao",
            "content": "Ban huấn luyện tập trung rèn chiến thuật, thể lực cho các cầu thủ trước loạt trận giao hữu và vòng đấu sắp tới."
        },
        {
            "title": "Giải vô địch bóng đá quốc gia bước vào giai đoạn quyết định",
            "category": "Thể thao",
            "content": "Cuộc đua vô địch và suất trụ hạng trên bảng xếp hạng trở nên căng thẳng sau những vòng đấu kịch tính."
        },
    ]
    df = pd.DataFrame(sample_rows)
    df.to_csv(SAMPLE_DATA_PATH, index=False, encoding="utf-8-sig")
    return df


@st.cache_resource
def build_recommender(df_signature: str, df_data: pd.DataFrame) -> NewsRecommender:
    rec = NewsRecommender(ngram_range=(1, 2))
    rec.fit(df_data, title_col="title", content_col="content")
    return rec


def main():
    st.title(" Hệ thống gợi ý tin tức tiếng Việt")
    st.caption("Bài tập lớn môn Xử lý Ngôn ngữ Tự nhiên")

    with st.sidebar:
        st.header("Cấu hình")
        uploaded_file = st.file_uploader("Tải file CSV tin tức (tùy chọn)", type=["csv"])
        top_k = st.slider("Số lượng tin gợi ý (Top-K)", min_value=1, max_value=10, value=3)

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        required_cols = {"title", "content"}
        if not required_cols.issubset(df.columns):
            st.error(f"File CSV cần có tối thiểu các cột: {required_cols}. Hiện có: {list(df.columns)}")
            return
        if "category" not in df.columns:
            df["category"] = "Tin tức"
    else:
        df = load_default_data()

    signature = f"{len(df)}_{list(df.columns)}"
    recommender = build_recommender(signature, df)

    tab1, tab2 = st.tabs(["Chọn từ danh sách tin có sẵn", "Nhập tiêu đề / đoạn tin mới"])

    with tab1:
        options = [f"[{row['category']}] {row['title']}" for _, row in df.iterrows()]
        selected_label = st.selectbox("Chọn một bài báo đang đọc:", options)
        selected_idx = options.index(selected_label)

        st.subheader("Nội dung bài báo đang chọn")
        st.info(df.iloc[selected_idx]["content"])

        if st.button("Gợi ý tin liên quan", key="btn_idx"):
            recs = recommender.recommend_by_index(selected_idx, top_k=top_k)
            st.subheader(f"Top {len(recs)} tin tức tương đồng")
            for rank, item in enumerate(recs, start=1):
                with st.container(border=True):
                    st.markdown(f"**#{rank}. {item['title']}** — *Chuyên mục: {item['category']}* (`Cosine: {item['similarity']:.4f}`)")
                    st.write(item["content"])

    with tab2:
        query_text = st.text_area(
            "Nhập tiêu đề hoặc nội dung một bản tin:",
            placeholder="Ví dụ: Công nghệ AI và xử lý ngôn ngữ tự nhiên trong giáo dục...",
            height=120
        )
        if st.button("Tìm tin tương đồng", key="btn_text"):
            if not query_text.strip():
                st.warning("Vui lòng nhập nội dung trước khi tìm kiếm.")
            else:
                recs = recommender.recommend_by_text(query_text, top_k=top_k)
                st.subheader(f"Top {len(recs)} tin tức phù hợp nhất")
                for rank, item in enumerate(recs, start=1):
                    with st.container(border=True):
                        st.markdown(f"**#{rank}. {item['title']}** — *Chuyên mục: {item['category']}* (`Cosine: {item['similarity']:.4f}`)")
                        st.write(item["content"])


if __name__ == "__main__":
    main()