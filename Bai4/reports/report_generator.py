# Yêu cầu: Sử dụng module chuẩn (datetime)
# Yêu cầu: Sử dụng third-party module (colorama)
# Yêu cầu: Kiểu import 'from module import function'
import datetime
from colorama import init, Fore
from utils.score_utils import calculate_average, classify_student

# Khởi tạo colorama (tự reset màu sau mỗi lần in)
init(autoreset=True)

def display_student_scores(records):
    # Bẫy 1: Danh sách rỗng
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for index, record in enumerate(records, start=1):
        scores = record.get("scores", [])
        avg = calculate_average(scores)
        classification = classify_student(avg)
        
        # Định dạng ĐTB 2 chữ số thập phân
        print(f"{index}. [{record['student_id']}] {record['name']} | Điểm: {scores} | ĐTB: {avg:.2f} - {classification}")
    print("---------------------------------")

def export_learning_report(records):
    # Bẫy 1: Danh sách rỗng
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed = 0
    failed = 0

    for record in records:
        avg = calculate_average(record.get("scores", []))
        if avg >= 5.0:
            passed += 1
        else:
            failed += 1

    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = "learning_report.txt"

    # Ghi file
    with open(filename, "w", encoding="utf-8") as file:
        file.write("--- BÁO CÁO HỌC TẬP ---\n")
        file.write(f"Thời gian xuất báo cáo: {current_time}\n")
        file.write(f"Tổng số sinh viên: {total_students}\n")
        file.write(f"Số sinh viên đạt yêu cầu: {passed}\n")
        file.write(f"Số sinh viên cần cải thiện: {failed}\n")

    # In kết quả
    print("--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed}")
    print(f"Số sinh viên cần cải thiện: {failed}")
    # In màu xanh với colorama
    print(Fore.GREEN + f">> Đã xuất báo cáo ra file {filename}")