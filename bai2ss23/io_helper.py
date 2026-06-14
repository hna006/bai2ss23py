import os
def safe_create_dir(path):
    os.makedirs(path, exist_ok=True)
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
