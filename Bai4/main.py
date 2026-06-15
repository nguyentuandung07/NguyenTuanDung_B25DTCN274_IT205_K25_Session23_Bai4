import sys
# Yêu cầu: Đa dạng kiểu import (from...import..., import...as...)
from data.students import student_records as records
from reports.report_generator import display_student_scores, export_learning_report
import utils.string_utils as str_utils
from utils.random_utils import generate_assignment_code

def main():
    while True:
        print("\n===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====")
        print("1. Xem danh sách sinh viên và điểm trung bình")
        print("2. Chuẩn hóa tên sinh viên")
        print("3. Sinh mã bài tập ngẫu nhiên")
        print("4. Xuất báo cáo học tập")
        print("5. Thoát chương trình")
        print("====================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        # Bẫy 4: Kiểm tra input người dùng
        if choice == '1':
            display_student_scores(records)
        elif choice == '2':
            str_utils.normalize_student_names(records)
        elif choice == '3':
            code = generate_assignment_code()
            print("--- SINH MÃ BÀI TẬP ---")
            print(f"Mã bài tập của bạn là: {code}")
        elif choice == '4':
            export_learning_report(records)
        elif choice == '5':
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            sys.exit(0)
        else:
            print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()