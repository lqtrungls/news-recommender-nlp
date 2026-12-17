import os
import pandas as pd

OUTPUT_CSV = os.path.join("data", "clean_news.csv")


def create_clean_dataset():
    os.makedirs("data", exist_ok=True)

    rows = [
        # Công nghệ
        ("Trí tuệ nhân tạo hỗ trợ chẩn đoán bệnh qua hình ảnh y tế", "Công nghệ",
         "Nhiều bệnh viện áp dụng mô hình học sâu và trí tuệ nhân tạo để phân tích phim X-quang, CT và MRI, giúp bác sĩ phát hiện dấu hiệu bất thường nhanh hơn."),
        ("Ứng dụng xử lý ngôn ngữ tự nhiên trong tổng đài chăm sóc khách hàng", "Công nghệ",
         "Các hệ thống xử lý ngôn ngữ tự nhiên tiếng Việt giúp tự động phân loại yêu cầu, tóm tắt nội dung hội thoại và gợi ý câu trả lời cho nhân viên hỗ trợ."),
        ("Chuyển đổi số và điện toán đám mây trong doanh nghiệp vừa và nhỏ", "Công nghệ",
         "Doanh nghiệp chuyển dịch dữ liệu lên nền tảng đám mây để tối ưu chi phí hạ tầng, tăng khả năng cộng tác từ xa và bảo mật thông tin."),
        ("Bảo mật dữ liệu cá nhân và phòng chống lừa đảo trực tuyến", "Công nghệ",
         "Chuyên gia an ninh mạng khuyến cáo người dùng bật xác thực hai lớp, kiểm tra kỹ đường dẫn lạ và cập nhật phần mềm thường xuyên."),
        ("Phát triển trợ lý ảo học tập hỗ trợ sinh viên tra cứu tài liệu", "Công nghệ",
         "Trợ lý ảo tích hợp tìm kiếm ngữ nghĩa giúp sinh viên tìm nhanh khái niệm, tóm tắt bài giảng và ôn tập hiệu quả hơn."),

        # Kinh tế
        ("Biến động giá vàng trong nước và tác động của tỷ giá thế giới", "Kinh tế",
         "Giá vàng miếng và vàng nhẫn biến động theo diễn biến đồng USD, lợi suất trái phiếu và nhu cầu tích trữ của thị trường."),
        ("Lãi suất ngân hàng và dòng vốn tín dụng cho sản xuất kinh doanh", "Kinh tế",
         "Ngân hàng thương mại điều chỉnh lãi suất huy động và cho vay nhằm ổn định thị trường tiền tệ, hỗ trợ doanh nghiệp mở rộng sản xuất."),
        ("Thương mại điện tử và logistics xanh thúc đẩy xuất khẩu", "Kinh tế",
         "Việc tối ưu chuỗi cung ứng, kho vận và thanh toán số giúp hàng hóa tiếp cận khách hàng nhanh hơn và giảm chi phí trung gian."),
        ("Thị trường bất động sản chú trọng nhà ở phù hợp nhu cầu thực", "Kinh tế",
         "Nguồn cung mới tập trung vào các dự án pháp lý minh bạch, hạ tầng kết nối đồng bộ và mức giá phù hợp khả năng chi trả."),
        ("Quản lý chi tiêu cá nhân và lập kế hoạch tài chính cuối năm", "Kinh tế",
         "Lập ngân sách rõ ràng, duy trì quỹ dự phòng khẩn cấp và hạn chế nợ tiêu dùng giúp cân bằng tài chính hiệu quả."),

        # Thể thao
        ("Đội tuyển bóng đá Việt Nam rèn chiến thuật trước giải đấu quốc tế", "Thể thao",
         "Ban huấn luyện chú trọng khả năng pressing, chuyển đổi trạng thái nhanh và sự gắn kết giữa các tuyến trong các buổi tập."),
        ("Giải vô địch bóng đá quốc gia hấp dẫn ở giai đoạn nước rút", "Thể thao",
         "Các đội bóng cạnh tranh quyết liệt cho ngôi đầu bảng cũng như cuộc đua trụ hạng với nhiều trận đấu giàu kịch tính."),
        ("Phát triển phong trào chạy bộ và rèn luyện thể lực cộng đồng", "Thể thao",
         "Nhiều giải chạy địa phương thu hút đông đảo người tham gia, góp phần nâng cao sức khỏe và tinh thần thể thao."),
        ("Đầu tư đào tạo trẻ giúp bóng đá duy trì lực lượng kế cận", "Thể thao",
         "Các trung tâm đào tạo trẻ tập trung nâng cao thể hình, kỹ thuật cá nhân và tư duy chiến thuật cho cầu thủ từ sớm."),
        ("Ứng dụng phân tích dữ liệu hiệu suất trong huấn luyện thể thao", "Thể thao",
         "Dữ liệu quãng đường di chuyển, tốc độ và tỷ lệ kiểm soát bóng hỗ trợ huấn luyện viên điều chỉnh giáo án chính xác hơn."),

        # Sức khỏe
        ("Giấc ngủ chất lượng và vai trò đối với trí nhớ và miễn dịch", "Sức khỏe",
         "Ngủ đủ giấc và giữ nhịp sinh học ổn định giúp cơ thể phục hồi năng lượng, cải thiện sự tập trung và tăng sức đề kháng."),
        ("Dinh dưỡng cân bằng và giảm đường muối trong bữa ăn hằng ngày", "Sức khỏe",
         "Tăng cường rau xanh, trái cây tươi, ngũ cốc nguyên hạt và hạn chế thực phẩm chế biến sẵn giúp phòng ngừa bệnh chuyển hóa."),
        ("Vận động nhẹ nhàng cho dân văn phòng ngồi làm việc lâu", "Sức khỏe",
         "Dành vài phút giãn cơ, đi bộ và điều chỉnh tư thế ngồi giúp giảm mỏi cổ vai gáy và đau lưng."),
        ("Tiêm chủng chủ động và phòng ngừa các bệnh truyền nhiễm theo mùa", "Sức khỏe",
         "Theo dõi lịch tiêm phòng, giữ vệ sinh cá nhân và thông báo sớm khi có triệu chứng bất thường giúp bảo vệ sức khỏe cộng đồng."),
        ("Quản lý căng thẳng và chăm sóc sức khỏe tinh thần mùa thi cử", "Sức khỏe",
         "Chia nhỏ mục tiêu học tập, nghỉ ngơi hợp lý và chia sẻ áp lực giúp giảm stress và duy trì tinh thần tích cực."),

        # Giáo dục
        ("Đổi mới phương pháp tự học và nghiên cứu tài liệu cho sinh viên", "Giáo dục",
         "Kết hợp đọc giáo trình, thực hành lập trình trên dự án thực tế và ghi chú có hệ thống giúp nắm chắc kiến thức chuyên ngành."),
        ("Kỹ năng thuyết trình và bảo vệ đồ án môn học hiệu quả", "Giáo dục",
         "Trình bày slide trực quan bằng sơ đồ, nắm vững bản chất thuật toán và chuẩn bị demo chạy ổn định giúp tự tin khi hỏi đáp."),
        ("Học lập trình Python từ cơ bản đến xây dựng ứng dụng web", "Giáo dục",
         "Làm quen cấu trúc dữ liệu, xử lý file, thư viện khoa học dữ liệu và dựng giao diện demo giúp người học nhanh có sản phẩm hoàn chỉnh."),
        ("Sử dụng Git và GitHub để quản lý mã nguồn bài tập lớn", "Giáo dục",
         "Tổ chức thư mục rõ ràng, viết README hướng dẫn chạy và lưu lịch sử thay đổi giúp dự án chuyên nghiệp và dễ nộp bài."),
        ("Đọc hiểu tài liệu khoa học và tổng hợp kiến thức theo chủ đề", "Giáo dục",
         "Ghi lại ý chính, so sánh ưu nhược điểm các phương pháp và tự đặt câu hỏi phản biện giúp ghi nhớ sâu hơn."),
    ]

    df = pd.DataFrame(rows, columns=["title", "content", "category"])
    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
    print(f"Đã tạo {len(df)} bài báo tiếng Việt sạch tại: {OUTPUT_CSV}")


if __name__ == "__main__":
    create_clean_dataset()