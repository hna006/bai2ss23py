import datetime
def parse_and_inspect_date(date_str):
    try:
        return datetime.datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError as e:
        print(f" + Trạng thái phân loại:  THẤT BẠI (Lỗi: Định dạng ngày upload '{date_str}' không tồn tại)")
        return None
