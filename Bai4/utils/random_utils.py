# Yêu cầu: Sử dụng module chuẩn của Python (random, string)
# Yêu cầu: Kiểu import 'import module'
import random
import string

def generate_assignment_code():
    chars = string.ascii_uppercase + string.digits
    # Lấy 4 ký tự ngẫu nhiên
    random_str = ''.join(random.choices(chars, k=4))
    return f"PY-{random_str}"