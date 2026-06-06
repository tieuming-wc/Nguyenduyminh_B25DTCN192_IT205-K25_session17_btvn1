raw_logs = []
processed_logs = []

def clean_logs():
    """Nhập và làm sạch log thô bằng maketrans/translate."""
    global raw_logs
    raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    garbage = "!@#$"
    table = str.maketrans("", "", garbage)
    temp_logs = [log.strip().translate(table) for log in raw_input.split(';')]
    raw_logs = [log for log in temp_logs if log]
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_critical_logs():
    """Lọc các cảnh báo mức độ cao dùng List Comprehension."""
    global processed_logs
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return
    processed_logs = [log for log in raw_logs if "ERROR" in log.upper() or "CRITICAL" in log.upper()]
    print("--- LỌC CẢNH BÁO ---")
    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm.")
    else:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")

def mask_ip_addresses():
    """Mã hóa địa chỉ IP dạng 192.168.1.1 thành 192.168.*.*."""
    if not processed_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1 & 2.")
        return
    masked_list = []
    for log in processed_logs:
        words = log.split()
        new_words = []
        for word in words:
            if '.' in word and any(char.isdigit() for char in word):
                parts = word.split('.')
                if len(parts) >= 4:
                    masked_word = f"{parts[0]}.{parts[1]}.*.*"
                    new_words.append(masked_word)
                else:
                    new_words.append(word)
            else:
                new_words.append(word)
        masked_list.append(" ".join(new_words))
    
    print("--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    for i, log in enumerate(masked_list, 1):
        print(f"{i}. {log}")
    return masked_list

def main():
    """Điều phối menu chương trình."""
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao")
        print("3. Mã hóa địa chỉ IP ")
        print("4. Đóng hệ thống")
        print("=================================================")
        choice = input("Chọn chức năng (1-4): ")
        if choice == '1':
            clean_logs()
        elif choice == '2':
            filter_critical_logs()
        elif choice == '3':
            mask_ip_addresses()
        elif choice == '4':
            print("Đang đóng hệ thống...")
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()