"""
Các phương thức xử lý chuỗi không làm thay đổi trực tiếp biến gốc vì chuỗi trong Python là kiểu dữ liệu bất biến. 
Khi gọi các phương thức như .strip(), .title(), .upper(), hay .lower(),
Python tạo ra một bản sao đã chỉnh sửa và trả về kết quả mới chứ không chỉnh sửa chuỗi cũ.

Để các phương thức này có hiệu lực, bạn cần gán kết quả trả về cho chính biến đó hoặc một biến mới
"""

student_name =" nguYEn vAn a"
student_code = " rk-001-python "
email =" student01@gmail.com "

new_student_name = student_name.strip().title()
new_student_code = student_code.strip().upper()
new_email = email.strip().lower()

print(new_student_name)
print(new_student_code)
print(new_email)
