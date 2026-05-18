""" 
Bảng thiết kế dữ liệu

| Tên biến         | Nội dung input      | Kiểu dữ liệu |
| ---------------- | ------------------- | ------------ |
| patient_name     | Họ và tên bệnh nhân | str          |
| patient_code     | Mã bệnh nhân        | str          |
| patient_age      | Tuổi bệnh nhân      | int          |
| body_temperature | Nhiệt độ cơ thể     | float        |
| heart_rate       | Nhịp tim            | int          |
| body_weight      | Cân nặng            | float        |

ý tưởng

Thu thập thông tin cá nhân
    Nhập họ tên
    Nhập mã bệnh nhân
    Nhập tuổi

Thu thập chỉ số sinh hiệu
    Nhập nhiệt độ cơ thể
    Nhập nhịp tim
    Nhập cân nặng

Ép kiểu dữ liệu
    int()
    float()

Hiển thị Phiếu Khám Bệnh Điện Tử

"""

patient_name = input("Nhập Họ và tên bệnh nhân: ")
patient_id = input("Nhập mã bệnh nhân: ")
patient_age = input("Nhập tuổi bệnh nhân: ")
body_temperature = input("Nhập nhiệt độ cơ thể: ")
heart_rate = input("Nhập nhịp tim: ")
body_weight = input("Nhập cân nặng: ")

print(f"Tên bệnh nhân: {patient_name}"
      f"Mã bệnh nhân: {patient_id}"
      f"Tuổi: {int(patient_age)}"
      f"Nhiệt độ cơ thể: {float(body_temperature)}"
      f"Nhịp tim: {int(heart_rate)}"
      f"Cân nặng: {float(body_weight)}")