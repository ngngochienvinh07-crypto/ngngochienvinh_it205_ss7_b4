# . Mục tiêu chương trình
# Chương trình dùng để:
# Nhập các phiếu đăng ký khóa học
# Chuẩn hóa dữ liệu bị lỗi format
# Kiểm tra dữ liệu hợp lệ
# In ra thông tin đã chuẩn hóa
# 2. Dữ liệu đầu vào (Input)
# Người dùng nhập:
# Số lượng phiếu đăng ký
# Chuỗi thông tin của từng học viên
# Ví dụ: nguyEN vAn a | python basic | rk-001 | student01@GMAIL.COM
# Chuỗi gồm 4 phần:
# Họ tên
# Tên khóa học
# Mã học viên
# Email
# 3. Dữ liệu đầu ra (Output)
# Sau khi chuẩn hóa sẽ in:
# ===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====
# Học viên: Nguyen Van A
# Khóa học: Python Basic
# Mã học viên: RK-001
# Email: student01@gmail.com
# Mã xác nhận: RK-001_PYTHON-BASIC
# 4. Cách xử lý dữ liệu
# Bước 1 — Nhập số lượng phiếu đăng ký
# Người dùng nhập số lượng phiếu cần xử lý.
# Ví dụ:3
# Kiểm tra hợp lệ
# Nếu: nhỏ hơn hoặc bằng 0 => báo: Số lượng phiếu đăng ký không hợp lệ và kết thúc chương trình.
# 5. Xử lý từng phiếu đăng ký
# Dùng vòng lặp for để xử lý từng phiếu.
# 6. Tách dữ liệu
# Dữ liệu được ngăn cách bằng: |
# Dùng: split("|") để tách thành 4 phần.
# 7. Kiểm tra số lượng dữ liệu
# Nếu sau khi tách: không đủ 4 phần => dữ liệu lỗi.
# Ví dụ: nguyen van a | python basic => thiếu mã học viên và email.
# Khi đó: Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này
# 8. Chuẩn hóa dữ liệu
# a. Họ tên
# Ví dụ: nguyEN vAn a
# Cần: xóa khoảng trắng dư, viết hoa chữ cái đầu
# Kết quả: Nguyen Van A
# b. Tên khóa học
# Ví dụ: python basic
# => thành: Python Basic
# c. Mã học viên
# Ví dụ: rk-001
# => đổi thành: RK-001
# d. Email
# Ví dụ: student01@GMAIL.COM
# => đổi thành: student01@gmail.com
# 9. Kiểm tra email hợp lệ
# Nếu email: không chứa ký tự @ => email sai.
# Ví dụ: studentgmail.com => báo: Email không hợp lệ. Bỏ qua phiếu này
# 10. Kiểm tra mã học viên
# Nếu mã học viên: có độ dài nhỏ hơn 5 ký tự => không hợp lệ.
# Ví dụ: RK1 => báo: Mã học viên không hợp lệ. Bỏ qua phiếu này
# 11. Tạo mã xác nhận
# Mã xác nhận gồm:
# Mã học viên
# Tên khóa học viết hoa
# thay khoảng trắng bằng dấu -
# Ví dụ: RK-001_PYTHON-BASIC
# 12. Luồng hoạt động chương trình
# Bước 1: Nhập số lượng phiếu.
# Bước 2: Kiểm tra số lượng hợp lệ.
# Bước 3: Dùng for nhập từng phiếu.
# Bước 4: Tách dữ liệu bằng split("|").
# Bước 5: Kiểm tra đủ 4 phần hay không.
# Bước 6: Chuẩn hóa:
# họ tên
# khóa học
# mã học viên
# email
# Bước 7: Kiểm tra:
# email
# mã học viên
# Bước 8: Nếu hợp lệ: in thông tin chuẩn hóa
# Nếu không hợp lệ: bỏ qua phiếu hiện tại

registration_count = int(input("Nhập số lượng phiếu đăng ký: "))

if registration_count <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    print("Chương trình kết thúc")
else:
    for i in range(registration_count):
        print(f"\n--- Phiếu đăng ký {i + 1} ---")
        registration_data = input("Nhập thông tin đăng ký: ")
        info = registration_data.split("|")

        if len(info) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = info[0].strip().title()
        course_name = info[1].strip().title()
        student_id = info[2].strip().upper()
        email = info[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        
        confirm_code = student_id + "_" + course_name.upper().replace(" ", "-")

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_id)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)