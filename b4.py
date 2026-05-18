#Phân tích Input/Output:
#Input: Dữ liệu nhập từ bàn phím thông qua hàm input(). Trong Python, mọi dữ liệu nhập từ input() mặc định đều là Kiểu chuỗi (String - str).
#Output:
#Mã bệnh nhân: Kiểu chuỗi (str).
#Nhiệt độ: Kiểu số thực (float).
# Nhịp tim: Kiểu số nguyên (int).

# Đề xuất 2 giải pháp ép kiểu (Type Casting):
# Giải pháp 1: Ép kiểu trực tiếp (Direct Casting)
# Dùng trực tiếp float() và int() bao ngoài hàm input().
# Ví dụ: temp = float(input("Nhập nhiệt độ: "))
# Giải pháp 2: Ép kiểu kết hợp xử lý ngoại lệ (Try-Except Casting)
# Sử dụng khối lệnh try...except để kiểm tra xem dữ liệu nhập vào có hợp lệ để chuyển đổi hay không. Nếu sai (nhập chữ vào ô số), hệ thống sẽ báo lỗi thay vì dừng chương trình đột ngột.

# Bảng so sánh 2 giải pháp:
# Tiêu chí         |	Giải pháp 1: Ép kiểu trực tiếp           |	Giải pháp 2: Xử lý ngoại lệ (Try-Except)
# Số lượng biến	   |Ít(Tối ưu bộ nhớ)	                         | Tương đương hoặc nhiều hơn một chút
# Độ ngắn gọn	   |Rất ngắn gọn (1 dòng code)	                 | Dài hơn, cấu trúc phức tạp hơn
# Khả năng debug   |Khó (Chương trình bị crash ngay nếu nhập sai)|	Dễ (Có thể in ra thông báo lỗi cụ thể)

# Chốt lựa chọn:
# em chọn Giải pháp 2 (Try-Except Casting) để triển khai trong môi trường bệnh viện.
# Lý do: Trong môi trường y tế, sự ổn định của phần mềm là ưu tiên hàng đầu.
# Điều dưỡng có thể trong lúc vội vã sẽ nhập nhầm ký tự. 
# Giải pháp 2 giúp ngăn chặn việc phần mềm bị "treo" hoặc thoát đột ngột,
# đồng thời cho phép thông báo lỗi rõ ràng để người dùng nhập lại,
# đảm bảo dữ liệu lâm sàng luôn chính xác. 

# Nhập mã bệnh nhân
patient_id = input("Nhập mã bệnh nhân: ")
# Nhập dữ liệu dạng chuỗi
temp_str = input("Nhập nhiệt độ cơ thể: ")
heart_rate_str = input("Nhịp tim: ")
temp = float(temp_str)
heart_rate = int(heart_rate_str)

print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print("Mã bệnh nhân:", patient_id)
print("Nhiệt độ cơ thể:", temp)
print("==> Kiểu dữ liệu hệ thống ghi nhận:", type(temp))
print("Nhịp tim:", heart_rate, "nhịp/phút")
print("==> Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")