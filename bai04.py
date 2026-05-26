#Phân tích và đề xuất giải pháp
#Input
#patient_id -> str
#body_rhythm nhập từ input() -> ban đầu là str
#heart_rate nhập từ input() -> ban đầu là str
#Output mong muốn
#body_rhythm -> float
#heart_rate -> int
#Hai cách ép kiểu
#Cách 1: Ép kiểu ngay khi nhập
#body_rhythm = float(input(...))
#heart_rate = int(input(...))
#Cách 2: Nhập chuỗi trước rồi ép kiểu sau
#body_rhythm_str = input(...)
#heart_rate_str = input(...)
#body_rhythm = float(body_rhythm_str)
#heart_rate = int(heart_rate_str)
#Bảng so sánh
#Tiêu chí	        Cách 1	        Cách 2
#Số biến	        Ít hơn	        Nhiều hơn
#Code ngắn gọn	    Cao	            Trung bình
#Dễ debug	        Trung bình	    Dễ hơn
#Chốt lựa chọn
#Chọn Cách 1 - ép kiểu ngay khi nhập
#Lý do: code ngắn, ít biến, xử lý nhanh → phù hợp môi trường bệnh viện cần nhập liệu nhanh

print("---Hệ thống tiếp nhận và chuẩn hóa sinh hiệu---")
patient_id = input("mã bệnh nhân: ")
body_rhythm = float(input("Nhiệt độ cơ thể: "))
heart_rate = int(input("Nhịp tim: "))
print("---KẾT QUẢ CHUẨN HÓA DỮ LIỆU---")
print("Mã bệnh nhân: ", patient_id)
print(f"Nhiệt độ cơ thể: {body_rhythm} độ C")
print("Kiểu dữ liệu hệ thống ghi nhận ", type(body_rhythm))
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print("Kiểu dữ liệu hệ thống ghi nhận ", type(heart_rate))
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối")
