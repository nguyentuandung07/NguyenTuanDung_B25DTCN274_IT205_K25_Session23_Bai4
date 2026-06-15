def normalize_student_names(records):
    # Bẫy 1: Danh sách sinh viên rỗng
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for record in records:
        raw_name = record["name"]
        # split() tự động bỏ khoảng trắng thừa, join ghép lại bằng 1 khoảng trắng
        normalized_name = " ".join(raw_name.split()).title()
        record["name"] = normalized_name
        print(f"{record['student_id']}: {normalized_name}")
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")